# this will be the Basic Telemetry Simulator
import random
import time

from backend.models.gpu_telemetry import GPUTelemetry

def create_sample_gpus() -> list[GPUTelemetry]:
    """
    Create a fresh list of simulated GPUs.
    """

    return [
        GPUTelemetry(
            gpu_id="GPU-1",
            temperature=72,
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
            temperature=39,
            utilization=0,
            power_usage=40,
            idle_time=20,
            workload=None,
        ),
        GPUTelemetry(
            gpu_id="GPU-4",
            temperature=65,
            utilization=70,
            power_usage=190,
            idle_time=1,
            workload="Model Training",
        ),
    ]

def update_gpu_telemetry(gpu: GPUTelemetry) -> None:
    """
    Update one GPU's telemetry with realistic simulated changes.
    """

    if gpu.workload is None:
        gpu.utilization = 0
        gpu.power_usage = 40
        gpu.idle_time += 1

        gpu.temperature -= random.randint(1, 2)
        gpu.temperature = max(30, gpu.temperature)

        return

    utilization_change = random.randint(-10, 10)
    gpu.utilization += utilization_change

    gpu.utilization = max(1, min(gpu.utilization, 100))

    gpu.power_usage = 40 + int(gpu.utilization * 2.2)
    gpu.power_usage = min(gpu.power_usage, 260)

    target_temperature = 35 + int(gpu.utilization * 0.5)

    if gpu.temperature < target_temperature:
        gpu.temperature += random.randint(1, 3)

    elif gpu.temperature > target_temperature:
        gpu.temperature -= random.randint(1, 3)

    gpu.temperature = max(30, min(gpu.temperature, 88))

    if gpu.utilization <= 5:
        gpu.idle_time += 1
    else:
        gpu.idle_time = 0


def display_gpu_telemetry(
    gpu_data: list[GPUTelemetry],
) -> None:
    """
    Update and display the current condition of every simulated GPU.
    """
    print("\033[2J\033[H", end="")
    print("==============================================")
    print("       EcoTensor AI GPU Telemetry")
    print("==============================================")

    for gpu in gpu_data:
        update_gpu_telemetry(gpu)

        print(
           f"{gpu.gpu_id} | "
           f"Temp: {gpu.temperature}°C | "
           f"Utilization: {gpu.utilization}% | "
           f"Power: {gpu.power_usage}W | "
           f"Idle: {gpu.idle_time} min | "
           f"Workload: {gpu.workload}"
        )

def run_simulator() -> None:
    """
    Continuously update and display simulated GPU telemetry.
    """

    gpu_data = create_sample_gpus()

    try:
        while True:
            display_gpu_telemetry(gpu_data)
            time.sleep(2)

    except KeyboardInterrupt:
        print("\nEcoTensor AI simulator stopped.")


if __name__ == "__main__":
    run_simulator()