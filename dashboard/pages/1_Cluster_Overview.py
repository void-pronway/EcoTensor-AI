from typing import cast

import pandas as pd
import streamlit as st

from backend.core.thermal_risk import calculate_thermal_risk
from backend.models.gpu_telemetry import GPUTelemetry
from backend.services.telemetry_service import (
    get_cluster_summary,
    get_dashboard_telemetry,
)


st.set_page_config(
    page_title="Cluster Overview",
    page_icon="🖥️",
    layout="wide",
)

st.title("Cluster Overview")

st.write(
    "Monitor GPU utilization, temperature, power consumption, "
    "workload status, and thermal health."
)

st.caption(
    "Live simulated telemetry updates every two seconds while "
    "this page remains open."
)

TELEMETRY_STATE_KEY = "cluster_overview_telemetry"


@st.fragment(run_every="2s")
def render_live_cluster() -> None:
    """
    Advance and render the live dashboard telemetry snapshot.
    """

    previous_telemetry = cast(
        list[dict[str, object]] | None,
        st.session_state.get(
            TELEMETRY_STATE_KEY
        ),
    )

    telemetry = get_dashboard_telemetry(
        update_cycles=1,
        current_telemetry=previous_telemetry,
    )

    # Preserve the latest snapshot for the next fragment rerun.
    st.session_state[TELEMETRY_STATE_KEY] = telemetry

    cluster_summary = get_cluster_summary(
        telemetry,
    )

    # Reconstruct telemetry objects for the shared backend
    # thermal-risk calculation.
    gpus = [
        GPUTelemetry(**gpu_data)
        for gpu_data in telemetry
    ]

    thermal_risks = {
        gpu.gpu_id: calculate_thermal_risk(gpu)
        for gpu in gpus
    }

    unsafe_gpu_count = sum(
        risk in ["High", "Critical"]
        for risk in thermal_risks.values()
    )

    # -----------------------------------------------------
    # Cluster summary
    # -----------------------------------------------------

    (
        summary_column_1,
        summary_column_2,
        summary_column_3,
        summary_column_4,
    ) = st.columns(4)

    summary_column_1.metric(
        "Total GPUs",
        int(cluster_summary["total_gpus"]),
    )

    summary_column_2.metric(
        "Average Temperature",
        (
            f"{float(cluster_summary['average_temperature']):.1f} °C"
        ),
    )

    summary_column_3.metric(
        "Average Utilization",
        (
            f"{float(cluster_summary['average_utilization']):.1f}%"
        ),
    )

    summary_column_4.metric(
        "Total Power Usage",
        (
            f"{float(cluster_summary['total_power_usage']):.0f} W"
        ),
    )

    activity_column_1, activity_column_2 = st.columns(2)

    activity_column_1.metric(
        "Active GPUs",
        int(cluster_summary["active_gpus"]),
    )

    activity_column_2.metric(
        "Idle GPUs",
        int(cluster_summary["idle_gpus"]),
    )

    if unsafe_gpu_count == 0:
        st.success(
            "All GPUs are currently within safe thermal conditions."
        )
    else:
        st.warning(
            f"{unsafe_gpu_count} GPU(s) currently have High or Critical "
            "thermal risk."
        )

    # -----------------------------------------------------
    # Individual GPU cards
    # -----------------------------------------------------

    st.divider()
    st.subheader("GPU Fleet")

    gpu_columns = st.columns(2)

    for index, gpu in enumerate(gpus):
        risk = thermal_risks[gpu.gpu_id]

        with gpu_columns[index % 2]:
            with st.container(border=True):
                st.markdown(
                    f"### {gpu.gpu_id}"
                )

                if risk in ["Critical", "High"]:
                    st.error(
                        f"Thermal Risk: {risk}"
                    )
                elif risk == "Medium":
                    st.warning(
                        f"Thermal Risk: {risk}"
                    )
                else:
                    st.success(
                        f"Thermal Risk: {risk}"
                    )

                (
                    metric_column_1,
                    metric_column_2,
                ) = st.columns(2)

                metric_column_1.metric(
                    "Temperature",
                    f"{gpu.temperature} °C",
                )

                metric_column_2.metric(
                    "Power Usage",
                    f"{gpu.power_usage} W",
                )

                st.write(
                    f"**Utilization:** {gpu.utilization}%"
                )

                st.progress(
                    min(
                        max(
                            float(gpu.utilization) / 100,
                            0.0,
                        ),
                        1.0,
                    )
                )

                workload_name = (
                    gpu.workload
                    if gpu.workload is not None
                    else "No active workload"
                )

                st.write(
                    f"**Current Workload:** {workload_name}"
                )

                st.write(
                    f"**Idle Time:** {gpu.idle_time}"
                )

    # -----------------------------------------------------
    # Full telemetry table
    # -----------------------------------------------------

    st.divider()
    st.subheader("GPU Telemetry Table")

    gpu_rows = []

    for gpu in gpus:
        gpu_rows.append(
            {
                "GPU": gpu.gpu_id,
                "Temperature (°C)": gpu.temperature,
                "Utilization (%)": gpu.utilization,
                "Power Usage (W)": gpu.power_usage,
                "Idle Time": gpu.idle_time,
                "Workload": gpu.workload or "Idle",
                "Thermal Risk": thermal_risks[gpu.gpu_id],
            }
        )

    gpu_table = pd.DataFrame(
        gpu_rows
    )

    st.dataframe(
        gpu_table,
        width="stretch",
        hide_index=True,
    )

    st.caption(
        "GPU telemetry and cluster summary are provided through the "
        "official backend telemetry service. Thermal-risk assessment "
        "comes from the shared EcoTensor AI backend."
    )


render_live_cluster()