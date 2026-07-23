from dataclasses import dataclass 

@dataclass
class GPUTelemetry:
    """
    Represents the current telemetry state of one GPU
    """

    gpu_id: str
    temperature: float
    utilization: float
    power_usage: float
    idle_time: int
    workedload: str | None