from dataclasses import asdict

from backend.core.impact_analysis import calculate_impact
from backend.models.gpu_telemetry import GPUTelemetry


def get_dashboard_impact(
    duration_minutes: int = 60,
    electricity_rate_per_kwh: float = 12.0,
    currency: str = "BDT",
    currency_symbol: str = "৳",
) -> dict[str, object]:
    """
    Return before-versus-after impact data for the dashboard.
    """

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
        duration_minutes=duration_minutes,
        electricity_rate_per_kwh=(
            electricity_rate_per_kwh
        ),
    )

    return {
        "baseline_gpu": asdict(baseline_gpu),
        "optimized_gpu": asdict(optimized_gpu),
        "impact": impact,
        "electricity_rate_per_kwh": (
        electricity_rate_per_kwh
    ),
    "currency": currency,
    "currency_symbol": currency_symbol,
}


if __name__ == "__main__":
    result = get_dashboard_impact()

    impact = result["impact"]

    print("==============================================")
    print("       EcoTensor AI Impact Service")
    print("==============================================")
    print(
        f"Baseline GPU: "
        f"{result['baseline_gpu']['gpu_id']}"
    )
    print(
        f"Optimized GPU: "
        f"{result['optimized_gpu']['gpu_id']}"
    )
    print(
        f"Power reduction: "
        f"{impact['power_reduction_watts']}W"
    )
    print(
        f"Energy saved: "
        f"{impact['energy_saved_kwh']} kWh"
    )
    print(
        f"Electricity rate: "
        f"{result['currency_symbol']}"
        f"{result['electricity_rate_per_kwh']} per kWh"
    )

    print(
        f"Estimated cost saved: "
        f"{result['currency_symbol']}"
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