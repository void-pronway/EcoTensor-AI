from dataclasses import asdict, dataclass


@dataclass
class DecisionOutput:
    """
    Represents one complete EcoTensor AI decision result.

    This structure can later be sent directly to the dashboard.
    """

    workload_id: str
    workload_name: str
    selected_gpu_id: str
    operating_mode: str

    ecoscore: int
    rating: str
    recommended_action: str
    explanation: str

    deadline_risk: str
    thermal_risk: str
    workload_risk: str
    energy_waste_risk: str
    overall_risk: str

    placement_safe: bool
    optimization_allowed: bool
    assignment_applied: bool

    post_temperature: float
    post_utilization: float
    post_power_usage: float

    def to_dict(self) -> dict[str, object]:
        """
        Convert the decision output into a dictionary.
        """

        return asdict(self)




if __name__ == "__main__":
    sample_output = DecisionOutput(
        workload_id="JOB-002",
        workload_name="Nightly Data Processing",
        selected_gpu_id="GPU-3",
        operating_mode="Balanced",
        ecoscore=100,
        rating="Excellent",
        recommended_action="Run now",
        explanation=(
            "The workload can safely run on the selected GPU."
        ),
        deadline_risk="Low",
        thermal_risk="Low",
        workload_risk="Low",
        energy_waste_risk="High",
        overall_risk="High",
        placement_safe=True,
        optimization_allowed=True,
        assignment_applied=True,
        post_temperature=50,
        post_utilization=35,
        post_power_usage=117,
    )

    print("==============================================")
    print("      EcoTensor AI Decision Output")
    print("==============================================")
    print(sample_output)
    print()
    print(sample_output.to_dict())