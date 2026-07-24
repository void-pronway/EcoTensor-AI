from datetime import datetime, timezone
from typing import cast
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st

from backend.services.decision_history_service import (
    get_dashboard_decision_history,
    get_decision_history_summary,
)


st.set_page_config(
    page_title="Decision Log",
    page_icon="📝",
    layout="wide",
)

st.title("Decision Log")

st.write(
    "Review persistent EcoTensor AI recommendation history, "
    "EcoScore results, safety outcomes, risks, and assignment status."
)


def format_dhaka_timestamp(
    timestamp_value: object,
) -> str:
    """
    Convert a stored UTC timestamp into Bangladesh local time.
    """

    if not timestamp_value:
        return "Unknown"

    try:
        timestamp = datetime.fromisoformat(
            str(timestamp_value).replace(
                "Z",
                "+00:00",
            )
        )

        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(
                tzinfo=timezone.utc
            )

        dhaka_time = timestamp.astimezone(
            ZoneInfo("Asia/Dhaka")
        )

        return dhaka_time.strftime(
            "%Y-%m-%d %I:%M:%S %p"
        )

    except (TypeError, ValueError):
        return str(timestamp_value)


# ---------------------------------------------------------
# Persistent backend decision history
# ---------------------------------------------------------

all_records = get_dashboard_decision_history(
    newest_first=True,
)

history_summary = get_decision_history_summary(
    all_records
)

limit_options = {
    "10 most recent": 10,
    "25 most recent": 25,
    "50 most recent": 50,
    "All decisions": None,
}

selected_limit_label = st.selectbox(
    "History range",
    options=list(limit_options.keys()),
)

selected_limit = limit_options[
    selected_limit_label
]

display_records = (
    all_records
    if selected_limit is None
    else all_records[:selected_limit]
)

# ---------------------------------------------------------
# Decision-history summary
# ---------------------------------------------------------

summary_column_1, summary_column_2, summary_column_3, summary_column_4 = (
    st.columns(4)
)

summary_column_1.metric(
    "Total Decisions",
    int(history_summary["total_decisions"]),
)

summary_column_2.metric(
    "Applied Assignments",
    int(history_summary["approved_assignments"]),
)

summary_column_3.metric(
    "Safe Placements",
    int(history_summary["safe_placements"]),
)

summary_column_4.metric(
    "Average EcoScore",
    f"{float(history_summary['average_ecoscore']):.2f}",
)

# ---------------------------------------------------------
# Empty-history state
# ---------------------------------------------------------

if not display_records:
    st.info(
        "No persistent decision records are available yet. "
        "A record will appear after an operator takes an action "
        "in the Decision Center."
    )

    st.stop()

# ---------------------------------------------------------
# Recommendation-action summary
# ---------------------------------------------------------

st.divider()
st.subheader("Recommendation Action Summary")

action_counts = cast(
    dict[str, int],
    history_summary["action_counts"],
)

action_rows = [
    {
        "Recommended Action": action,
        "Decision Count": count,
    }
    for action, count in action_counts.items()
]

action_table = pd.DataFrame(
    action_rows
)

if not action_table.empty:
    chart_column, table_column = st.columns(2)

    with chart_column:
        st.bar_chart(
            action_table,
            x="Recommended Action",
            y="Decision Count",
        )

    with table_column:
        st.dataframe(
            action_table,
            width="stretch",
            hide_index=True,
        )

# ---------------------------------------------------------
# Persistent decision-history table
# ---------------------------------------------------------

st.divider()
st.subheader("Persistent Decision History")

history_rows = []

for record in display_records:
    history_rows.append(
        {
            "Timestamp (Asia/Dhaka)": format_dhaka_timestamp(
                record.get("timestamp")
            ),
            "Workload ID": record.get(
                "workload_id",
                "Unknown",
            ),
            "Workload": record.get(
                "workload_name",
                "Unknown",
            ),
            "Operating Mode": record.get(
                "operating_mode",
                "Unknown",
            ),
            "Selected GPU": record.get(
                "selected_gpu_id",
                "Unknown",
            ),
            "EcoScore": record.get(
                "ecoscore",
                0,
            ),
            "Rating": record.get(
                "rating",
                "Unknown",
            ),
            "Recommended Action": record.get(
                "recommended_action",
                "Unknown",
            ),
            "Overall Risk": record.get(
                "overall_risk",
                "Unknown",
            ),
            "Placement Safe": record.get(
                "placement_safe",
                False,
            ),
            "Assignment Applied": record.get(
                "assignment_applied",
                False,
            ),
        }
    )

history_table = pd.DataFrame(
    history_rows
)

st.dataframe(
    history_table,
    width="stretch",
    hide_index=True,
)

# ---------------------------------------------------------
# Inspect one decision
# ---------------------------------------------------------

st.divider()
st.subheader("Inspect Decision")

decision_options = {
    (
        f"{format_dhaka_timestamp(record.get('timestamp'))} — "
        f"{record.get('workload_name', 'Unknown')} — "
        f"{record.get('selected_gpu_id', 'Unknown')}"
    ): record
    for record in display_records
}

selected_decision_label = st.selectbox(
    "Select a decision",
    options=list(decision_options.keys()),
)

selected_record = decision_options[
    selected_decision_label
]

detail_column_1, detail_column_2, detail_column_3, detail_column_4 = (
    st.columns(4)
)

detail_column_1.metric(
    "EcoScore",
    f"{selected_record.get('ecoscore', 0)}/100",
)

detail_column_2.metric(
    "Selected GPU",
    str(
        selected_record.get(
            "selected_gpu_id",
            "Unknown",
        )
    ),
)

detail_column_3.metric(
    "Recommended Action",
    str(
        selected_record.get(
            "recommended_action",
            "Unknown",
        )
    ),
)

detail_column_4.metric(
    "Assignment Applied",
    (
        "Yes"
        if bool(
            selected_record.get(
                "assignment_applied"
            )
        )
        else "No"
    ),
)

if bool(
    selected_record.get(
        "placement_safe"
    )
):
    st.success(
        "The recorded GPU placement was inside the safety boundary."
    )
else:
    st.warning(
        "The recorded GPU placement was outside the full safety boundary."
    )

st.info(
    str(
        selected_record.get(
            "explanation",
            "No explanation is available.",
        )
    )
)

risk_rows = [
    {
        "Risk Type": "Deadline Risk",
        "Level": selected_record.get(
            "deadline_risk",
            "Unknown",
        ),
    },
    {
        "Risk Type": "Thermal Risk",
        "Level": selected_record.get(
            "thermal_risk",
            "Unknown",
        ),
    },
    {
        "Risk Type": "Workload Risk",
        "Level": selected_record.get(
            "workload_risk",
            "Unknown",
        ),
    },
    {
        "Risk Type": "Energy-Waste Risk",
        "Level": selected_record.get(
            "energy_waste_risk",
            "Unknown",
        ),
    },
    {
        "Risk Type": "Overall Risk",
        "Level": selected_record.get(
            "overall_risk",
            "Unknown",
        ),
    },
]

st.dataframe(
    risk_rows,
    width="stretch",
    hide_index=True,
)

post_column_1, post_column_2, post_column_3 = (
    st.columns(3)
)

post_column_1.metric(
    "Recorded Temperature",
    (
        f"{float(selected_record.get('post_temperature', 0)):.1f} °C"
    ),
)

post_column_2.metric(
    "Recorded Utilization",
    (
        f"{float(selected_record.get('post_utilization', 0)):.1f}%"
    ),
)

post_column_3.metric(
    "Recorded Power Usage",
    (
        f"{float(selected_record.get('post_power_usage', 0)):.1f} W"
    ),
)

# ---------------------------------------------------------
# CSV export
# ---------------------------------------------------------

st.divider()
st.subheader("Export Decision History")

history_csv = history_table.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Decision History as CSV",
    data=history_csv,
    file_name="ecotensor_decision_history.csv",
    mime="text/csv",
)

st.caption(
    "This page reads persistent recommendation history through the "
    "official backend decision-history service. Operator notes and "
    "operator-specific action details remain available in the current "
    "Decision Center session log."
)