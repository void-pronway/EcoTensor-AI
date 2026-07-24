from datetime import datetime
from typing import cast

import streamlit as st

from backend.core.decision_log import log_decision
from backend.core.decision_pipeline import (
    apply_workload_assignment,
    build_decision_output,
    process_workload,
)
from backend.services.decision_service import parse_operating_mode
from backend.models.gpu_telemetry import GPUTelemetry
from backend.models.workload import Workload
from backend.simulator.workload_queue import (
    create_sample_workload_queue,
)
from dashboard.components.demo_data import create_gpu_snapshot


st.set_page_config(
    page_title="Decision Center",
    page_icon="🧠",
    layout="wide",
)

st.title("Decision Center")

st.write(
    "Review EcoTensor AI recommendations, inspect safety and risk results, "
    "and approve, reject, or escalate each decision."
)

# ---------------------------------------------------------
# Persistent demonstration state
# ---------------------------------------------------------

if "operator_action_gpus" not in st.session_state:
    st.session_state.operator_action_gpus = create_gpu_snapshot()

if "operator_action_workloads" not in st.session_state:
    st.session_state.operator_action_workloads = (
        create_sample_workload_queue()
    )

if "operator_decision_log" not in st.session_state:
    st.session_state.operator_decision_log = []

if "operator_flash_message" in st.session_state:
    message_type, message_text = st.session_state.pop(
        "operator_flash_message"
    )

    if message_type == "success":
        st.success(message_text)
    elif message_type == "warning":
        st.warning(message_text)
    else:
        st.info(message_text)

gpus = cast(
    list[GPUTelemetry],
    st.session_state.operator_action_gpus,
)

workloads = cast(
    list[Workload],
    st.session_state.operator_action_workloads,
)

# Use the mode selected on the Settings page.
selected_mode_value = str(
    st.session_state.get(
        "operating_mode",
        "Balanced",
    )
)

try:
    selected_mode = parse_operating_mode(
        selected_mode_value
    )
except ValueError:
    selected_mode = parse_operating_mode(
        "Balanced"
    )

control_column_1, control_column_2 = st.columns([3, 1])

with control_column_1:
    st.info(
        f"Current operating mode: {selected_mode.value}"
    )

with control_column_2:
    reset_demo = st.button(
        "Reset Decision Demo",
        key="reset_operator_demo",
    )

if reset_demo:
    st.session_state.operator_action_gpus = create_gpu_snapshot()
    st.session_state.operator_action_workloads = (
        create_sample_workload_queue()
    )
    st.session_state.operator_decision_log = []
    st.session_state.operator_flash_message = (
        "info",
        "The operator-action demonstration state was reset.",
    )
    st.rerun()

# ---------------------------------------------------------
# Workload selection
# ---------------------------------------------------------

workload_options = {
    f"{workload.workload_id} — {workload.name}": workload
    for workload in workloads
}

selected_workload_label = st.selectbox(
    "Select a workload",
    options=list(workload_options.keys()),
    key="decision_center_workload",
)

selected_workload = workload_options[selected_workload_label]

# ---------------------------------------------------------
# Backend decision pipeline
# ---------------------------------------------------------

pipeline_result = process_workload(
    gpus,
    selected_workload,
    selected_mode,
)

placement = cast(
    dict[str, object],
    pipeline_result["placement"],
)

decision = cast(
    dict[str, object],
    pipeline_result["decision"],
)

selected_gpu = cast(
    GPUTelemetry,
    pipeline_result["selected_gpu"],
)

risks = cast(
    dict[str, str],
    decision["risks"],
)

# ---------------------------------------------------------
# Selected workload
# ---------------------------------------------------------

st.divider()
st.subheader("Selected Workload")

workload_column_1, workload_column_2, workload_column_3, workload_column_4 = (
    st.columns(4)
)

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
    (
        f"{selected_workload.deadline_minutes} min"
        if selected_workload.deadline_minutes is not None
        else "No deadline"
    ),
)

workload_column_4.metric(
    "Current Assignment",
    selected_workload.assigned_gpu_id or "Not assigned",
)

# ---------------------------------------------------------
# Recommendation
# ---------------------------------------------------------

st.divider()
st.subheader("EcoTensor AI Recommendation")

result_column_1, result_column_2, result_column_3, result_column_4 = (
    st.columns(4)
)

result_column_1.metric(
    "Recommended GPU",
    selected_gpu.gpu_id,
)

result_column_2.metric(
    "EcoScore",
    f"{decision['ecoscore']}/100",
)

result_column_3.metric(
    "Rating",
    str(decision["rating"]),
)

result_column_4.metric(
    "Recommended Action",
    str(decision["action"]),
)

if bool(placement["placement_safe"]):
    st.success(
        "The recommended GPU placement is within the safety boundary."
    )
else:
    st.warning(
        "No fully safe GPU placement is available. "
        "Operator review is required."
    )

st.info(str(decision["explanation"]))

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
    {
        "Risk Type": "Overall Risk",
        "Level": risks["overall_risk"],
    },
]

st.dataframe(
    risk_rows,
    width="stretch",
    hide_index=True,
)

# ---------------------------------------------------------
# Human-in-the-loop operator controls
# ---------------------------------------------------------

st.divider()
st.subheader("Operator Review")

st.write(
    "The recommendation will not be applied until an operator approves it."
)

operator_note = st.text_area(
    "Operator note",
    placeholder=(
        "Optional: explain the reason for approving, rejecting, "
        "or requesting further review."
    ),
    key=f"operator_note_{selected_workload.workload_id}",
)

already_assigned = selected_workload.assigned_gpu_id is not None

unsafe_run_recommendation = (
    decision["action"] == "Run now"
    and not bool(placement["placement_safe"])
)

approve_disabled = (
    already_assigned
    or unsafe_run_recommendation
)

if already_assigned:
    st.info(
        f"This workload is already assigned to "
        f"{selected_workload.assigned_gpu_id}."
    )

if unsafe_run_recommendation:
    st.warning(
        "Approval is disabled because the recommended Run now placement "
        "is outside the safety boundary."
    )

approve_column, reject_column, review_column = st.columns(3)

approve_clicked = approve_column.button(
    "Approve Recommendation",
    type="primary",
    disabled=approve_disabled,
    key=f"approve_{selected_workload.workload_id}_{selected_mode.value}",
)

reject_clicked = reject_column.button(
    "Reject Recommendation",
    key=f"reject_{selected_workload.workload_id}_{selected_mode.value}",
)

review_clicked = review_column.button(
    "Request Further Review",
    key=f"review_{selected_workload.workload_id}_{selected_mode.value}",
)


def record_operator_action(
    operator_action: str,
    final_status: str,
    assignment_applied: bool,
) -> None:
    """
    Store one operator response in the current Streamlit session.
    """

    output = build_decision_output(
        pipeline_result,
        assignment_applied,
    )

        # Save the structured backend decision only after
    # the operator takes an action.
    log_decision(output)

    st.session_state.operator_decision_log.append(
        {
            "Timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "Workload ID": output.workload_id,
            "Workload": output.workload_name,
            "Mode": output.operating_mode,
            "Recommended GPU": output.selected_gpu_id,
            "EcoScore": output.ecoscore,
            "Recommended Action": output.recommended_action,
            "Overall Risk": output.overall_risk,
            "Operator Action": operator_action,
            "Final Status": final_status,
            "Assignment Applied": assignment_applied,
            "Operator Note": operator_note or "No note provided",
        }
    )


if approve_clicked:
    assignment_applied = False

    if decision["action"] == "Run now":
        apply_workload_assignment(
            selected_gpu,
            selected_workload,
        )
        assignment_applied = True
        final_status = "Approved and applied"
    else:
        final_status = "Approved without assignment"

    record_operator_action(
        operator_action="Approved",
        final_status=final_status,
        assignment_applied=assignment_applied,
    )

    st.session_state.operator_flash_message = (
        "success",
        (
            f"The recommendation for {selected_workload.name} "
            f"was approved."
        ),
    )

    st.rerun()

if reject_clicked:
    record_operator_action(
        operator_action="Rejected",
        final_status="Rejected by operator",
        assignment_applied=False,
    )

    st.session_state.operator_flash_message = (
        "warning",
        (
            f"The recommendation for {selected_workload.name} "
            f"was rejected. No assignment was applied."
        ),
    )

    st.rerun()

if review_clicked:
    record_operator_action(
        operator_action="Further review requested",
        final_status="Pending further review",
        assignment_applied=False,
    )

    st.session_state.operator_flash_message = (
        "info",
        (
            f"The recommendation for {selected_workload.name} "
            f"was sent for further review."
        ),
    )

    st.rerun()

# ---------------------------------------------------------
# GPU comparison
# ---------------------------------------------------------

st.divider()
st.subheader("GPU Comparison")

evaluation_rows = []

evaluations = cast(
    list[dict[str, object]],
    placement["evaluations"],
)

for evaluation in evaluations:
    gpu = cast(
        GPUTelemetry,
        evaluation["gpu"],
    )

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
    width="stretch",
    hide_index=True,
)

# ---------------------------------------------------------
# Operator decision history
# ---------------------------------------------------------

st.divider()
st.subheader("Operator Decision Log")

operator_log = st.session_state.operator_decision_log

if operator_log:
    st.dataframe(
        list(reversed(operator_log)),
        width="stretch",
        hide_index=True,
    )
else:
    st.info(
        "No operator action has been recorded in this dashboard session."
    )

st.caption(
    "EcoScore, risk assessment, safety checks, GPU placement, operating "
    "modes, and recommended actions come from the shared backend. "
    "Operator responses are stored temporarily in Streamlit session state."
)