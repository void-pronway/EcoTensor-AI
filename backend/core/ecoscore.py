from backend.core.risk_assessment import assess_risks
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


DEADLINE_POINTS = {
    "Low": 10,
    "Medium": 7,
    "High": 3,
    "Critical": 0,
}

WORKLOAD_POINTS = {
    "Low": 5,
    "Medium": 4,
    "High": 2,
    "Critical": 0,
}


def calculate_ecoscore(
    gpu: GPUTelemetry,
    workload: Workload,
) -> dict[str, object]:
    """
    Calculate an explainable EcoScore from 0 to 100.

    A higher score represents a safer and more energy-efficient
    GPU-workload combination.
    """

    risks = assess_risks(gpu, workload)

    # Maximum: 30 points
    if gpu.temperature < 60:
        thermal_points = 30
    elif gpu.temperature < 75:
        thermal_points = 22
    elif gpu.temperature < 85:
        thermal_points = 10
    else:
        thermal_points = 0

    # Maximum: 25 points
    if gpu.utilization <= 30:
        capacity_points = 25
    elif gpu.utilization <= 60:
        capacity_points = 18
    elif gpu.utilization <= 80:
        capacity_points = 10
    else:
        capacity_points = 2

    # Maximum: 20 points
    if gpu.power_usage <= 100:
        power_points = 20
    elif gpu.power_usage <= 160:
        power_points = 15
    elif gpu.power_usage <= 220:
        power_points = 8
    else:
        power_points = 2

    # Maximum: 10 points
    if gpu.workload is None and gpu.idle_time >= 20:
        idle_points = 10
    elif gpu.workload is None and gpu.idle_time >= 10:
        idle_points = 7
    elif gpu.workload is None and gpu.idle_time >= 5:
        idle_points = 4
    else:
        idle_points = 0

    deadline_points = DEADLINE_POINTS[risks["deadline_risk"]]
    workload_points = WORKLOAD_POINTS[risks["workload_risk"]]

    score = (
        thermal_points
        + capacity_points
        + power_points
        + idle_points
        + deadline_points
        + workload_points
    )

    score = max(0, min(score, 100))

    if score >= 80:
        rating = "Excellent"
    elif score >= 60:
        rating = "Good"
    elif score >= 40:
        rating = "Moderate"
    else:
        rating = "Poor"

    return {
        "score": score,
        "rating": rating,
        "thermal_points": thermal_points,
        "capacity_points": capacity_points,
        "power_points": power_points,
        "idle_points": idle_points,
        "deadline_points": deadline_points,
        "workload_points": workload_points,
        "risks": risks,
    }


if __name__ == "__main__":
    sample_gpu = GPUTelemetry(
        gpu_id="GPU-3",
        temperature=35,
        utilization=0,
        power_usage=40,
        idle_time=25,
        workload=None,
    )

    sample_workload = Workload(
        workload_id="JOB-002",
        name="Nightly Data Processing",
        workload_type="Batch",
        priority="Low",
        deadline_minutes=120,
        estimated_duration_minutes=30,
        delay_tolerant=True,
    )

    result = calculate_ecoscore(sample_gpu, sample_workload)

    print("==============================================")
    print("          EcoTensor AI EcoScore")
    print("==============================================")
    print(f"GPU: {sample_gpu.gpu_id}")
    print(f"Workload: {sample_workload.name}")
    print(f"Thermal points: {result['thermal_points']}/30")
    print(f"Capacity points: {result['capacity_points']}/25")
    print(f"Power points: {result['power_points']}/20")
    print(f"Idle points: {result['idle_points']}/10")
    print(f"Deadline points: {result['deadline_points']}/10")
    print(f"Workload points: {result['workload_points']}/5")
    print(f"EcoScore: {result['score']}/100")
    print(f"Rating: {result['rating']}")
    