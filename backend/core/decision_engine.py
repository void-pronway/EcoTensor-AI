from backend.core.ecoscore import calculate_ecoscore
from backend.core.risk_assessment import assess_risks
from backend.core.safety_boundary import evaluate_safety_boundary
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


UNSAFE_RISKS = {"High", "Critical"}


def make_decision(
    gpu: GPUTelemetry,
    workload: Workload,
) -> dict[str, object]:
    """
    Generate a safe and explainable recommendation for one
    GPU-workload combination.
    """

    ecoscore_result = calculate_ecoscore(gpu, workload)
    safety_result = evaluate_safety_boundary(gpu, workload)
    risks = assess_risks(gpu, workload)

    score = int(ecoscore_result["score"])
    optimization_allowed = bool(
        safety_result["optimization_allowed"]
    )

    # Protect the GPU when its temperature is unsafe.
    if risks["thermal_risk"] in UNSAFE_RISKS:
        action = "Move workload"
        explanation = (
            f"Move {workload.name} away from {gpu.gpu_id} "
            f"because thermal risk is "
            f"{risks['thermal_risk']}."
        )

    # Protect urgent and sensitive workloads.
    elif (
        risks["deadline_risk"] in UNSAFE_RISKS
        or risks["workload_risk"] in UNSAFE_RISKS
    ):
        action = "Run now"
        explanation = (
            f"Run {workload.name} without an energy-saving "
            f"delay because deadline or workload risk is unsafe."
        )

    # A strong EcoScore means this is a suitable combination.
    elif optimization_allowed and score >= 80:
        action = "Run now"
        explanation = (
            f"Run {workload.name} on {gpu.gpu_id}. "
            f"The EcoScore is {score}/100 and all safety "
            f"boundaries are satisfied."
        )

    # A flexible workload may wait when the combination is inefficient.
    elif (
        optimization_allowed
        and workload.delay_tolerant
        and score < 60
    ):
        action = "Delay workload"
        explanation = (
            f"Delay {workload.name} because it is delay tolerant "
            f"and the current EcoScore is only {score}/100."
        )

    else:
        action = "Keep current placement"
        explanation = (
            f"Keep {workload.name} on its current placement "
            f"because no safer or more efficient action is required."
        )

    return {
        "action": action,
        "explanation": explanation,
        "ecoscore": score,
        "rating": ecoscore_result["rating"],
        "optimization_allowed": optimization_allowed,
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

    decision = make_decision(
        sample_gpu,
        sample_workload,
    )

    print("==============================================")
    print("       EcoTensor AI Decision Engine")
    print("==============================================")
    print(f"GPU: {sample_gpu.gpu_id}")
    print(f"Workload: {sample_workload.name}")
    print(f"EcoScore: {decision['ecoscore']}/100")
    print(f"Rating: {decision['rating']}")
    print(
        f"Optimization allowed: "
        f"{decision['optimization_allowed']}"
    )
    print(f"Recommended action: {decision['action']}")
    print(f"Explanation: {decision['explanation']}")


    