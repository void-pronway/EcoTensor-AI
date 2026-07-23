from backend.models.workload import Workload


def calculate_workload_risk(workload: Workload) -> str:
    """
    Calculate workload risk using priority, workload type,
    and delay tolerance.

    Returns:
        "Low", "Medium", "High", or "Critical"
    """

    priority = workload.priority.lower()
    workload_type = workload.workload_type.lower()

    # Real-time, high-priority workloads that cannot wait
    # require immediate protection.
    if (
        priority == "high"
        and workload_type == "real-time"
        and not workload.delay_tolerant
    ):
        return "Critical"

    # High-priority workloads that cannot be delayed.
    if priority == "high" and not workload.delay_tolerant:
        return "High"

    # Either high priority or no delay tolerance creates high risk.
    if priority == "high" or not workload.delay_tolerant:
        return "High"

    # Medium-priority, training, and inference workloads
    # should still be monitored.
    if priority == "medium" or workload_type in {"training", "inference"}:
        return "Medium"

    return "Low"




if __name__ == "__main__":
    sample_workload = Workload(
        workload_id="JOB-004",
        name="Fraud Detection Service",
        workload_type="Real-Time",
        priority="High",
        deadline_minutes=5,
        estimated_duration_minutes=4,
        delay_tolerant=False,
    )

    risk = calculate_workload_risk(sample_workload)

    print("==============================================")
    print("       EcoTensor AI Workload Risk")
    print("==============================================")
    print(f"Workload: {sample_workload.name}")
    print(f"Type: {sample_workload.workload_type}")
    print(f"Priority: {sample_workload.priority}")
    print(f"Delay tolerant: {sample_workload.delay_tolerant}")
    print(f"Workload risk: {risk}")