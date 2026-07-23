import streamlit as st

from backend.core.decision_engine import make_decision
from backend.core.gpu_placement import select_best_gpu
from backend.simulator.workload_queue import create_sample_workload_queue
from dashboard.components.demo_data import create_gpu_snapshot


st.set_page_config(
    page_title="Decision Center",
    page_icon="🧠",
    layout="wide",
)

st.title("Decision Center")

st.write(
    "Review EcoTensor AI GPU placement recommendations, "
    "EcoScore results, safety checks, risks, and explanations."
)

# Load dashboard-safe GPU data and backend workload data.
gpus = create_gpu_snapshot()
workloads = create_sample_workload_queue()

# ---------------------------------------------------------
# Workload selection
# ---------------------------------------------------------

workload_options = {
    f"{workload.workload_id} — {workload.name}": workload
    for workload in workloads
}

selected_workload_label = st.selectbox(
    "Select a workload",
    list(workload_options.keys()),
)

selected_workload = workload_options[selected_workload_label]

# ---------------------------------------------------------
# Backend placement and decision results
# ---------------------------------------------------------

placement = select_best_gpu(
    gpus,
    selected_workload,
)

selected_gpu = placement["selected_gpu"]

decision = make_decision(
    selected_gpu,
    selected_workload,
)

# ---------------------------------------------------------
# Selected workload information
# ---------------------------------------------------------

st.subheader("Selected Workload")

workload_column_1, workload_column_2, workload_column_3 = st.columns(3)

workload_column_1.metric(
    "Workload",
    selected_workload.name,
)

workload_column_2.metric(
    "Priority",
    selected_workload.priority,
)

workload_column_3.metric(
    "Deadline",
    f"{selected_workload.deadline_minutes} min",
)

# ---------------------------------------------------------
# Main recommendation
# ---------------------------------------------------------

st.divider()
st.subheader("EcoTensor AI Recommendation")

result_column_1, result_column_2, result_column_3 = st.columns(3)

result_column_1.metric(
    "Recommended GPU",
    selected_gpu.gpu_id,
)

result_column_2.metric(
    "EcoScore",
    f"{decision['ecoscore']}/100",
)

result_column_3.metric(
    "Recommended Action",
    decision["action"],
)

if placement["placement_safe"]:
    st.success("The recommended GPU placement is within the safety boundary.")
else:
    st.warning(
        "No fully safe GPU placement is available. "
        "Operator review is required."
    )

st.info(decision["explanation"])

# ---------------------------------------------------------
# Selected GPU telemetry
# ---------------------------------------------------------

st.subheader("Selected GPU Telemetry")

gpu_column_1, gpu_column_2, gpu_column_3, gpu_column_4 = st.columns(4)

gpu_column_1.metric(
    "Temperature",
    f"{selected_gpu.temperature} °C",
)

gpu_column_2.metric(
    "Utilization",
    f"{selected_gpu.utilization}%",
)

gpu_column_3.metric(
    "Power Usage",
    f"{selected_gpu.power_usage} W",
)

gpu_column_4.metric(
    "Idle Time",
    selected_gpu.idle_time,
)

# ---------------------------------------------------------
# Risk assessment
# ---------------------------------------------------------

st.subheader("Risk Assessment")

risks = decision["risks"]

risk_rows = [
    {
        "Risk Type": "Deadline Risk",
        "Level": risks["deadline_risk"],
    },
    {
        "Risk Type": "Thermal Risk",
        "Level": risks["thermal_risk"],
    },
    {
        "Risk Type": "Workload Risk",
        "Level": risks["workload_risk"],
    },
    {
        "Risk Type": "Energy-Waste Risk",
        "Level": risks["energy_waste_risk"],
    },
]

st.dataframe(
    risk_rows,
    use_container_width=True,
    hide_index=True,
)

# ---------------------------------------------------------
# All GPU evaluations
# ---------------------------------------------------------

st.subheader("GPU Comparison")

evaluation_rows = []

for evaluation in placement["evaluations"]:
    gpu = evaluation["gpu"]

    evaluation_rows.append(
        {
            "GPU": gpu.gpu_id,
            "Temperature (°C)": gpu.temperature,
            "Utilization (%)": gpu.utilization,
            "Power (W)": gpu.power_usage,
            "EcoScore": evaluation["ecoscore"],
            "Rating": evaluation["rating"],
            "Thermal Risk": evaluation["thermal_risk"],
            "Deadline Risk": evaluation["deadline_risk"],
            "Workload Risk": evaluation["workload_risk"],
            "Energy-Waste Risk": evaluation["energy_waste_risk"],
            "Thermally Safe": evaluation["thermal_safe"],
        }
    )

st.dataframe(
    evaluation_rows,
    use_container_width=True,
    hide_index=True,
)

st.caption(
    "GPU telemetry is currently provided by a dashboard-safe demonstration "
    "snapshot. EcoScore, risk assessment, safety checks, GPU placement, and "
    "recommended actions come from the shared backend."
)