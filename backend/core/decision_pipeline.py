from typing import cast

from backend.core.decision_engine import make_decision
from backend.core.gpu_placement import select_best_gpu
from backend.core.operating_modes import OperatingMode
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
    Select a GPU and generate a decision for one workload.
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


def run_decision_pipeline(
    mode: OperatingMode = OperatingMode.BALANCED,
) -> dict[str, object]:
    """
    Run the decision pipeline for the first queued workload.
    """

    gpus = create_sample_gpus()
    workload_queue = create_sample_workload_queue()

    return process_workload(
        gpus,
        workload_queue[0],
        mode,
    )


def run_queue_pipeline(
    mode: OperatingMode = OperatingMode.BALANCED,
) -> list[dict[str, object]]:
    """
    Process every workload currently waiting in the queue.
    """

    gpus = create_sample_gpus()
    workload_queue = create_sample_workload_queue()

    results = []

    for workload in workload_queue:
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

        assignment_applied = decision["action"] == "Run now"

        if assignment_applied:
            apply_workload_assignment(
                selected_gpu,
                workload,
            )

        result["assignment_applied"] = assignment_applied

        result["post_assignment_state"] = {
            "gpu_id": selected_gpu.gpu_id,
            "temperature": selected_gpu.temperature,
            "utilization": selected_gpu.utilization,
            "power_usage": selected_gpu.power_usage,
            "workload": selected_gpu.workload,
        }

        results.append(result)

    return results


if __name__ == "__main__":
    pipeline_results = run_queue_pipeline(
        OperatingMode.BALANCED,
    )

    print("==============================================")
    print("     EcoTensor AI Queue Decision Pipeline")
    print("==============================================")

    for result_number, result in enumerate(
        pipeline_results,
        start=1,
    ):
        workload = cast(
            Workload,
            result["workload"],
        )

        selected_gpu = cast(
            GPUTelemetry,
            result["selected_gpu"],
        )

        decision = cast(
            dict[str, object],
            result["decision"],
        )

        placement = cast(
            dict[str, object],
            result["placement"],
        )

        print(f"\nDecision {result_number}")
        print("----------------------------------------------")
        print(f"Workload ID: {workload.workload_id}")
        print(f"Workload: {workload.name}")
        print(f"Priority: {workload.priority}")
        print(f"Selected GPU: {selected_gpu.gpu_id}")
        print(f"EcoScore: {decision['ecoscore']}/100")
        print(f"Placement safe: {placement['placement_safe']}")
        print(f"Action: {decision['action']}")
        post_state = cast(
            dict[str, object],
            result["post_assignment_state"],
        )
        print(
            f"Assignment applied: "
            f"{result['assignment_applied']}"
        )
        print(
            f"GPU state after decision: "
            f"{post_state['utilization']}% utilization, "
            f"{post_state['temperature']}°C, "
            f"{post_state['power_usage']}W, "
        )
        print(f"Explanation: {decision['explanation']}")

    print("\n==============================================")
    print(
        f"Total workloads processed: "
        f"{len(pipeline_results)}"
    )