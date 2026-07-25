from __future__ import annotations

import json
from collections import deque
from copy import deepcopy
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from threading import RLock
from time import monotonic
from typing import Any
from uuid import uuid4

from backend.core.decision_log import log_decision
from backend.core.decision_pipeline import apply_workload_assignment
from backend.core.gpu_placement import select_best_gpu
from backend.core.operating_modes import OperatingMode, get_mode_config
from backend.core.proof_engine import (
    DEFAULT_CARBON_INTENSITY_G_PER_KWH,
    run_proof_simulation,
    summarize_proof_records,
)
from backend.core.decision_engine import make_decision
from backend.models.decision_output import DecisionOutput
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload
from backend.services.decision_history_service import (
    get_dashboard_decision_history,
    get_decision_history_summary,
)
from backend.services.impact_service import get_dashboard_impact
from backend.services.telemetry_service import (
    get_cluster_summary,
    get_dashboard_telemetry,
)
from backend.services.workload_service import (
    get_dashboard_workloads,
    get_workload_summary,
)


API_ROOT = Path(__file__).resolve().parent
OPERATOR_EVENT_PATH = API_ROOT / "runtime" / "operator_events.jsonl"
PROOF_LOG_PATH = API_ROOT / "runtime" / "proof_log.jsonl"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _novacart_workload() -> dict[str, Any]:
    """Return the documented hackathon demo workload from the README."""

    return {
        "workload_id": "NOVA-001",
        "name": "NovaCart Flash-Sale Inference",
        "workload_type": "Real-Time",
        "priority": "High",
        "deadline_minutes": 5,
        "estimated_duration_minutes": 4,
        "delay_tolerant": False,
        "assigned_gpu_id": None,
    }


def _serialize_mode_config(config: Any) -> dict[str, Any]:
    return {
        "mode": config.mode.value,
        "performance_weight": config.performance_weight,
        "efficiency_weight": config.efficiency_weight,
        "thermal_weight": config.thermal_weight,
        "allow_delay": config.allow_delay,
        "description": config.description,
    }


class EcoTensorAppState:
    """Thread-safe in-memory simulation state for the API adapter."""

    def __init__(self) -> None:
        self._lock = RLock()
        self._started_at = monotonic()
        self._mode = OperatingMode.BALANCED
        self._recommendations: dict[str, dict[str, Any]] = {}
        self._telemetry_history: deque[dict[str, Any]] = deque(maxlen=120)
        self._operator_events: list[dict[str, Any]] = []
        self._proof_records: list[dict[str, Any]] = []
        self._proof_run_metadata: dict[str, Any] | None = None
        self._reset_in_memory_state()
        self._load_operator_events()
        self._load_proof_records()

    @property
    def uptime_seconds(self) -> int:
        return int(monotonic() - self._started_at)

    @property
    def mode(self) -> OperatingMode:
        with self._lock:
            return self._mode

    def _reset_in_memory_state(self) -> None:
        self._telemetry = get_dashboard_telemetry(update_cycles=0)
        self._workloads = get_dashboard_workloads()
        if not any(item["workload_id"] == "NOVA-001" for item in self._workloads):
            self._workloads.append(_novacart_workload())
        self._recommendations = {}
        self._telemetry_history.clear()
        self._record_history_snapshot()

    def _record_history_snapshot(self) -> None:
        summary = get_cluster_summary(self._telemetry)
        self._telemetry_history.append(
            {
                "timestamp": utc_now(),
                "average_temperature": summary["average_temperature"],
                "average_utilization": summary["average_utilization"],
                "total_power_usage": summary["total_power_usage"],
                "active_gpus": summary["active_gpus"],
                "idle_gpus": summary["idle_gpus"],
            }
        )

    def _load_operator_events(self) -> None:
        if not OPERATOR_EVENT_PATH.exists():
            return
        try:
            with OPERATOR_EVENT_PATH.open("r", encoding="utf-8") as handle:
                self._operator_events = [
                    json.loads(line)
                    for line in handle
                    if line.strip()
                ]
        except (OSError, json.JSONDecodeError):
            self._operator_events = []

    def _write_operator_event(self, event: dict[str, Any]) -> None:
        OPERATOR_EVENT_PATH.parent.mkdir(parents=True, exist_ok=True)
        with OPERATOR_EVENT_PATH.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")

    def _load_proof_records(self) -> None:
        if not PROOF_LOG_PATH.exists():
            return
        try:
            with PROOF_LOG_PATH.open("r", encoding="utf-8") as handle:
                records = [
                    json.loads(line)
                    for line in handle
                    if line.strip()
                ]
            self._proof_records = records
            if records:
                self._proof_run_metadata = {
                    "run_id": records[0].get("run_id"),
                    "created_at": records[0].get("created_at"),
                    "mode": records[0].get("operating_mode", self._mode.value),
                }
        except (OSError, json.JSONDecodeError):
            self._proof_records = []
            self._proof_run_metadata = None

    def _write_proof_records(self) -> None:
        PROOF_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with PROOF_LOG_PATH.open("w", encoding="utf-8") as handle:
            for record in self._proof_records:
                handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    def _get_workload_unlocked(self, workload_id: str) -> dict[str, Any]:
        for workload in self._workloads:
            if workload["workload_id"] == workload_id:
                return workload
        raise ValueError(f"Unknown workload: {workload_id}")

    def _parse_mode(self, mode_name: str | None) -> OperatingMode:
        if mode_name is None:
            return self._mode
        normalized = mode_name.strip().lower()
        for mode in OperatingMode:
            if mode.value.lower() == normalized:
                return mode
        valid = ", ".join(mode.value for mode in OperatingMode)
        raise ValueError(f"Invalid operating mode. Choose one of: {valid}.")

    def get_cluster(self, update: bool = False) -> dict[str, Any]:
        with self._lock:
            if update:
                self._telemetry = get_dashboard_telemetry(
                    update_cycles=1,
                    current_telemetry=self._telemetry,
                )
                self._record_history_snapshot()

            summary = get_cluster_summary(self._telemetry)
            hottest = max(self._telemetry, key=lambda item: float(item["temperature"]))
            lowest_headroom = max(0.0, 85.0 - float(hottest["temperature"]))
            summary.update(
                {
                    "hottest_gpu_id": hottest["gpu_id"],
                    "hottest_gpu_temperature": hottest["temperature"],
                    "thermal_headroom_celsius": round(lowest_headroom, 2),
                }
            )
            summary["cluster_health"] = self._cluster_health(summary)

            return {
                "timestamp": utc_now(),
                "telemetry": deepcopy(self._telemetry),
                "summary": summary,
                "simulation": {
                    "enabled": True,
                    "source": "Synthetic GPU telemetry",
                    "recommended_refresh_seconds": 2,
                },
            }

    @staticmethod
    def _cluster_health(summary: dict[str, Any]) -> str:
        if float(summary["hottest_gpu_temperature"]) >= 85:
            return "Critical"
        if float(summary["hottest_gpu_temperature"]) >= 75:
            return "Attention"
        if float(summary["average_utilization"]) >= 85:
            return "Busy"
        return "Healthy"

    def get_telemetry_history(self, limit: int = 30) -> list[dict[str, Any]]:
        if limit < 1 or limit > 120:
            raise ValueError("limit must be between 1 and 120.")
        with self._lock:
            return list(self._telemetry_history)[-limit:]

    def get_workloads(self) -> dict[str, Any]:
        with self._lock:
            items = deepcopy(self._workloads)
            summary = get_workload_summary(items)
            return {"items": items, "summary": summary}

    def get_workload(self, workload_id: str) -> dict[str, Any]:
        with self._lock:
            return deepcopy(self._get_workload_unlocked(workload_id))

    def get_settings(self) -> dict[str, Any]:
        with self._lock:
            modes = [_serialize_mode_config(get_mode_config(mode)) for mode in OperatingMode]
            return {
                "mode": self._mode.value,
                "available_modes": modes,
                "simulation": {
                    "enabled": True,
                    "telemetry_refresh_seconds": 2,
                    "persistence": "JSONL decision history + API operator audit",
                    "real_gpu_control": False,
                },
            }

    def set_mode(self, mode_name: str) -> dict[str, Any]:
        with self._lock:
            self._mode = self._parse_mode(mode_name)
            return self.get_settings()

    def analyze(self, workload_id: str, mode_name: str | None = None) -> dict[str, Any]:
        with self._lock:
            workload_data = deepcopy(self._get_workload_unlocked(workload_id))
            workload = Workload(**workload_data)
            gpus = [GPUTelemetry(**deepcopy(item)) for item in self._telemetry]
            mode = self._parse_mode(mode_name)

            placement = select_best_gpu(gpus, workload)
            selected_gpu = placement["selected_gpu"]
            decision = make_decision(selected_gpu, workload, mode)

            recommendation_id = f"REC-{uuid4().hex[:10].upper()}"
            generated_at = utc_now()
            evaluations = []
            for evaluation in placement["evaluations"]:
                evaluations.append(
                    {
                        **{key: value for key, value in evaluation.items() if key != "gpu"},
                        "gpu": asdict(evaluation["gpu"]),
                    }
                )

            payload = {
                "recommendation_id": recommendation_id,
                "generated_at": generated_at,
                "workload": workload_data,
                "selected_gpu": asdict(selected_gpu),
                "placement": {
                    "ecoscore": placement["ecoscore"],
                    "rating": placement["rating"],
                    "placement_safe": placement["placement_safe"],
                    "explanation": placement["explanation"],
                    "selected_risks": placement["selected_risks"],
                    "evaluations": evaluations,
                },
                "decision": {
                    **{key: value for key, value in decision.items() if key != "mode_config"},
                    "mode_config": _serialize_mode_config(decision["mode_config"]),
                },
            }
            self._recommendations[recommendation_id] = deepcopy(payload)
            return payload

    def analyze_all(self, mode_name: str | None = None) -> dict[str, Any]:
        with self._lock:
            workload_ids = [item["workload_id"] for item in self._workloads]
        items = [self.analyze(workload_id, mode_name) for workload_id in workload_ids]
        return {
            "mode": self._parse_mode(mode_name).value,
            "generated_at": utc_now(),
            "items": items,
        }

    def operator_action(
        self,
        workload_id: str,
        action: str,
        mode_name: str | None,
        note: str,
    ) -> dict[str, Any]:
        action = action.lower().strip()
        if action not in {"approve", "reject", "escalate"}:
            raise ValueError("action must be approve, reject, or escalate.")

        with self._lock:
            analysis = self.analyze(workload_id, mode_name)
            selected_gpu_id = analysis["selected_gpu"]["gpu_id"]
            selected_gpu_data = next(
                item for item in self._telemetry if item["gpu_id"] == selected_gpu_id
            )
            workload_data = self._get_workload_unlocked(workload_id)

            assignment_applied = False
            recommended_action = str(analysis["decision"]["action"])
            placement_safe = bool(analysis["placement"]["placement_safe"])

            if action == "approve" and recommended_action == "Run now" and placement_safe:
                gpu_object = GPUTelemetry(**deepcopy(selected_gpu_data))
                workload_object = Workload(**deepcopy(workload_data))
                apply_workload_assignment(gpu_object, workload_object)
                selected_gpu_data.update(asdict(gpu_object))
                workload_data.update(asdict(workload_object))
                assignment_applied = True
                self._record_history_snapshot()

            post_gpu = deepcopy(selected_gpu_data)
            risks = analysis["decision"]["risks"]
            output = DecisionOutput(
                workload_id=workload_data["workload_id"],
                workload_name=workload_data["name"],
                selected_gpu_id=selected_gpu_id,
                operating_mode=analysis["decision"]["mode"],
                ecoscore=int(analysis["decision"]["ecoscore"]),
                rating=str(analysis["decision"]["rating"]),
                recommended_action=recommended_action,
                explanation=str(analysis["decision"]["explanation"]),
                deadline_risk=risks["deadline_risk"],
                thermal_risk=risks["thermal_risk"],
                workload_risk=risks["workload_risk"],
                energy_waste_risk=risks["energy_waste_risk"],
                overall_risk=risks["overall_risk"],
                placement_safe=placement_safe,
                optimization_allowed=bool(analysis["decision"]["optimization_allowed"]),
                assignment_applied=assignment_applied,
                post_temperature=float(post_gpu["temperature"]),
                post_utilization=float(post_gpu["utilization"]),
                post_power_usage=float(post_gpu["power_usage"]),
            )

            persisted_decision = None
            if action == "approve":
                persisted_decision = log_decision(output)

            event = {
                "event_id": f"EVT-{uuid4().hex[:10].upper()}",
                "timestamp": utc_now(),
                "event_type": "operator_action",
                "operator_action": action,
                "operator_note": note.strip(),
                "recommendation_id": analysis["recommendation_id"],
                "workload_id": workload_data["workload_id"],
                "workload_name": workload_data["name"],
                "selected_gpu_id": selected_gpu_id,
                "operating_mode": analysis["decision"]["mode"],
                "recommended_action": recommended_action,
                "assignment_applied": assignment_applied,
                "placement_safe": placement_safe,
                "ecoscore": analysis["decision"]["ecoscore"],
                "overall_risk": risks["overall_risk"],
            }
            self._operator_events.append(event)
            self._write_operator_event(event)

            return {
                "status": "accepted",
                "event": event,
                "decision": output.to_dict(),
                "persisted_decision": persisted_decision,
                "cluster": self.get_cluster(update=False),
            }

    def get_impact(
        self,
        duration_minutes: int,
        electricity_rate_per_kwh: float,
    ) -> dict[str, Any]:
        if duration_minutes < 1 or duration_minutes > 10080:
            raise ValueError("duration_minutes must be between 1 and 10080.")
        if electricity_rate_per_kwh < 0:
            raise ValueError("electricity_rate_per_kwh cannot be negative.")
        return get_dashboard_impact(
            duration_minutes=duration_minutes,
            electricity_rate_per_kwh=electricity_rate_per_kwh,
            currency="BDT",
            currency_symbol="৳",
        )

    def run_proof(
        self,
        mode_name: str | None = None,
        carbon_intensity_g_per_kwh: float = DEFAULT_CARBON_INTENSITY_G_PER_KWH,
    ) -> dict[str, Any]:
        with self._lock:
            mode = self._parse_mode(mode_name)
            workloads = [
                Workload(**deepcopy(item))
                for item in self._workloads
            ]
            gpus = [
                GPUTelemetry(**deepcopy(item))
                for item in self._telemetry
            ]
            result = run_proof_simulation(
                workloads=workloads,
                gpus=gpus,
                mode=mode,
                carbon_intensity_g_per_kwh=carbon_intensity_g_per_kwh,
            )
            self._proof_records = deepcopy(result["items"])
            self._proof_run_metadata = {
                "run_id": result["run_id"],
                "created_at": result["created_at"],
                "mode": result["mode"],
            }
            self._write_proof_records()
            return result

    def get_proof(
        self,
        carbon_intensity_g_per_kwh: float = DEFAULT_CARBON_INTENSITY_G_PER_KWH,
    ) -> dict[str, Any]:
        if carbon_intensity_g_per_kwh < 0:
            raise ValueError("carbon_intensity_g_per_kwh cannot be negative.")
        with self._lock:
            metadata = self._proof_run_metadata or {
                "run_id": None,
                "created_at": None,
                "mode": self._mode.value,
            }
            return {
                **metadata,
                "summary": summarize_proof_records(
                    self._proof_records,
                    carbon_intensity_g_per_kwh,
                ),
                "items": deepcopy(self._proof_records),
            }

    def reset_proof(self) -> dict[str, Any]:
        with self._lock:
            self._proof_records = []
            self._proof_run_metadata = None
            try:
                PROOF_LOG_PATH.unlink(missing_ok=True)
            except OSError:
                pass
            return {
                "status": "reset",
                "message": "EcoScore proof records were cleared.",
                "summary": summarize_proof_records(
                    [],
                    DEFAULT_CARBON_INTENSITY_G_PER_KWH,
                ),
                "items": [],
            }

    def get_history(self, limit: int = 100) -> dict[str, Any]:
        if limit < 1 or limit > 1000:
            raise ValueError("limit must be between 1 and 1000.")
        with self._lock:
            decisions = get_dashboard_decision_history(limit=limit, newest_first=True)
            events = list(reversed(self._operator_events[-limit:]))
            summary = get_decision_history_summary(decisions)
            combined = [
                {"event_type": "decision_record", **record}
                for record in decisions
            ] + events
            combined.sort(key=lambda item: str(item.get("timestamp", "")), reverse=True)
            return {
                "items": combined[:limit],
                "decision_records": decisions,
                "operator_events": events,
                "summary": {
                    **summary,
                    "operator_actions": len(events),
                    "approvals": sum(1 for event in events if event.get("operator_action") == "approve"),
                    "rejections": sum(1 for event in events if event.get("operator_action") == "reject"),
                    "escalations": sum(1 for event in events if event.get("operator_action") == "escalate"),
                },
            }

    def reset_demo(self, clear_api_audit_events: bool = True) -> dict[str, Any]:
        with self._lock:
            self._mode = OperatingMode.BALANCED
            self._reset_in_memory_state()
            if clear_api_audit_events:
                self._operator_events = []
                self._proof_records = []
                self._proof_run_metadata = None
                try:
                    OPERATOR_EVENT_PATH.unlink(missing_ok=True)
                    PROOF_LOG_PATH.unlink(missing_ok=True)
                except OSError:
                    pass
            return {
                "status": "reset",
                "message": "The in-memory simulation returned to its initial state.",
                "cluster": self.get_cluster(update=False),
                "settings": self.get_settings(),
            }


app_state = EcoTensorAppState()
