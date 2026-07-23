from typing import cast

from backend.core.decision_engine import make_decision
from backend.core.gpu_placement import select_best_gpu
from backend.core.operating_modes import OperatingMode
from backend.models.gpu_telemetry import GPUTelemetry
from backend.simulator.simulator import create_sample_gpus
from backend.simulator.workload_queue import (
    create_sample_workload_queue,
)


def run_decision_pipeline(
    mode: OperatingMode = OperatingMode.BALANCED,
) -> dict[str, object]:
    """
    Run the complete EcoTensor AI decision flow for the first
    workload waiting in the queue.
    """

    gpus = create_sample_gpus()
    workload_queue = create_sample_workload_queue()

    workload = workload_queue[0]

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


if __name__ == "__main__":
    result = run_decision_pipeline(
        OperatingMode.BALANCED,
    )

    workload = result["workload"]
    selected_gpu = result["selected_gpu"]
    decision = result["decision"]

    print("==============================================")
    print("      EcoTensor AI Decision Pipeline")
    print("==============================================")
    print(f"Mode: {result['mode']}")
    print(f"Workload: {workload.name}")
    print(f"Selected GPU: {selected_gpu.gpu_id}")
    print(f"GPU temperature: {selected_gpu.temperature}°C")
    print(f"GPU utilization: {selected_gpu.utilization}%")
    print(f"EcoScore: {decision['ecoscore']}/100")
    print(f"Placement safe: {result['placement']['placement_safe']}")
    print(f"Recommended action: {decision['action']}")
    print(f"Explanation: {decision['explanation']}")