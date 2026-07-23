from backend.models.workload import Workload


def calculate_deadline_risk(workload: Workload) -> str:
    """
    Calculate the deadline risk of a workload.

    Returns:
        "Low", "Medium", "High", or "Critical"
    """

    # A workload without a deadline has no immediate deadline pressure.
    if workload.deadline_minutes is None:
        return "Low"

    time_remaining = workload.deadline_minutes
    execution_time = workload.estimated_duration_minutes

    # Slack time means how much extra time remains after execution.
    slack_time = time_remaining - execution_time

    # The workload cannot finish before its deadline.
    if slack_time <= 0:
        return "Critical"

    # Very little extra time is available.
    if slack_time <= 5:
        return "High"

    # High-priority and non-delay-tolerant jobs require extra protection.
    if (
        workload.priority == "High"
        and not workload.delay_tolerant
        and slack_time <= 15
    ):
        return "High"

    # The workload has some flexibility, but should still be monitored.
    if slack_time <= 30:
        return "Medium"

    return "Low"



if __name__ == "__main__":
    sample_workload = Workload(
        workload_id="JOB-001",
        name="Customer Support LLM",
        workload_type="Inference",
        priority="High",
        deadline_minutes=10,
        estimated_duration_minutes=8,
        delay_tolerant=False,
    )

    risk = calculate_deadline_risk(sample_workload)

    print("==============================================")
    print("       EcoTensor AI Deadline Risk")
    print("==============================================")
    print(f"Workload: {sample_workload.name}")
    print(f"Deadline remaining: {sample_workload.deadline_minutes} min")
    print(
        f"Estimated duration: "
        f"{sample_workload.estimated_duration_minutes} min"
    )
    print(f"Deadline risk: {risk}")