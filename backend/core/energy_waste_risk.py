from backend.models.gpu_telemetry import GPUTelemetry


def calculate_energy_waste_risk(gpu: GPUTelemetry) -> str:
    """
    Calculate energy-waste risk using utilization, power usage,
    idle time, and workload presence.

    Returns:
        "Low", "Medium", "High", or "Critical"
    """

    # Very low utilization with unusually high power consumption
    # indicates severe energy waste.
    if gpu.utilization <= 10 and gpu.power_usage >= 180:
        return "Critical"

    # A GPU with no workload that has remained idle for a long time
    # is a strong candidate for power-saving action.
    if gpu.workload is None and gpu.idle_time >= 20:
        return "High"

    # Low utilization combined with high power use indicates waste.
    if gpu.utilization <= 20 and gpu.power_usage >= 120:
        return "High"

    # An idle or lightly used GPU still presents some energy waste.
    if (
        gpu.workload is None
        or gpu.idle_time >= 10
        or gpu.utilization <= 20
    ):
        return "Medium"

    # Moderate utilization with high power consumption
    # should also be monitored.
    if gpu.utilization < 40 and gpu.power_usage >= 150:
        return "Medium"

    return "Low"



if __name__ == "__main__":
    sample_gpu = GPUTelemetry(
        gpu_id="GPU-3",
        temperature=30,
        utilization=0,
        power_usage=40,
        idle_time=25,
        workload=None,
    )

    risk = calculate_energy_waste_risk(sample_gpu)

    print("==============================================")
    print("      EcoTensor AI Energy-Waste Risk")
    print("==============================================")
    print(f"GPU: {sample_gpu.gpu_id}")
    print(f"Utilization: {sample_gpu.utilization}%")
    print(f"Power usage: {sample_gpu.power_usage}W")
    print(f"Idle time: {sample_gpu.idle_time} min")
    print(f"Workload: {sample_gpu.workload}")
    print(f"Energy-waste risk: {risk}")
    