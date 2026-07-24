from backend.models.gpu_telemetry import GPUTelemetry


def create_gpu_snapshot() -> list[GPUTelemetry]:
    """
    Return a fresh GPU snapshot for dashboard demonstrations.

    Core EcoScore, risk, placement, and decision logic remain
    inside Pronoy's backend modules.
    """

    return [
        GPUTelemetry(
            gpu_id="GPU-1",
            temperature=78,
            utilization=85,
            power_usage=230,
            idle_time=0,
            workload="LLM Inference",
        ),
        GPUTelemetry(
            gpu_id="GPU-2",
            temperature=48,
            utilization=20,
            power_usage=95,
            idle_time=5,
            workload="Batch Processing",
        ),
        GPUTelemetry(
            gpu_id="GPU-3",
            temperature=35,
            utilization=0,
            power_usage=40,
            idle_time=25,
            workload=None,
        ),
        GPUTelemetry(
            gpu_id="GPU-4",
            temperature=65,
            utilization=70,
            power_usage=190,
            idle_time=0,
            workload="Model Training",
        ),
    ]