from backend.core.operating_modes import (
    OperatingMode,
    get_mode_config,
)

from backend.core.ecoscore import calculate_ecoscore
from backend.core.risk_assessment import assess_risks
from backend.core.safety_boundary import evaluate_safety_boundary
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


UNSAFE_RISKS = {"High", "Critical"}


def make_decision(
    gpu: GPUTelemetry,
    workload: Workload,
    mode: OperatingMode = OperatingMode.BALANCED,
) -> dict[str, object]:
    """
    Generate a safe, explainable, and mode-aware recommendation
    for one GPU-workload combination.
    """

    ecoscore_result = calculate_ecoscore(gpu, workload)
    safety_result = evaluate_safety_boundary(gpu, workload)
    risks = assess_risks(gpu, workload)
    mode_config = get_mode_config(mode)

    score = int(ecoscore_result["score"])
    optimization_allowed = bool(
        safety_result["optimization_allowed"]
    )

    # Safety rules override every operating mode.
    if risks["thermal_risk"] in UNSAFE_RISKS:
        action = "Move workload"
        explanation = (
            f"Move {workload.name} away from {gpu.gpu_id} "
            f"because thermal risk is "
            f"{risks['thermal_risk']}. "
            f"The safety boundary overrides {mode.value} mode."
        )

    elif (
        risks["deadline_risk"] in UNSAFE_RISKS
        or risks["workload_risk"] in UNSAFE_RISKS
    ):
        action = "Run now"
        explanation = (
            f"Run {workload.name} immediately because deadline "
            f"or workload risk is unsafe. The safety boundary "
            f"overrides {mode.value} mode."
        )

    # Performance mode avoids optional delays.
    elif mode == OperatingMode.PERFORMANCE:
        action = "Run now"
        explanation = (
            f"Run {workload.name} now because Performance mode "
            f"prioritizes execution speed. The EcoScore is "
            f"{score}/100."
        )

    # Eco mode accepts a higher score threshold before running.
    elif (
        mode == OperatingMode.ECO
        and mode_config.allow_delay
        and workload.delay_tolerant
        and score < 80
    ):
        action = "Delay workload"
        explanation = (
            f"Delay {workload.name} because Eco mode prioritizes "
            f"energy efficiency and the current EcoScore is "
            f"{score}/100."
        )

    # Balanced mode delays only clearly inefficient combinations.
    elif (
        mode == OperatingMode.BALANCED
        and mode_config.allow_delay
        and workload.delay_tolerant
        and score < 60
    ):
        action = "Delay workload"
        explanation = (
            f"Delay {workload.name} because Balanced mode found "
            f"the current EcoScore of {score}/100 too low."
        )

    elif optimization_allowed and score >= 60:
        action = "Run now"
        explanation = (
            f"Run {workload.name} on {gpu.gpu_id}. The EcoScore "
            f"is {score}/100 and all safety boundaries are "
            f"satisfied in {mode.value} mode."
        )

    else:
        action = "Keep current placement"
        explanation = (
            f"Keep the current placement because no safer or "
            f"more efficient action is available in "
            f"{mode.value} mode."
        )

    return {
        "mode": mode.value,
        "action": action,
        "explanation": explanation,
        "ecoscore": score,
        "rating": ecoscore_result["rating"],
        "optimization_allowed": optimization_allowed,
        "risks": risks,
        "mode_config": mode_config,
    }


if __name__ == "__main__":
    sample_gpu = GPUTelemetry(
        gpu_id="GPU-2",
        temperature=65,
        utilization=55,
        power_usage=150,
        idle_time=0,
        workload="Current Workload",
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

    print("==============================================")
    print("     EcoTensor AI Mode-Aware Decisions")
    print("==============================================")

    for mode in OperatingMode:
        decision = make_decision(
            sample_gpu,
            sample_workload,
            mode,
        )

        print(f"\nMode: {decision['mode']}")
        print(f"EcoScore: {decision['ecoscore']}/100")
        print(f"Action: {decision['action']}")
        print(f"Explanation: {decision['explanation']}")
    