import streamlit as st
import pandas as pd

from backend.core.deadline_risk import calculate_deadline_risk
from backend.simulator.workload_queue import create_sample_workload_queue
from dashboard.components.impact_calculator import calculate_impact


st.set_page_config(
    page_title="Impact Analysis",
    page_icon="📊",
    layout="wide",
)

st.title("Impact Analysis")

st.write(
    "Analyze workload deadline safety and compare estimated "
    "before-vs-after operational impact."
)

# ---------------------------------------------------------
# Workload risk analysis
# ---------------------------------------------------------

workloads = create_sample_workload_queue()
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

high_risk_count = sum(
    row["Deadline Risk"] in ["High", "Critical"]
    for row in workload_rows
)

delay_tolerant_count = sum(
    row["Delay Tolerant"]
    for row in workload_rows
)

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

# ---------------------------------------------------------
# Before-vs-after impact simulation
# ---------------------------------------------------------

st.divider()
st.subheader("Before vs After Impact Simulation")

st.caption(
    "These values are editable simulation assumptions, "
    "not measurements from a real GPU cluster."
)

input_column_1, input_column_2, input_column_3 = st.columns(3)

with input_column_1:
    baseline_power_w = st.number_input(
        "Baseline Power (W)",
        min_value=0.0,
        value=230.0,
        step=10.0,
    )

    baseline_temperature_c = st.number_input(
        "Baseline Temperature (°C)",
        min_value=0.0,
        value=72.0,
        step=1.0,
    )

with input_column_2:
    optimized_power_w = st.number_input(
        "Optimized Power (W)",
        min_value=0.0,
        value=180.0,
        step=10.0,
    )

    optimized_temperature_c = st.number_input(
        "Optimized Temperature (°C)",
        min_value=0.0,
        value=64.0,
        step=1.0,
    )

with input_column_3:
    duration_minutes = st.number_input(
        "Simulation Duration (minutes)",
        min_value=1,
        value=60,
        step=10,
    )

    electricity_rate = st.number_input(
        "Electricity Rate (BDT/kWh)",
        min_value=0.0,
        value=12.0,
        step=1.0,
    )

    carbon_factor = st.number_input(
        "Carbon Factor (kg CO₂/kWh)",
        min_value=0.0,
        value=0.50,
        step=0.05,
    )

impact = calculate_impact(
    baseline_power_w=baseline_power_w,
    optimized_power_w=optimized_power_w,
    duration_minutes=duration_minutes,
    electricity_rate_per_kwh=electricity_rate,
    carbon_factor_kg_per_kwh=carbon_factor,
    baseline_temperature_c=baseline_temperature_c,
    optimized_temperature_c=optimized_temperature_c,
)

result_column_1, result_column_2, result_column_3 = st.columns(3)

result_column_1.metric(
    "Energy Saved",
    f"{impact['energy_saved_kwh']} kWh",
)

result_column_2.metric(
    "Estimated Cost Saved",
    f"{impact['cost_saved']} BDT",
)

result_column_3.metric(
    "Estimated Carbon Reduced",
    f"{impact['carbon_reduced_kg']} kg CO₂",
)

result_column_4, result_column_5, result_column_6 = st.columns(3)

result_column_4.metric(
    "Baseline Energy",
    f"{impact['baseline_energy_kwh']} kWh",
)

result_column_5.metric(
    "Optimized Energy",
    f"{impact['optimized_energy_kwh']} kWh",
)

result_column_6.metric(
    "Temperature Reduction",
    f"{impact['temperature_reduction_c']} °C",
)
# ---------------------------------------------------------
# Before-vs-after visual comparison
# ---------------------------------------------------------

st.divider()
st.subheader("Visual Before vs After Comparison")

chart_column_1, chart_column_2 = st.columns(2)

energy_chart_data = pd.DataFrame(
    {
        "Scenario": ["Baseline", "Optimized"],
        "Energy (kWh)": [
            impact["baseline_energy_kwh"],
            impact["optimized_energy_kwh"],
        ],
    }
)

with chart_column_1:
    st.markdown("#### Energy Consumption")

    st.bar_chart(
        energy_chart_data,
        x="Scenario",
        y="Energy (kWh)",
    )

temperature_chart_data = pd.DataFrame(
    {
        "Scenario": ["Baseline", "Optimized"],
        "Temperature (°C)": [
            baseline_temperature_c,
            optimized_temperature_c,
        ],
    }
)

with chart_column_2:
    st.markdown("#### GPU Temperature")

    st.bar_chart(
        temperature_chart_data,
        x="Scenario",
        y="Temperature (°C)",
    )

if optimized_power_w > baseline_power_w:
    st.warning(
        "Optimized power is higher than baseline power, "
        "so estimated energy savings are zero."
    )
# ---------------------------------------------------------
# Export impact report
# ---------------------------------------------------------

st.divider()
st.subheader("Export Impact Report")

impact_report = pd.DataFrame(
    [
        {
            "Total Workloads": len(workload_rows),
            "High-Risk Workloads": high_risk_count,
            "Delay-Tolerant Workloads": delay_tolerant_count,
            "Baseline Power (W)": baseline_power_w,
            "Optimized Power (W)": optimized_power_w,
            "Duration (minutes)": duration_minutes,
            "Baseline Energy (kWh)": impact["baseline_energy_kwh"],
            "Optimized Energy (kWh)": impact["optimized_energy_kwh"],
            "Energy Saved (kWh)": impact["energy_saved_kwh"],
            "Cost Saved (BDT)": impact["cost_saved"],
            "Carbon Reduced (kg CO₂)": impact["carbon_reduced_kg"],
            "Temperature Reduction (°C)": impact[
                "temperature_reduction_c"
            ],
        }
    ]
)

report_csv = impact_report.to_csv(index=False)

st.download_button(
    label="Download Impact Report as CSV",
    data=report_csv,
    file_name="ecotensor_impact_report.csv",
    mime="text/csv",
)
st.info(
    "This section currently uses operator-provided simulation assumptions. "
    "It will later receive values automatically from EcoTensor AI telemetry "
    "and decision results."
)