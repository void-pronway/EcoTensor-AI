from typing import cast

from backend.core.decision_log import log_decision

from backend.core.decision_engine import make_decision
from backend.core.gpu_placement import select_best_gpu
from backend.core.operating_modes import OperatingMode
from backend.models.decision_output import DecisionOutput
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload
from backend.simulator.simulator import create_sample_gpus
from backend.simulator.workload_queue import (
    create_sample_workload_queue,
)


def apply_workload_assignment(
    gpu: GPUTelemetry,
    workload: Workload,
) -> None:
    """
    Update GPU telemetry after assigning a workload.
    """

    utilization_increase_by_type = {
        "real-time": 25,
        "inference": 30,
        "batch": 35,
        "training": 50,
    }

    utilization_increase = utilization_increase_by_type.get(
        workload.workload_type.lower(),
        25,
    )

    gpu.utilization = min(
        100,
        gpu.utilization + utilization_increase,
    )

    gpu.power_usage = min(
        260,
        40 + int(gpu.utilization * 2.2),
    )

    target_temperature = 35 + int(
        gpu.utilization * 0.5
    )

    gpu.temperature = min(
        88,
        max(gpu.temperature, target_temperature),
    )

    gpu.idle_time = 0
    gpu.workload = workload.name
    workload.assigned_gpu_id = gpu.gpu_id


def process_workload(
    gpus: list[GPUTelemetry],
    workload: Workload,
    mode: OperatingMode,
) -> dict[str, object]:
    """
    Select a GPU and generate a raw decision for one workload.
    """

    placement_result = select_best_gpu(
        gpus,
        workload,
    )

    selected_gpu = cast(
        GPUTelemetry,
        placement_result["selected_gpu"],
    )

    decision = make_decision(
        selected_gpu,
        workload,
        mode,
    )

    return {
        "mode": mode.value,
        "workload": workload,
        "selected_gpu": selected_gpu,
        "placement": placement_result,
        "decision": decision,
    }


def build_decision_output(
    result: dict[str, object],
    assignment_applied: bool,
) -> DecisionOutput:
    """
    Convert an internal pipeline result into a structured output.
    """

    workload = cast(
        Workload,
        result["workload"],
    )

    selected_gpu = cast(
        GPUTelemetry,
        result["selected_gpu"],
    )

    placement = cast(
        dict[str, object],
        result["placement"],
    )

    decision = cast(
        dict[str, object],
        result["decision"],
    )

    risks = cast(
        dict[str, str],
        decision["risks"],
    )

    return DecisionOutput(
        workload_id=workload.workload_id,
        workload_name=workload.name,
        selected_gpu_id=selected_gpu.gpu_id,
        operating_mode=str(result["mode"]),
        ecoscore=int(decision["ecoscore"]),
        rating=str(decision["rating"]),
        recommended_action=str(decision["action"]),
        explanation=str(decision["explanation"]),
        deadline_risk=risks["deadline_risk"],
        thermal_risk=risks["thermal_risk"],
        workload_risk=risks["workload_risk"],
        energy_waste_risk=risks["energy_waste_risk"],
        overall_risk=risks["overall_risk"],
        placement_safe=bool(
            placement["placement_safe"]
        ),
        optimization_allowed=bool(
            decision["optimization_allowed"]
        ),
        assignment_applied=assignment_applied,
        post_temperature=selected_gpu.temperature,
        post_utilization=selected_gpu.utilization,
        post_power_usage=selected_gpu.power_usage,
    )


def process_and_structure_workload(
    gpus: list[GPUTelemetry],
    workload: Workload,
    mode: OperatingMode,
    log_result: bool = True,
) -> DecisionOutput:
    """
    Process one workload and return dashboard-ready output.
    """

    result = process_workload(
        gpus,
        workload,
        mode,
    )

    selected_gpu = cast(
        GPUTelemetry,
        result["selected_gpu"],
    )

    decision = cast(
        dict[str, object],
        result["decision"],
    )

    assignment_applied = (
        decision["action"] == "Run now"
    )

    if assignment_applied:
        apply_workload_assignment(
            selected_gpu,
            workload,
        )

    output = build_decision_output(
        result,
        assignment_applied,
    )
    if log_result:
        log_decision(output)

    return output


def run_decision_pipeline(
    mode: OperatingMode = OperatingMode.BALANCED,
    log_result: bool = True,
) -> DecisionOutput:
    """
    Process the first workload in the queue.
    """

    gpus = create_sample_gpus()
    workload_queue = create_sample_workload_queue()

    return process_and_structure_workload(
        gpus,
        workload_queue[0],
        mode,
        log_result,
    )


def run_queue_pipeline(
    mode: OperatingMode = OperatingMode.BALANCED,
    log_results: bool = True,
) -> list[DecisionOutput]:
    """
    Process every queued workload and return structured outputs.
    """

    gpus = create_sample_gpus()
    workload_queue = create_sample_workload_queue()

    outputs = []

    for workload in workload_queue:
        output = process_and_structure_workload(
        gpus,
        workload,
        mode,
        log_results,
        )

        outputs.append(output)

    return outputs


if __name__ == "__main__":
    pipeline_outputs = run_queue_pipeline(
        OperatingMode.BALANCED,
    )

    print("==============================================")
    print("     EcoTensor AI Structured Decisions")
    print("==============================================")

    for output_number, output in enumerate(
        pipeline_outputs,
        start=1,
    ):
        print(f"\nDecision {output_number}")
        print("----------------------------------------------")
        print(f"Workload ID: {output.workload_id}")
        print(f"Workload: {output.workload_name}")
        print(f"Selected GPU: {output.selected_gpu_id}")
        print(f"Mode: {output.operating_mode}")
        print(f"EcoScore: {output.ecoscore}/100")
        print(f"Overall risk: {output.overall_risk}")
        print(f"Action: {output.recommended_action}")
        print(
            f"Assignment applied: "
            f"{output.assignment_applied}"
        )
        print(
            f"Post-assignment state: "
            f"{output.post_utilization}% utilization, "
            f"{output.post_temperature}°C, "
            f"{output.post_power_usage}W"
        )
        print(f"Explanation: {output.explanation}")

    print("\n==============================================")
    print(
        f"Total structured outputs: "
        f"{len(pipeline_outputs)}"
    )