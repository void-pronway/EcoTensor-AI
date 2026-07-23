from backend.core.ecoscore import calculate_ecoscore
from backend.core.risk_assessment import assess_risks
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


UNSAFE_THERMAL_RISKS = {"High", "Critical"}

RISK_LEVELS = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Critical": 4,
}


def select_best_gpu(
    gpus: list[GPUTelemetry],
    workload: Workload,
) -> dict[str, object]:
    """
    Compare multiple GPUs and select the safest and most
    energy-efficient GPU for a workload.
    """

    if not gpus:
        raise ValueError("At least one GPU is required.")

    evaluations = []

    for gpu in gpus:
        ecoscore_result = calculate_ecoscore(gpu, workload)
        risks = assess_risks(gpu, workload)

        evaluations.append(
            {
                "gpu": gpu,
                "ecoscore": ecoscore_result["score"],
                "rating": ecoscore_result["rating"],
                "deadline_risk": risks["deadline_risk"],
                "thermal_risk": risks["thermal_risk"],
                "workload_risk": risks["workload_risk"],
                "energy_waste_risk": risks["energy_waste_risk"],
                "thermal_safe": (
                    risks["thermal_risk"]
                    not in UNSAFE_THERMAL_RISKS
                ),
            }
        )

    # First consider only thermally safe GPUs.
    safe_evaluations = [
        evaluation
        for evaluation in evaluations
        if evaluation["thermal_safe"]
    ]

    if safe_evaluations:
        selected = max(
            safe_evaluations,
            key=lambda evaluation: (
                evaluation["ecoscore"],
                -evaluation["gpu"].temperature,
                -evaluation["gpu"].power_usage,
            ),
        )

        placement_safe = True
        explanation = (
            f"{selected['gpu'].gpu_id} was selected because it "
            f"has the highest EcoScore among thermally safe GPUs."
        )

    else:
        # If every GPU is thermally unsafe, choose the least risky one
        # but require operator review.
        selected = min(
            evaluations,
            key=lambda evaluation: (
                RISK_LEVELS[evaluation["thermal_risk"]],
                evaluation["gpu"].temperature,
                -evaluation["ecoscore"],
            ),
        )

        placement_safe = False
        explanation = (
            f"No thermally safe GPU is available. "
            f"{selected['gpu'].gpu_id} has the lowest thermal risk, "
            f"but operator review is required."
        )

    return {
        "selected_gpu": selected["gpu"],
        "ecoscore": selected["ecoscore"],
        "rating": selected["rating"],
        "placement_safe": placement_safe,
        "explanation": explanation,
        "selected_risks": {
            "deadline_risk": selected["deadline_risk"],
            "thermal_risk": selected["thermal_risk"],
            "workload_risk": selected["workload_risk"],
            "energy_waste_risk": selected["energy_waste_risk"],
        },
        "evaluations": evaluations,
    }




if __name__ == "__main__":
    sample_gpus = [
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

    sample_workload = Workload(
        workload_id="JOB-002",
        name="Nightly Data Processing",
        workload_type="Batch",
        priority="Low",
        deadline_minutes=120,
        estimated_duration_minutes=30,
        delay_tolerant=True,
    )

    result = select_best_gpu(
        sample_gpus,
        sample_workload,
    )

    print("==============================================")
    print("       EcoTensor AI GPU Placement")
    print("==============================================")

    for evaluation in result["evaluations"]:
        gpu = evaluation["gpu"]

        print(
            f"{gpu.gpu_id} | "
            f"EcoScore: {evaluation['ecoscore']}/100 | "
            f"Thermal risk: {evaluation['thermal_risk']} | "
            f"Safe: {evaluation['thermal_safe']}"
        )

    selected_gpu = result["selected_gpu"]

    print("----------------------------------------------")
    print(f"Selected GPU: {selected_gpu.gpu_id}")
    print(f"Selected EcoScore: {result['ecoscore']}/100")
    print(f"Placement safe: {result['placement_safe']}")
    print(f"Explanation: {result['explanation']}")