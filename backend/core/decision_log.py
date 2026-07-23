import json
from datetime import datetime, timezone
from pathlib import Path

from backend.models.decision_output import DecisionOutput


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_LOG_PATH = PROJECT_ROOT / "data" / "decision_log.jsonl"


def log_decision(
    decision: DecisionOutput,
    log_path: Path = DEFAULT_LOG_PATH,
) -> dict[str, object]:
    """
    Save one EcoTensor AI decision as a JSON record.
    """

    log_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **decision.to_dict(),
    }

    with log_path.open(
        mode="a",
        encoding="utf-8",
    ) as log_file:
        log_file.write(
            json.dumps(record, ensure_ascii=False) + "\n"
        )

    return record


def read_decision_log(
    log_path: Path = DEFAULT_LOG_PATH,
) -> list[dict[str, object]]:
    """
    Read all previously stored decision records.
    """

    if not log_path.exists():
        return []

    records = []

    with log_path.open(
        mode="r",
        encoding="utf-8",
    ) as log_file:
        for line in log_file:
            if line.strip():
                records.append(json.loads(line))

    return records


if __name__ == "__main__":
    sample_decision = DecisionOutput(
        workload_id="JOB-002",
        workload_name="Nightly Data Processing",
        selected_gpu_id="GPU-3",
        operating_mode="Balanced",
        ecoscore=100,
        rating="Excellent",
        recommended_action="Run now",
        explanation=(
            "The workload can safely run on the selected GPU."
        ),
        deadline_risk="Low",
        thermal_risk="Low",
        workload_risk="Low",
        energy_waste_risk="High",
        overall_risk="High",
        placement_safe=True,
        optimization_allowed=True,
        assignment_applied=True,
        post_temperature=50,
        post_utilization=35,
        post_power_usage=117,
    )

    saved_record = log_decision(sample_decision)
    stored_records = read_decision_log()

    print("==============================================")
    print("       EcoTensor AI Decision Log")
    print("==============================================")
    print(f"Saved workload: {saved_record['workload_name']}")
    print(f"Timestamp: {saved_record['timestamp']}")
    print(f"Total stored decisions: {len(stored_records)}")
    print(f"Log location: {DEFAULT_LOG_PATH}")