import streamlit as st

from backend.core.deadline_risk import calculate_deadline_risk
from backend.simulator.workload_queue import create_sample_workload_queue


st.set_page_config(
    page_title="Impact Analysis",
    page_icon="📊",
    layout="wide",
)

st.title("Impact Analysis")

st.write(
    "Analyze workload deadline safety and prepare before-vs-after "
    "impact comparisons for EcoTensor AI."
)

# Load Pronoy's real sample workload data.
workloads = create_sample_workload_queue()

# Prepare workload information for the dashboard table.
workload_rows = []

for workload in workloads:
    risk = calculate_deadline_risk(workload)

    workload_rows.append(
        {
            "Workload ID": workload.workload_id,
            "Name": workload.name,
            "Type": workload.workload_type,
            "Priority": workload.priority,
            "Deadline (min)": workload.deadline_minutes,
            "Duration (min)": workload.estimated_duration_minutes,
            "Delay Tolerant": workload.delay_tolerant,
            "Deadline Risk": risk,
        }
    )

# Count risk levels.
high_risk_count = sum(
    row["Deadline Risk"] in ["High", "Critical"]
    for row in workload_rows
)

delay_tolerant_count = sum(
    row["Delay Tolerant"]
    for row in workload_rows
)

# Summary metrics.
column_1, column_2, column_3 = st.columns(3)

column_1.metric(
    "Total Workloads",
    len(workload_rows),
)

column_2.metric(
    "High-Risk Workloads",
    high_risk_count,
)

column_3.metric(
    "Delay-Tolerant Workloads",
    delay_tolerant_count,
)

st.subheader("Workload Risk Analysis")

st.dataframe(
    workload_rows,
    use_container_width=True,
    hide_index=True,
)

st.info(
    "Energy savings, electricity-cost reduction, carbon reduction, "
    "and thermal improvement will be added after the backend exposes "
    "safe impact-calculation and telemetry functions."
)