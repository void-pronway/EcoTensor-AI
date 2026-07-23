import pandas as pd
import streamlit as st

from backend.core.thermal_risk import calculate_thermal_risk
from dashboard.components.demo_data import create_gpu_snapshot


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

# Load the dashboard-safe GPU demonstration snapshot.
gpus = create_gpu_snapshot()

thermal_risks = {
    gpu.gpu_id: calculate_thermal_risk(gpu)
    for gpu in gpus
}

# ---------------------------------------------------------
# Cluster summary
# ---------------------------------------------------------

total_power = sum(gpu.power_usage for gpu in gpus)

average_temperature = sum(
    gpu.temperature for gpu in gpus
) / len(gpus)

average_utilization = sum(
    gpu.utilization for gpu in gpus
) / len(gpus)

unsafe_gpu_count = sum(
    risk in ["High", "Critical"]
    for risk in thermal_risks.values()
)

summary_column_1, summary_column_2, summary_column_3, summary_column_4 = (
    st.columns(4)
)

summary_column_1.metric(
    "Total GPUs",
    len(gpus),
)

summary_column_2.metric(
    "Average Temperature",
    f"{average_temperature:.1f} °C",
)

summary_column_3.metric(
    "Average Utilization",
    f"{average_utilization:.1f}%",
)

summary_column_4.metric(
    "Total Power Usage",
    f"{total_power} W",
)

if unsafe_gpu_count == 0:
    st.success("All GPUs are currently within safe thermal conditions.")
else:
    st.warning(
        f"{unsafe_gpu_count} GPU(s) currently have High or Critical "
        "thermal risk."
    )

# ---------------------------------------------------------
# Individual GPU cards
# ---------------------------------------------------------

st.divider()
st.subheader("GPU Fleet")

gpu_columns = st.columns(2)

for index, gpu in enumerate(gpus):
    risk = thermal_risks[gpu.gpu_id]

    with gpu_columns[index % 2]:
        with st.container(border=True):
            st.markdown(f"### {gpu.gpu_id}")

            if risk == "Critical":
                st.error(f"Thermal Risk: {risk}")
            elif risk == "High":
                st.error(f"Thermal Risk: {risk}")
            elif risk == "Medium":
                st.warning(f"Thermal Risk: {risk}")
            else:
                st.success(f"Thermal Risk: {risk}")

            metric_column_1, metric_column_2 = st.columns(2)

            metric_column_1.metric(
                "Temperature",
                f"{gpu.temperature} °C",
            )

            metric_column_2.metric(
                "Power Usage",
                f"{gpu.power_usage} W",
            )

            st.write(f"**Utilization:** {gpu.utilization}%")

            st.progress(
                gpu.utilization / 100,
            )

            workload_name = (
                gpu.workload
                if gpu.workload is not None
                else "No active workload"
            )

            st.write(f"**Current Workload:** {workload_name}")
            st.write(f"**Idle Time:** {gpu.idle_time}")

# ---------------------------------------------------------
# Full telemetry table
# ---------------------------------------------------------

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

gpu_table = pd.DataFrame(gpu_rows)

st.dataframe(
    gpu_table,
    use_container_width=True,
    hide_index=True,
)

st.caption(
    "GPU telemetry currently comes from the dashboard-safe demonstration "
    "snapshot. Thermal-risk results come from the shared backend."
)