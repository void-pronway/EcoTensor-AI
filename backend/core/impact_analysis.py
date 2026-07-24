from backend.models.gpu_telemetry import GPUTelemetry


def calculate_impact(
    baseline_gpu: GPUTelemetry,
    optimized_gpu: GPUTelemetry,
    duration_minutes: int,
    electricity_rate_per_kwh: float,
) -> dict[str, float]:
    """
    Compare baseline and EcoTensor-optimized GPU operation.

    Positive power, energy, cost, and temperature values indicate
    improvement. Utilization change is measured in percentage points.
    """

    if duration_minutes <= 0:
        raise ValueError(
            "duration_minutes must be greater than zero."
        )

    if electricity_rate_per_kwh < 0:
        raise ValueError(
            "electricity_rate_per_kwh cannot be negative."
        )

    duration_hours = duration_minutes / 60

    power_reduction_watts = (
        baseline_gpu.power_usage
        - optimized_gpu.power_usage
    )

    if baseline_gpu.power_usage > 0:
        power_reduction_percent = (
            power_reduction_watts
            / baseline_gpu.power_usage
            * 100
        )
    else:
        power_reduction_percent = 0.0

    baseline_energy_kwh = (
        baseline_gpu.power_usage
        * duration_hours
        / 1000
    )

    optimized_energy_kwh = (
        optimized_gpu.power_usage
        * duration_hours
        / 1000
    )

    energy_saved_kwh = (
        baseline_energy_kwh
        - optimized_energy_kwh
    )

    cost_saved = (
        energy_saved_kwh
        * electricity_rate_per_kwh
    )

    temperature_improvement = (
        baseline_gpu.temperature
        - optimized_gpu.temperature
    )

    utilization_change = (
        optimized_gpu.utilization
        - baseline_gpu.utilization
    )

    return {
        "duration_minutes": float(duration_minutes),
        "baseline_power_watts": round(
            baseline_gpu.power_usage,
            2,
        ),
        "optimized_power_watts": round(
            optimized_gpu.power_usage,
            2,
        ),
        "power_reduction_watts": round(
            power_reduction_watts,
            2,
        ),
        "power_reduction_percent": round(
            power_reduction_percent,
            2,
        ),
        "baseline_energy_kwh": round(
            baseline_energy_kwh,
            4,
        ),
        "optimized_energy_kwh": round(
            optimized_energy_kwh,
            4,
        ),
        "energy_saved_kwh": round(
            energy_saved_kwh,
            4,
        ),
        "cost_saved": round(
            cost_saved,
            4,
        ),
        "temperature_improvement_celsius": round(
            temperature_improvement,
            2,
        ),
        "utilization_change_points": round(
            utilization_change,
            2,
        ),
    }






if __name__ == "__main__":
    baseline_gpu = GPUTelemetry(
        gpu_id="GPU-1",
        temperature=75,
        utilization=85,
        power_usage=230,
        idle_time=0,
        workload="Nightly Data Processing",
    )

    optimized_gpu = GPUTelemetry(
        gpu_id="GPU-3",
        temperature=50,
        utilization=30,
        power_usage=106,
        idle_time=0,
        workload="Nightly Data Processing",
    )

    impact = calculate_impact(
        baseline_gpu=baseline_gpu,
        optimized_gpu=optimized_gpu,
        duration_minutes=60,
        electricity_rate_per_kwh=0.12,
    )

    print("==============================================")
    print("       EcoTensor AI Impact Analysis")
    print("==============================================")
    print(
        f"Power reduction: "
        f"{impact['power_reduction_watts']}W"
    )
    print(
        f"Power reduction percentage: "
        f"{impact['power_reduction_percent']}%"
    )
    print(
        f"Energy saved: "
        f"{impact['energy_saved_kwh']} kWh"
    )
    print(
        f"Estimated cost saved: "
        f"{impact['cost_saved']}"
    )
    print(
        f"Temperature improvement: "
        f"{impact['temperature_improvement_celsius']}°C"
    )
    print(
        f"Utilization change: "
        f"{impact['utilization_change_points']} "
        f"percentage points"
    )