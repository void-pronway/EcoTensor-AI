from dataclasses import dataclass


@dataclass
class Workload:
    """
    Represents one AI workload waiting for or running on a GPU.
    """

    workload_id: str
    name: str
    workload_type: str
    priority: str
    deadline_minutes: int | None
    estimated_duration_minutes: int
    delay_tolerant: bool
    assigned_gpu_id: str | None = None