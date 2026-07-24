from backend.core.decision_log import read_decision_log


def get_dashboard_decision_history(
    limit: int | None = None,
    newest_first: bool = True,
) -> list[dict[str, object]]:
    """
    Return decision-log records in a dashboard-friendly format.
    """

    if limit is not None and limit < 0:
        raise ValueError("limit cannot be negative.")

    records = read_decision_log()

    if newest_first:
        records.reverse()

    if limit is not None:
        records = records[:limit]

    return records


def get_decision_history_summary(
    records: list[dict[str, object]],
) -> dict[str, object]:
    """
    Calculate summary information from decision history.
    """

    total_decisions = len(records)

    approved_assignments = sum(
        1
        for record in records
        if bool(record.get("assignment_applied"))
    )

    safe_placements = sum(
        1
        for record in records
        if bool(record.get("placement_safe"))
    )

    average_ecoscore = 0.0

    if total_decisions > 0:
        average_ecoscore = round(
            sum(
                float(record.get("ecoscore", 0))
                for record in records
            )
            / total_decisions,
            2,
        )

    action_counts: dict[str, int] = {}

    for record in records:
        action = str(
            record.get("recommended_action", "Unknown")
        )

        action_counts[action] = (
            action_counts.get(action, 0) + 1
        )

    return {
        "total_decisions": total_decisions,
        "approved_assignments": approved_assignments,
        "safe_placements": safe_placements,
        "average_ecoscore": average_ecoscore,
        "action_counts": action_counts,
    }


if __name__ == "__main__":
    decision_history = get_dashboard_decision_history(
        limit=10,
    )

    history_summary = get_decision_history_summary(
        decision_history
    )

    print("==============================================")
    print("    EcoTensor AI Decision History Service")
    print("==============================================")

    if not decision_history:
        print("No decision records are available.")

    for record in decision_history:
        print("----------------------------------------------")
        print(f"Timestamp: {record['timestamp']}")
        print(f"Workload: {record['workload_name']}")
        print(f"Selected GPU: {record['selected_gpu_id']}")
        print(f"EcoScore: {record['ecoscore']}/100")
        print(f"Action: {record['recommended_action']}")

    print("----------------------------------------------")
    print(
        f"Total decisions shown: "
        f"{history_summary['total_decisions']}"
    )
    print(
        f"Approved assignments: "
        f"{history_summary['approved_assignments']}"
    )
    print(
        f"Safe placements: "
        f"{history_summary['safe_placements']}"
    )
    print(
        f"Average EcoScore: "
        f"{history_summary['average_ecoscore']}"
    )
    print(
        f"Action counts: "
        f"{history_summary['action_counts']}"
    )