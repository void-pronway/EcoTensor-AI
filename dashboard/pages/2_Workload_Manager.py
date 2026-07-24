from dataclasses import asdict

import streamlit as st

from backend.core.deadline_risk import calculate_deadline_risk
from backend.models.workload import Workload
from backend.services.workload_service import (
    get_dashboard_workloads,
    get_workload_summary,
)


st.set_page_config(
    page_title="Workload Manager",
    page_icon="📋",
    layout="wide",
)

st.title("Workload Manager")

st.write(
    "Inspect queued AI workloads, priorities, deadlines, "
    "delay flexibility, assignments, and deadline risks."
)

# ---------------------------------------------------------
# Official backend workload service
# ---------------------------------------------------------

workload_data = get_dashboard_workloads()

# Reconstruct Workload objects so the shared deadline-risk
# function can continue using the official backend model.
workloads = [
    Workload(**workload)
    for workload in workload_data
]

# Preserve assignments made through the Decision Center
# during the current Streamlit session.
if "operator_action_workloads" in st.session_state:
    operator_workloads = st.session_state[
        "operator_action_workloads"
    ]

    assignment_lookup = {
        workload.workload_id: workload.assigned_gpu_id
        for workload in operator_workloads
    }

    for workload in workloads:
        if workload.workload_id in assignment_lookup:
            workload.assigned_gpu_id = assignment_lookup[
                workload.workload_id
            ]

# Rebuild dashboard-ready dictionaries after applying
# current session assignments.
current_workload_data = [
    asdict(workload)
    for workload in workloads
]

workload_summary = get_workload_summary(
    current_workload_data
)

# ---------------------------------------------------------
# Workload summary
# ---------------------------------------------------------

high_risk_count = sum(
    calculate_deadline_risk(workload) in [
        "High",
        "Critical",
    ]
    for workload in workloads
)

queued_count = (
    int(workload_summary["total_workloads"])
    - int(workload_summary["assigned_workloads"])
)

summary_column_1, summary_column_2, summary_column_3, summary_column_4 = (
    st.columns(4)
)

summary_column_1.metric(
    "Total Workloads",
    int(workload_summary["total_workloads"]),
)

summary_column_2.metric(
    "Queued Workloads",
    queued_count,
)

summary_column_3.metric(
    "High-Risk Workloads",
    high_risk_count,
)

summary_column_4.metric(
    "Delay-Tolerant",
    int(workload_summary["delay_tolerant_workloads"]),
)

additional_column_1, additional_column_2, additional_column_3, additional_column_4 = (
    st.columns(4)
)

additional_column_1.metric(
    "High Priority",
    int(workload_summary["high_priority_workloads"]),
)

additional_column_2.metric(
    "Urgent Workloads",
    int(workload_summary["urgent_workloads"]),
)

# Leave the third position empty to preserve alignment.

additional_column_4.metric(
    "Assigned Workloads",
    int(workload_summary["assigned_workloads"]),
)

# ---------------------------------------------------------
# Workload inspection
# ---------------------------------------------------------

st.divider()
st.subheader("Inspect Workload")

workload_options = {
    f"{workload.workload_id} — {workload.name}": workload
    for workload in workloads
}

selected_workload_label = st.selectbox(
    "Select a workload",
    options=list(workload_options.keys()),
)

selected_workload = workload_options[
    selected_workload_label
]

selected_risk = calculate_deadline_risk(
    selected_workload
)

if selected_workload.deadline_minutes is None:
    deadline_label = "No deadline"
    slack_label = "Not applicable"
else:
    deadline_label = (
        f"{selected_workload.deadline_minutes} min"
    )

    slack_time = (
        selected_workload.deadline_minutes
        - selected_workload.estimated_duration_minutes
    )

    slack_label = f"{slack_time} min"

detail_column_1, detail_column_2, detail_column_3, detail_column_4 = (
    st.columns(4)
)

detail_column_1.metric(
    "Priority",
    selected_workload.priority,
)

detail_column_2.metric(
    "Deadline",
    deadline_label,
)

detail_column_3.metric(
    "Estimated Duration",
    (
        f"{selected_workload.estimated_duration_minutes} "
        f"min"
    ),
)

detail_column_4.metric(
    "Safety Margin",
    slack_label,
)

st.write(
    f"**Workload Type:** "
    f"{selected_workload.workload_type}"
)

assignment = (
    selected_workload.assigned_gpu_id
    if selected_workload.assigned_gpu_id is not None
    else "Waiting in queue"
)

st.write(
    f"**Current Assignment:** {assignment}"
)

if selected_workload.delay_tolerant:
    st.success(
        "This workload is delay-tolerant and may be considered "
        "for energy-saving actions when safety conditions allow."
    )
else:
    st.warning(
        "This workload is not delay-tolerant and should not receive "
        "an unnecessary energy-saving delay."
    )

if selected_risk == "Critical":
    st.error("Deadline Risk: Critical")
elif selected_risk == "High":
    st.error("Deadline Risk: High")
elif selected_risk == "Medium":
    st.warning("Deadline Risk: Medium")
else:
    st.success("Deadline Risk: Low")

# ---------------------------------------------------------
# Complete workload queue
# ---------------------------------------------------------

st.divider()
st.subheader("Workload Queue")

workload_rows = []

for workload in workloads:
    risk = calculate_deadline_risk(
        workload
    )

    status = (
        f"Assigned to {workload.assigned_gpu_id}"
        if workload.assigned_gpu_id is not None
        else "Queued"
    )

    workload_rows.append(
        {
            "Workload ID": workload.workload_id,
            "Name": workload.name,
            "Type": workload.workload_type,
            "Priority": workload.priority,
            "Deadline (min)": workload.deadline_minutes,
            "Duration (min)": (
                workload.estimated_duration_minutes
            ),
            "Delay Tolerant": workload.delay_tolerant,
            "Status": status,
            "Deadline Risk": risk,
        }
    )

st.dataframe(
    workload_rows,
    width="stretch",
    hide_index=True,
)

st.caption(
    "Workload data and queue summaries are provided through the official "
    "backend workload service. Deadline-risk assessment comes from the "
    "shared EcoTensor AI backend."
)