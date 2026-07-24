from backend.models.gpu_telemetry import GPUTelemetry


def calculate_thermal_risk(gpu: GPUTelemetry) -> str:
    """
    Calculate thermal risk from the current GPU temperature.

    Returns:
        "Low", "Medium", "High", or "Critical"
    """

    if gpu.temperature >= 85:
        return "Critical"

    if gpu.temperature >= 75:
        return "High"

    if gpu.temperature >= 60:
        return "Medium"

    return "Low"


if __name__ == "__main__":
    sample_gpu = GPUTelemetry(
        gpu_id="GPU-1",
        temperature=82,
        utilization=90,
        power_usage=238,
        idle_time=0,
        workload="LLM Inference",
    )

    risk = calculate_thermal_risk(sample_gpu)

    print("==============================================")
    print("        EcoTensor AI Thermal Risk")
    print("==============================================")
    print(f"GPU: {sample_gpu.gpu_id}")
    print(f"Temperature: {sample_gpu.temperature}°C")
    print(f"Thermal risk: {risk}")