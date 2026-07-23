from dataclasses import dataclass
from enum import Enum


class OperatingMode(str, Enum):
    """
    Available EcoTensor AI operating modes.
    """

    PERFORMANCE = "Performance"
    BALANCED = "Balanced"
    ECO = "Eco"


@dataclass(frozen=True)
class OperatingModeConfig:
    """
    Stores the decision priorities for one operating mode.
    """

    mode: OperatingMode
    performance_weight: float
    efficiency_weight: float
    thermal_weight: float
    allow_delay: bool
    description: str


MODE_CONFIGS = {
    OperatingMode.PERFORMANCE: OperatingModeConfig(
        mode=OperatingMode.PERFORMANCE,
        performance_weight=0.60,
        efficiency_weight=0.20,
        thermal_weight=0.20,
        allow_delay=False,
        description=(
            "Prioritizes urgent execution and workload performance "
            "while still respecting safety boundaries."
        ),
    ),
    OperatingMode.BALANCED: OperatingModeConfig(
        mode=OperatingMode.BALANCED,
        performance_weight=0.40,
        efficiency_weight=0.35,
        thermal_weight=0.25,
        allow_delay=True,
        description=(
            "Balances workload performance, energy efficiency, "
            "and thermal safety."
        ),
    ),
    OperatingMode.ECO: OperatingModeConfig(
        mode=OperatingMode.ECO,
        performance_weight=0.20,
        efficiency_weight=0.55,
        thermal_weight=0.25,
        allow_delay=True,
        description=(
            "Prioritizes energy-efficient operation for safe, "
            "delay-tolerant workloads."
        ),
    ),
}


def get_mode_config(
    mode: OperatingMode,
) -> OperatingModeConfig:
    """
    Return the configuration of the selected operating mode.
    """

    return MODE_CONFIGS[mode]


if __name__ == "__main__":
    print("==============================================")
    print("       EcoTensor AI Operating Modes")
    print("==============================================")

    for mode in OperatingMode:
        config = get_mode_config(mode)

        print(f"\nMode: {config.mode.value}")
        print(
            f"Performance weight: "
            f"{config.performance_weight}"
        )
        print(
            f"Efficiency weight: "
            f"{config.efficiency_weight}"
        )
        print(
            f"Thermal weight: "
            f"{config.thermal_weight}"
        )
        print(f"Delay allowed: {config.allow_delay}")
        print(f"Description: {config.description}")