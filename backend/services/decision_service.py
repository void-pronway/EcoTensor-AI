from backend.core.decision_pipeline import run_queue_pipeline
from backend.core.operating_modes import OperatingMode


def parse_operating_mode(
    mode_name: str,
) -> OperatingMode:
    """
    Convert a dashboard mode name into an OperatingMode value.
    """

    normalized_name = mode_name.strip().lower()

    available_modes = {
        mode.value.lower(): mode
        for mode in OperatingMode
    }

    if normalized_name not in available_modes:
        valid_names = ", ".join(
            mode.value
            for mode in OperatingMode
        )

        raise ValueError(
            f"Invalid operating mode: {mode_name}. "
            f"Choose one of: {valid_names}."
        )

    return available_modes[normalized_name]


def get_dashboard_decisions(
    mode_name: str = "Balanced",
    log_results: bool = False,
) -> list[dict[str, object]]:
    """
    Return dashboard-ready decisions for every queued workload.

    Logging is disabled by default so dashboard refreshes do not
    create duplicate decision-log records.
    """

    mode = parse_operating_mode(mode_name)

    decision_outputs = run_queue_pipeline(
        mode=mode,
        log_results=log_results,
    )

    return [
        output.to_dict()
        for output in decision_outputs
    ]


if __name__ == "__main__":
    decisions = get_dashboard_decisions(
        mode_name="Balanced",
    )

    print("==============================================")
    print("      EcoTensor AI Decision Service")
    print("==============================================")
    print(f"Total decisions: {len(decisions)}")

    for decision in decisions:
        print("----------------------------------------------")
        print(f"Workload: {decision['workload_name']}")
        print(f"Selected GPU: {decision['selected_gpu_id']}")
        print(f"EcoScore: {decision['ecoscore']}/100")
        print(f"Action: {decision['recommended_action']}")