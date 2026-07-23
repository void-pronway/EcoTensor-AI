from backend.models.workload import Workload


def create_sample_workload_queue() -> list[Workload]:
    """
    Create sample AI workloads for the EcoTensor AI simulation.
    """

    return [
        Workload(
            workload_id="JOB-001",
            name="Customer Support LLM",
            workload_type="Inference",
            priority="High",
            deadline_minutes=10,
            estimated_duration_minutes=8,
            delay_tolerant=False,
        ),
        Workload(
            workload_id="JOB-002",
            name="Nightly Data Processing",
            workload_type="Batch",
            priority="Low",
            deadline_minutes=120,
            estimated_duration_minutes=30,
            delay_tolerant=True,
        ),
        Workload(
            workload_id="JOB-003",
            name="Image Classification Training",
            workload_type="Training",
            priority="Medium",
            deadline_minutes=90,
            estimated_duration_minutes=45,
            delay_tolerant=True,
        ),
        Workload(
            workload_id="JOB-004",
            name="Fraud Detection Service",
            workload_type="Real-Time",
            priority="High",
            deadline_minutes=5,
            estimated_duration_minutes=4,
            delay_tolerant=False,
        ),
    ]


if __name__ == "__main__":
    workload_queue = create_sample_workload_queue()

    print("==============================================")
    print("       EcoTensor AI Workload Queue")
    print("==============================================")

    for workload in workload_queue:
        print(
            f"{workload.workload_id} | "
            f"Name: {workload.name} | "
            f"Type: {workload.workload_type} | "
            f"Priority: {workload.priority} | "
            f"Deadline: {workload.deadline_minutes} min | "
            f"Duration: {workload.estimated_duration_minutes} min | "
            f"Delay Tolerant: {workload.delay_tolerant}"
        )