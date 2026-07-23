# this will be the Basic Telemetry Simulator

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


print("==============================================")
print("       EcoTensor AI GPU Telemetry")
print("==============================================")

for gpu in gpu_data:
    print(
        f"{gpu['gpu_id']} | "
        f"Temp: {gpu['temperature']}°C | "
        f"Utilization: {gpu['utilization']}% | "
        f"Power: {gpu['power_usage']}W | "
        f"Idle: {gpu['idle_time']} min | "
        f"Workload: {gpu['workload']}"
    )
