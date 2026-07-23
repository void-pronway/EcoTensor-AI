# this will be the Basic Telemetry Simulator
import random

gpu_data = [
    {
        "gpu_id": "GPU-1",
        "temperature": 72,
        "utilization": 85,
        "power_usage": 230,
        "idle_time": 0,
        "workload": "LLM Interference"
    },

    {
        "gpu_id": "GPU-2",
        "temperature": 48,
        "utilization": 20,
        "power_usage": 95,
        "idle_time": 5,
        "workload": "Batch Processing"
    },

    {
        "gpu_id": "GPU-3",
        "temperature": 39,
        "utilization": 0,
        "power_usage": 45,
        "idle_time": 20,
        "workload": "None"
    },

    {
        "gpu_id": "GPU-4",
        "temperature": 65,
        "utilization": 70,
        "power_usage": 190,
        "idle_time": 1,
        "workload": "Model "
    }, 
]

def update_gpu_telemetry(gpu):
    """
    Update one GPU's telemetry with small simulated changes.
    """

    utilization_change = random.randint(-15, 15)

    gpu["utilization"] += utilization_change

    # Prevent utilization from going below 0% or above 100%.
    gpu["utilization"] = max(0, min(gpu["utilization"], 100))

    # Higher utilization generally produces more heat.
    temperature_change = random.randint(-2, 3)

    if gpu["utilization"] >= 70:
        temperature_change += 2
    elif gpu["utilization"] <= 20:
        temperature_change -= 1

    gpu["temperature"] += temperature_change

    # Keep the simulated temperature within a realistic range.
    gpu["temperature"] = max(30, min(gpu["temperature"], 90))

    # Estimate power usage from GPU utilization.
    gpu["power_usage"] = 40 + int(gpu["utilization"] * 2.2)

    # Keep power usage between 40W and 280W.
    gpu["power_usage"] = max(40, min(gpu["power_usage"], 280))

    # Increase idle time when utilization is very low.
    if gpu["utilization"] <= 5:
        gpu["idle_time"] += 1
    else:
        gpu["idle_time"] = 0


print("==============================================")
print("       EcoTensor AI GPU Telemetry")
print("==============================================")

for gpu in gpu_data:
    update_gpu_telemetry(gpu)
    print(
        f"{gpu['gpu_id']} | "
        f"Temp: {gpu['temperature']}°C | "
        f"Utilization: {gpu['utilization']}% | "
        f"Power: {gpu['power_usage']}W | "
        f"Idle: {gpu['idle_time']} min | "
        f"Workload: {gpu['workload']}"
    )
