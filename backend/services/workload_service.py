from dataclasses import asdict

from backend.simulator.workload_queue import (
    create_sample_workload_queue,
)


def get_dashboard_workloads() -> list[dict[str, object]]:
    """
    Return the workload queue in a dashboard-friendly format.
    """

    workloads = create_sample_workload_queue()

    return [
        asdict(workload)
        for workload in workloads
    ]


def get_workload_summary(
    workloads: list[dict[str, object]],
) -> dict[str, int]:
    """
    Calculate summary information for the workload queue.
    """

    total_workloads = len(workloads)

    high_priority_workloads = sum(
        1
        for workload in workloads
        if str(workload["priority"]).lower() == "high"
    )

    delay_tolerant_workloads = sum(
        1
        for workload in workloads
        if bool(workload["delay_tolerant"])
    )

    urgent_workloads = sum(
        1
        for workload in workloads
        if (
            workload["deadline_minutes"] is not None
            and int(workload["deadline_minutes"]) <= 10
        )
    )

    assigned_workloads = sum(
        1
        for workload in workloads
        if workload["assigned_gpu_id"] is not None
    )

    return {
        "total_workloads": total_workloads,
        "high_priority_workloads": high_priority_workloads,
        "delay_tolerant_workloads": delay_tolerant_workloads,
        "urgent_workloads": urgent_workloads,
        "assigned_workloads": assigned_workloads,
    }


if __name__ == "__main__":
    workload_queue = get_dashboard_workloads()
    workload_summary = get_workload_summary(
        workload_queue
    )

    print("==============================================")
    print("       EcoTensor AI Workload Service")
    print("==============================================")

    for workload in workload_queue:
        print(
            f"{workload['workload_id']} | "
            f"Name: {workload['name']} | "
            f"Type: {workload['workload_type']} | "
            f"Priority: {workload['priority']} | "
            f"Deadline: {workload['deadline_minutes']} min | "
            f"Delay tolerant: {workload['delay_tolerant']} | "
            f"Assigned GPU: {workload['assigned_gpu_id']}"
        )

    print("----------------------------------------------")
    print(
        f"Total workloads: "
        f"{workload_summary['total_workloads']}"
    )
    print(
        f"High-priority workloads: "
        f"{workload_summary['high_priority_workloads']}"
    )
    print(
        f"Delay-tolerant workloads: "
        f"{workload_summary['delay_tolerant_workloads']}"
    )
    print(
        f"Urgent workloads: "
        f"{workload_summary['urgent_workloads']}"
    )
    print(
        f"Assigned workloads: "
        f"{workload_summary['assigned_workloads']}"
    )