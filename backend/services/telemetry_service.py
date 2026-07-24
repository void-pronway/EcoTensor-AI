from dataclasses import asdict

from backend.models.gpu_telemetry import GPUTelemetry
from backend.simulator.simulator import (
    create_sample_gpus,
    update_gpu_telemetry,
)


def get_dashboard_telemetry(
    update_cycles: int = 1,
    current_telemetry: list[dict[str, object]] | None = None,
) -> list[dict[str, object]]:
    """
    Return GPU telemetry in a dashboard-friendly format.

    When current_telemetry is provided, continue updating that
    existing snapshot instead of recreating the sample cluster.

    update_cycles controls how many simulated telemetry updates
    are applied before returning the snapshot.
    """

    if update_cycles < 0:
        raise ValueError(
            "update_cycles cannot be negative."
        )

    if current_telemetry is None:
        gpus = create_sample_gpus()
    else:
        gpus = [
            GPUTelemetry(**gpu_data)
            for gpu_data in current_telemetry
        ]

    for _ in range(update_cycles):
        for gpu in gpus:
            update_gpu_telemetry(gpu)

    return [
        asdict(gpu)
        for gpu in gpus
    ]


def get_cluster_summary(
    telemetry: list[dict[str, object]],
) -> dict[str, object]:
    """
    Calculate summary values for the complete GPU cluster.
    """

    if not telemetry:
        return {
            "total_gpus": 0,
            "active_gpus": 0,
            "idle_gpus": 0,
            "average_temperature": 0,
            "average_utilization": 0,
            "total_power_usage": 0,
        }

    total_gpus = len(telemetry)

    active_gpus = sum(
        1
        for gpu in telemetry
        if gpu["workload"] is not None
    )

    idle_gpus = total_gpus - active_gpus

    average_temperature = round(
        sum(
            float(gpu["temperature"])
            for gpu in telemetry
        )
        / total_gpus,
        2,
    )

    average_utilization = round(
        sum(
            float(gpu["utilization"])
            for gpu in telemetry
        )
        / total_gpus,
        2,
    )

    total_power_usage = sum(
        float(gpu["power_usage"])
        for gpu in telemetry
    )

    return {
        "total_gpus": total_gpus,
        "active_gpus": active_gpus,
        "idle_gpus": idle_gpus,
        "average_temperature": average_temperature,
        "average_utilization": average_utilization,
        "total_power_usage": total_power_usage,
    }


if __name__ == "__main__":
    gpu_telemetry = get_dashboard_telemetry()
    cluster_summary = get_cluster_summary(
        gpu_telemetry
    )

    print("==============================================")
    print("      EcoTensor AI Telemetry Service")
    print("==============================================")

    for gpu in gpu_telemetry:
        print(
            f"{gpu['gpu_id']} | "
            f"Temperature: {gpu['temperature']}°C | "
            f"Utilization: {gpu['utilization']}% | "
            f"Power: {gpu['power_usage']}W | "
            f"Workload: {gpu['workload']}"
        )

    print("----------------------------------------------")
    print(f"Total GPUs: {cluster_summary['total_gpus']}")
    print(f"Active GPUs: {cluster_summary['active_gpus']}")
    print(f"Idle GPUs: {cluster_summary['idle_gpus']}")
    print(
        f"Average temperature: "
        f"{cluster_summary['average_temperature']}°C"
    )
    print(
        f"Average utilization: "
        f"{cluster_summary['average_utilization']}%"
    )
    print(
        f"Total power usage: "
        f"{cluster_summary['total_power_usage']}W"
    )