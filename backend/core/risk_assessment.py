from backend.core.deadline_risk import calculate_deadline_risk
from backend.core.energy_waste_risk import calculate_energy_waste_risk
from backend.core.thermal_risk import calculate_thermal_risk
from backend.core.workload_risk import calculate_workload_risk
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


RISK_LEVELS = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Critical": 4,
}


def assess_risks(
    gpu: GPUTelemetry,
    workload: Workload,
) -> dict[str, str]:
    """
    Combine all EcoTensor AI risk calculations.
    """

    deadline_risk = calculate_deadline_risk(workload)
    thermal_risk = calculate_thermal_risk(gpu)
    workload_risk = calculate_workload_risk(workload)
    energy_waste_risk = calculate_energy_waste_risk(gpu)

    individual_risks = [
        deadline_risk,
        thermal_risk,
        workload_risk,
        energy_waste_risk,
    ]

    overall_risk = max(
        individual_risks,
        key=lambda risk: RISK_LEVELS[risk],
    )

    return {
        "deadline_risk": deadline_risk,
        "thermal_risk": thermal_risk,
        "workload_risk": workload_risk,
        "energy_waste_risk": energy_waste_risk,
        "overall_risk": overall_risk,
    }


if __name__ == "__main__":
    sample_gpu = GPUTelemetry(
        gpu_id="GPU-1",
        temperature=82,
        utilization=90,
        power_usage=238,
        idle_time=0,
        workload="Fraud Detection Service",
    )

    sample_workload = Workload(
        workload_id="JOB-004",
        name="Fraud Detection Service",
        workload_type="Real-Time",
        priority="High",
        deadline_minutes=5,
        estimated_duration_minutes=4,
        delay_tolerant=False,
        assigned_gpu_id="GPU-1",
    )

    assessment = assess_risks(sample_gpu, sample_workload)

    print("==============================================")
    print("       EcoTensor AI Risk Assessment")
    print("==============================================")
    print(f"Deadline risk: {assessment['deadline_risk']}")
    print(f"Thermal risk: {assessment['thermal_risk']}")
    print(f"Workload risk: {assessment['workload_risk']}")
    print(f"Energy-waste risk: {assessment['energy_waste_risk']}")
    print(f"Overall risk: {assessment['overall_risk']}")