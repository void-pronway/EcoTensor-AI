from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
from typing import Any
from uuid import uuid4

from backend.core.decision_engine import make_decision
from backend.core.decision_pipeline import apply_workload_assignment
from backend.core.gpu_placement import select_best_gpu
from backend.core.operating_modes import OperatingMode
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


BASELINE_POLICY_NAME = "Round-robin baseline (energy blind)"
DEFAULT_CARBON_INTENSITY_G_PER_KWH = 475.0


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _stable_fraction(seed: str, minimum: float, maximum: float) -> float:
    """Return a deterministic pseudo-random value for repeatable demos."""

    digest = sha256(seed.encode("utf-8")).hexdigest()
    raw_value = int(digest[:12], 16) / float(16**12 - 1)
    return minimum + (maximum - minimum) * raw_value


def _energy_kwh(average_power_watts: float, duration_minutes: float) -> float:
    return average_power_watts * (duration_minutes / 60.0) / 1000.0


def _carbon_kg(energy_kwh: float, carbon_intensity_g_per_kwh: float) -> float:
    return energy_kwh * carbon_intensity_g_per_kwh / 1000.0


def select_round_robin_baseline_gpu(
    gpus: list[GPUTelemetry],
    workload_index: int,
) -> GPUTelemetry:
    """
    Select a GPU without using power, temperature, carbon, or EcoScore.

    This is intentionally simple so judges can understand the comparison:
    the same jobs are assigned in fixed round-robin order.
    """

    if not gpus:
        raise ValueError("At least one GPU is required for baseline comparison.")
    return gpus[workload_index % len(gpus)]


def _predicted_run(
    gpu: GPUTelemetry,
    workload: Workload,
    carbon_intensity_g_per_kwh: float,
) -> dict[str, float]:
    run_gpu = deepcopy(gpu)
    run_workload = deepcopy(workload)
    apply_workload_assignment(run_gpu, run_workload)

    duration_minutes = float(workload.estimated_duration_minutes)
    energy_kwh = _energy_kwh(run_gpu.power_usage, duration_minutes)

    return {
        "average_power_watts": round(run_gpu.power_usage, 2),
        "duration_minutes": round(duration_minutes, 2),
        "energy_kwh": round(energy_kwh, 6),
        "carbon_kg": round(
            _carbon_kg(energy_kwh, carbon_intensity_g_per_kwh),
            6,
        ),
        "post_temperature_celsius": round(run_gpu.temperature, 2),
        "post_utilization_percent": round(run_gpu.utilization, 2),
    }


def _simulated_actual_run(
    predicted_run: dict[str, float],
    seed: str,
    carbon_intensity_g_per_kwh: float,
) -> dict[str, float]:
    """
    Compute repeatable post-run values from synthetic telemetry.

    The small deterministic variation represents runtime noise while keeping
    every demonstration reproducible.
    """

    power_factor = _stable_fraction(f"{seed}:power", 0.95, 1.06)
    duration_factor = _stable_fraction(f"{seed}:duration", 0.94, 1.08)

    average_power_watts = predicted_run["average_power_watts"] * power_factor
    duration_minutes = predicted_run["duration_minutes"] * duration_factor
    energy_kwh = _energy_kwh(average_power_watts, duration_minutes)

    return {
        "average_power_watts": round(average_power_watts, 2),
        "duration_minutes": round(duration_minutes, 2),
        "energy_kwh": round(energy_kwh, 6),
        "carbon_kg": round(
            _carbon_kg(energy_kwh, carbon_intensity_g_per_kwh),
            6,
        ),
    }


def _prediction_accuracy(predicted: float, actual: float) -> float:
    if actual <= 0:
        return 100.0 if predicted == actual else 0.0
    error_percent = abs(actual - predicted) / actual * 100.0
    return round(max(0.0, 100.0 - error_percent), 2)


def build_proof_record(
    *,
    workload: Workload,
    gpus: list[GPUTelemetry],
    workload_index: int,
    mode: OperatingMode,
    carbon_intensity_g_per_kwh: float,
    run_id: str,
) -> dict[str, Any]:
    """Run one fair A/B simulation and return its complete proof record."""

    if carbon_intensity_g_per_kwh < 0:
        raise ValueError("carbon_intensity_g_per_kwh cannot be negative.")

    eco_gpus = deepcopy(gpus)
    baseline_gpus = deepcopy(gpus)

    placement = select_best_gpu(eco_gpus, workload)
    optimized_gpu = placement["selected_gpu"]
    decision = make_decision(optimized_gpu, workload, mode)
    baseline_gpu = select_round_robin_baseline_gpu(
        baseline_gpus,
        workload_index,
    )

    optimized_prediction = _predicted_run(
        optimized_gpu,
        workload,
        carbon_intensity_g_per_kwh,
    )
    baseline_prediction = _predicted_run(
        baseline_gpu,
        workload,
        carbon_intensity_g_per_kwh,
    )

    optimized_actual = _simulated_actual_run(
        optimized_prediction,
        f"{workload.workload_id}:{optimized_gpu.gpu_id}",
        carbon_intensity_g_per_kwh,
    )
    baseline_actual = _simulated_actual_run(
        baseline_prediction,
        f"{workload.workload_id}:{baseline_gpu.gpu_id}",
        carbon_intensity_g_per_kwh,
    )

    predicted_energy_saved = (
        baseline_prediction["energy_kwh"]
        - optimized_prediction["energy_kwh"]
    )
    predicted_carbon_saved = (
        baseline_prediction["carbon_kg"]
        - optimized_prediction["carbon_kg"]
    )
    actual_energy_saved = (
        baseline_actual["energy_kwh"]
        - optimized_actual["energy_kwh"]
    )
    actual_carbon_saved = (
        baseline_actual["carbon_kg"]
        - optimized_actual["carbon_kg"]
    )

    optimized_energy_error = (
        optimized_actual["energy_kwh"]
        - optimized_prediction["energy_kwh"]
    )
    if optimized_prediction["energy_kwh"] > 0:
        optimized_energy_error_percent = (
            optimized_energy_error
            / optimized_prediction["energy_kwh"]
            * 100.0
        )
    else:
        optimized_energy_error_percent = 0.0

    saving_error = actual_energy_saved - predicted_energy_saved
    verified = actual_energy_saved > 0

    if verified:
        reason = (
            f"EcoTensor used {optimized_gpu.gpu_id} at "
            f"{optimized_actual['average_power_watts']:.0f} W average instead "
            f"of {baseline_gpu.gpu_id} at "
            f"{baseline_actual['average_power_watts']:.0f} W."
        )
    elif abs(actual_energy_saved) < 0.000001:
        reason = (
            "EcoTensor and the baseline used nearly the same simulated "
            "energy, so no extra saving was verified."
        )
    else:
        reason = (
            "This run did not verify an energy saving, so the result is "
            "kept as honest negative evidence."
        )

    return {
        "proof_id": f"PROOF-{uuid4().hex[:10].upper()}",
        "run_id": run_id,
        "created_at": utc_now(),
        "workload": asdict(workload),
        "operating_mode": mode.value,
        "decision": {
            "action": decision["action"],
            "ecoscore": decision["ecoscore"],
            "rating": decision["rating"],
            "explanation": decision["explanation"],
            "placement_safe": placement["placement_safe"],
        },
        "optimized": {
            "gpu_id": optimized_gpu.gpu_id,
            "prediction": optimized_prediction,
            "actual": optimized_actual,
        },
        "baseline": {
            "policy": BASELINE_POLICY_NAME,
            "gpu_id": baseline_gpu.gpu_id,
            "prediction": baseline_prediction,
            "actual": baseline_actual,
        },
        "comparison": {
            "predicted_energy_saved_kwh": round(predicted_energy_saved, 6),
            "predicted_carbon_saved_kg": round(predicted_carbon_saved, 6),
            "actual_energy_saved_kwh": round(actual_energy_saved, 6),
            "actual_carbon_saved_kg": round(actual_carbon_saved, 6),
            "actual_energy_saved_percent": round(
                actual_energy_saved / baseline_actual["energy_kwh"] * 100.0,
                2,
            )
            if baseline_actual["energy_kwh"] > 0
            else 0.0,
        },
        "verification": {
            "status": "Verified" if verified else "Not verified",
            "prediction_accuracy_percent": _prediction_accuracy(
                optimized_prediction["energy_kwh"],
                optimized_actual["energy_kwh"],
            ),
            "optimized_energy_error_kwh": round(
                optimized_energy_error,
                6,
            ),
            "optimized_energy_error_percent": round(
                optimized_energy_error_percent,
                2,
            ),
            "saving_error_kwh": round(saving_error, 6),
            "reason": reason,
        },
        "simulation": {
            "synthetic_gpu_data": True,
            "carbon_intensity_g_per_kwh": carbon_intensity_g_per_kwh,
            "measurement_note": (
                "Actual values are computed after a deterministic synthetic "
                "job run; they are simulated measurements, not physical "
                "meter readings."
            ),
        },
    }


def summarize_proof_records(
    records: list[dict[str, Any]],
    carbon_intensity_g_per_kwh: float,
) -> dict[str, Any]:
    total_jobs = len(records)
    verified_jobs = sum(
        1
        for record in records
        if record["verification"]["status"] == "Verified"
    )

    total_predicted_saved = sum(
        float(record["comparison"]["predicted_energy_saved_kwh"])
        for record in records
    )
    total_actual_saved = sum(
        float(record["comparison"]["actual_energy_saved_kwh"])
        for record in records
    )
    total_actual_carbon_saved = sum(
        float(record["comparison"]["actual_carbon_saved_kg"])
        for record in records
    )
    total_baseline_energy = sum(
        float(record["baseline"]["actual"]["energy_kwh"])
        for record in records
    )
    total_optimized_energy = sum(
        float(record["optimized"]["actual"]["energy_kwh"])
        for record in records
    )
    average_accuracy = (
        sum(
            float(record["verification"]["prediction_accuracy_percent"])
            for record in records
        )
        / total_jobs
        if total_jobs
        else 0.0
    )

    return {
        "total_jobs": total_jobs,
        "verified_jobs": verified_jobs,
        "not_verified_jobs": total_jobs - verified_jobs,
        "verification_rate_percent": round(
            verified_jobs / total_jobs * 100.0,
            2,
        )
        if total_jobs
        else 0.0,
        "total_predicted_energy_saved_kwh": round(
            total_predicted_saved,
            6,
        ),
        "total_actual_energy_saved_kwh": round(total_actual_saved, 6),
        "total_actual_carbon_saved_kg": round(
            total_actual_carbon_saved,
            6,
        ),
        "total_baseline_actual_energy_kwh": round(
            total_baseline_energy,
            6,
        ),
        "total_optimized_actual_energy_kwh": round(
            total_optimized_energy,
            6,
        ),
        "actual_energy_saving_percent": round(
            total_actual_saved / total_baseline_energy * 100.0,
            2,
        )
        if total_baseline_energy > 0
        else 0.0,
        "average_prediction_accuracy_percent": round(
            average_accuracy,
            2,
        ),
        "carbon_intensity_g_per_kwh": carbon_intensity_g_per_kwh,
        "baseline_policy": BASELINE_POLICY_NAME,
        "measurement_scope": "Deterministic synthetic GPU job runs",
    }


def run_proof_simulation(
    *,
    workloads: list[Workload],
    gpus: list[GPUTelemetry],
    mode: OperatingMode = OperatingMode.BALANCED,
    carbon_intensity_g_per_kwh: float = DEFAULT_CARBON_INTENSITY_G_PER_KWH,
) -> dict[str, Any]:
    """Run estimate-vs-actual and baseline comparisons for several jobs."""

    if not workloads:
        raise ValueError("At least one workload is required.")
    if not gpus:
        raise ValueError("At least one GPU is required.")
    if carbon_intensity_g_per_kwh < 0:
        raise ValueError("carbon_intensity_g_per_kwh cannot be negative.")

    run_id = f"RUN-{uuid4().hex[:10].upper()}"
    records = [
        build_proof_record(
            workload=deepcopy(workload),
            gpus=deepcopy(gpus),
            workload_index=index,
            mode=mode,
            carbon_intensity_g_per_kwh=carbon_intensity_g_per_kwh,
            run_id=run_id,
        )
        for index, workload in enumerate(workloads)
    ]

    return {
        "run_id": run_id,
        "created_at": utc_now(),
        "mode": mode.value,
        "summary": summarize_proof_records(
            records,
            carbon_intensity_g_per_kwh,
        ),
        "items": records,
    }
