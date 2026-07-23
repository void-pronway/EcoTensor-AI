from backend.core.risk_assessment import assess_risks
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload


UNSAFE_RISK_LEVELS = {"High", "Critical"}


def evaluate_safety_boundary(
    gpu: GPUTelemetry,
    workload: Workload,
) -> dict[str, object]:
    """
    Check whether an energy-saving action is safe.

    Energy optimization is allowed only when deadline,
    thermal, and workload risks remain within safe limits.
    """

    risks = assess_risks(gpu, workload)
    blocking_reasons = []

    if risks["deadline_risk"] in UNSAFE_RISK_LEVELS:
        blocking_reasons.append(
            f"Deadline risk is {risks['deadline_risk']}"
        )

    if risks["thermal_risk"] in UNSAFE_RISK_LEVELS:
        blocking_reasons.append(
            f"Thermal risk is {risks['thermal_risk']}"
        )

    if risks["workload_risk"] in UNSAFE_RISK_LEVELS:
        blocking_reasons.append(
            f"Workload risk is {risks['workload_risk']}"
        )

    optimization_allowed = len(blocking_reasons) == 0

    if optimization_allowed:
        explanation = (
            "Energy-saving optimization is allowed because "
            "deadline, thermal, and workload risks are safe."
        )
    else:
        explanation = (
            "Energy-saving optimization is blocked because: "
            + "; ".join(blocking_reasons)
        )

    return {
        "optimization_allowed": optimization_allowed,
        "blocking_reasons": blocking_reasons,
        "explanation": explanation,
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

    result = evaluate_safety_boundary(
        sample_gpu,
        sample_workload,
    )

    print("==============================================")
    print("       EcoTensor AI Safety Boundary")
    print("==============================================")
    print(f"GPU: {sample_gpu.gpu_id}")
    print(f"Workload: {sample_workload.name}")
    print(
        f"Optimization allowed: "
        f"{result['optimization_allowed']}"
    )
    print(f"Explanation: {result['explanation']}")