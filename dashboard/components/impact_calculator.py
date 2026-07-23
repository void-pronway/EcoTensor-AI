def calculate_impact(
    baseline_power_w: float,
    optimized_power_w: float,
    duration_minutes: int,
    electricity_rate_per_kwh: float,
    carbon_factor_kg_per_kwh: float,
    baseline_temperature_c: float,
    optimized_temperature_c: float,
) -> dict:
    """
    Calculate before-vs-after energy, cost, carbon,
    and temperature impact estimates.
    """

    if duration_minutes <= 0:
        raise ValueError("Duration must be greater than zero.")

    duration_hours = duration_minutes / 60

    baseline_energy_kwh = (
        baseline_power_w / 1000
    ) * duration_hours

    optimized_energy_kwh = (
        optimized_power_w / 1000
    ) * duration_hours

    energy_saved_kwh = max(
        0,
        baseline_energy_kwh - optimized_energy_kwh,
    )

    cost_saved = (
        energy_saved_kwh * electricity_rate_per_kwh
    )

    carbon_reduced_kg = (
        energy_saved_kwh * carbon_factor_kg_per_kwh
    )

    temperature_reduction_c = max(
        0,
        baseline_temperature_c - optimized_temperature_c,
    )

    return {
        "baseline_energy_kwh": round(baseline_energy_kwh, 3),
        "optimized_energy_kwh": round(optimized_energy_kwh, 3),
        "energy_saved_kwh": round(energy_saved_kwh, 3),
        "cost_saved": round(cost_saved, 2),
        "carbon_reduced_kg": round(carbon_reduced_kg, 3),
        "temperature_reduction_c": round(
            temperature_reduction_c,
            1,
        ),
    }