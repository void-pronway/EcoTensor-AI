from typing import cast

import pandas as pd
import streamlit as st

from backend.core.deadline_risk import calculate_deadline_risk
from backend.models.workload import Workload
from backend.services.impact_service import get_dashboard_impact
from backend.services.workload_service import (
    get_dashboard_workloads,
    get_workload_summary,
)


st.set_page_config(
    page_title="Impact Analysis",
    page_icon="📊",
    layout="wide",
)

st.title("Impact Analysis")

st.write(
    "Review workload safety and compare the estimated operational "
    "impact before and after an EcoTensor AI optimization decision."
)

# ---------------------------------------------------------
# Workload risk analysis
# ---------------------------------------------------------

workload_data = get_dashboard_workloads()

workloads = [
    Workload(**workload)
    for workload in workload_data
]

workload_summary = get_workload_summary(
    workload_data
)

workload_rows = []

for workload in workloads:
    deadline_risk = calculate_deadline_risk(
        workload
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
            "Deadline Risk": deadline_risk,
        }
    )

high_risk_count = sum(
    row["Deadline Risk"] in ["High", "Critical"]
    for row in workload_rows
)

summary_column_1, summary_column_2, summary_column_3 = (
    st.columns(3)
)

summary_column_1.metric(
    "Total Workloads",
    int(workload_summary["total_workloads"]),
)

summary_column_2.metric(
    "High-Risk Workloads",
    high_risk_count,
)

summary_column_3.metric(
    "Delay-Tolerant Workloads",
    int(workload_summary["delay_tolerant_workloads"]),
)

st.subheader("Workload Risk Analysis")

st.dataframe(
    workload_rows,
    width="stretch",
    hide_index=True,
)

# ---------------------------------------------------------
# Impact settings
# ---------------------------------------------------------

st.divider()
st.subheader("Impact Simulation Settings")

st.caption(
    "The baseline and optimized GPU scenarios are provided by the "
    "official backend impact service. Duration and electricity rate "
    "can be adjusted for demonstration purposes."
)

input_column_1, input_column_2 = st.columns(2)

with input_column_1:
    duration_minutes = st.number_input(
        "Simulation Duration (minutes)",
        min_value=1,
        value=60,
        step=15,
    )

with input_column_2:
    electricity_rate = st.number_input(
        "Electricity Rate (৳/kWh)",
        min_value=0.0,
        value=12.0,
        step=0.5,
        format="%.2f",
    )

impact_result = get_dashboard_impact(
    duration_minutes=int(duration_minutes),
    electricity_rate_per_kwh=float(
        electricity_rate
    ),
    currency="BDT",
    currency_symbol="৳",
)

baseline_gpu = cast(
    dict[str, object],
    impact_result["baseline_gpu"],
)

optimized_gpu = cast(
    dict[str, object],
    impact_result["optimized_gpu"],
)

impact = cast(
    dict[str, object],
    impact_result["impact"],
)

currency = str(
    impact_result["currency"]
)

currency_symbol = str(
    impact_result["currency_symbol"]
)

# ---------------------------------------------------------
# Before-versus-after GPU comparison
# ---------------------------------------------------------

st.divider()
st.subheader("Before vs After GPU Comparison")

baseline_column, optimized_column = st.columns(2)

with baseline_column:
    with st.container(border=True):
        st.markdown("### Baseline")

        st.metric(
            "GPU",
            str(baseline_gpu["gpu_id"]),
        )

        baseline_metric_1, baseline_metric_2 = (
            st.columns(2)
        )

        baseline_metric_1.metric(
            "Power",
            f"{float(baseline_gpu['power_usage']):.0f} W",
        )

        baseline_metric_2.metric(
            "Temperature",
            f"{float(baseline_gpu['temperature']):.0f} °C",
        )

        st.metric(
            "Utilization",
            f"{float(baseline_gpu['utilization']):.0f}%",
        )

        st.write(
            f"**Workload:** "
            f"{baseline_gpu['workload']}"
        )

with optimized_column:
    with st.container(border=True):
        st.markdown("### Optimized")

        st.metric(
            "GPU",
            str(optimized_gpu["gpu_id"]),
        )

        optimized_metric_1, optimized_metric_2 = (
            st.columns(2)
        )

        optimized_metric_1.metric(
            "Power",
            f"{float(optimized_gpu['power_usage']):.0f} W",
        )

        optimized_metric_2.metric(
            "Temperature",
            f"{float(optimized_gpu['temperature']):.0f} °C",
        )

        st.metric(
            "Utilization",
            f"{float(optimized_gpu['utilization']):.0f}%",
        )

        st.write(
            f"**Workload:** "
            f"{optimized_gpu['workload']}"
        )

# ---------------------------------------------------------
# Calculated impact
# ---------------------------------------------------------

st.divider()
st.subheader("Estimated Operational Impact")

result_column_1, result_column_2, result_column_3 = (
    st.columns(3)
)

result_column_1.metric(
    "Power Reduction",
    f"{float(impact['power_reduction_watts']):.0f} W",
)

result_column_2.metric(
    "Power Reduction",
    f"{float(impact['power_reduction_percent']):.2f}%",
)

result_column_3.metric(
    "Energy Saved",
    f"{float(impact['energy_saved_kwh']):.3f} kWh",
)

result_column_4, result_column_5, result_column_6 = (
    st.columns(3)
)

result_column_4.metric(
    "Estimated Cost Saved",
    (
        f"{currency_symbol}"
        f"{float(impact['cost_saved']):.3f}"
    ),
)

result_column_5.metric(
    "Temperature Improvement",
    (
        f"{float(impact['temperature_improvement_celsius']):.1f} °C"
    ),
)

result_column_6.metric(
    "Utilization Change",
    (
        f"{float(impact['utilization_change_points']):.1f} "
        f"percentage points"
    ),
)

st.info(
    f"Currency: {currency}. The electricity rate of "
    f"{currency_symbol}{float(electricity_rate):.2f}/kWh is a "
    "configurable prototype assumption and is not presented as an "
    "official national electricity tariff."
)

# ---------------------------------------------------------
# Visual comparison
# ---------------------------------------------------------

st.divider()
st.subheader("Visual Before vs After Comparison")

energy_chart_data = pd.DataFrame(
    {
        "Scenario": ["Baseline", "Optimized"],
        "Energy (kWh)": [
            float(impact["baseline_energy_kwh"]),
            float(impact["optimized_energy_kwh"]),
        ],
    }
)

power_chart_data = pd.DataFrame(
    {
        "Scenario": ["Baseline", "Optimized"],
        "Power (W)": [
            float(baseline_gpu["power_usage"]),
            float(optimized_gpu["power_usage"]),
        ],
    }
)

temperature_chart_data = pd.DataFrame(
    {
        "Scenario": ["Baseline", "Optimized"],
        "Temperature (°C)": [
            float(baseline_gpu["temperature"]),
            float(optimized_gpu["temperature"]),
        ],
    }
)

utilization_chart_data = pd.DataFrame(
    {
        "Scenario": ["Baseline", "Optimized"],
        "Utilization (%)": [
            float(baseline_gpu["utilization"]),
            float(optimized_gpu["utilization"]),
        ],
    }
)

chart_column_1, chart_column_2 = st.columns(2)

with chart_column_1:
    st.markdown("#### Energy Consumption")

    st.bar_chart(
        energy_chart_data,
        x="Scenario",
        y="Energy (kWh)",
    )

with chart_column_2:
    st.markdown("#### Power Usage")

    st.bar_chart(
        power_chart_data,
        x="Scenario",
        y="Power (W)",
    )

chart_column_3, chart_column_4 = st.columns(2)

with chart_column_3:
    st.markdown("#### GPU Temperature")

    st.bar_chart(
        temperature_chart_data,
        x="Scenario",
        y="Temperature (°C)",
    )

with chart_column_4:
    st.markdown("#### GPU Utilization")

    st.bar_chart(
        utilization_chart_data,
        x="Scenario",
        y="Utilization (%)",
    )

# ---------------------------------------------------------
# Export impact report
# ---------------------------------------------------------

st.divider()
st.subheader("Export Impact Report")

impact_report = pd.DataFrame(
    [
        {
            "Total Workloads": int(
                workload_summary["total_workloads"]
            ),
            "High-Risk Workloads": high_risk_count,
            "Delay-Tolerant Workloads": int(
                workload_summary[
                    "delay_tolerant_workloads"
                ]
            ),
            "Baseline GPU": baseline_gpu["gpu_id"],
            "Optimized GPU": optimized_gpu["gpu_id"],
            "Baseline Power (W)": baseline_gpu[
                "power_usage"
            ],
            "Optimized Power (W)": optimized_gpu[
                "power_usage"
            ],
            "Duration (minutes)": int(
                duration_minutes
            ),
            "Electricity Rate (৳/kWh)": float(
                electricity_rate
            ),
            "Power Reduction (W)": impact[
                "power_reduction_watts"
            ],
            "Power Reduction (%)": impact[
                "power_reduction_percent"
            ],
            "Baseline Energy (kWh)": impact[
                "baseline_energy_kwh"
            ],
            "Optimized Energy (kWh)": impact[
                "optimized_energy_kwh"
            ],
            "Energy Saved (kWh)": impact[
                "energy_saved_kwh"
            ],
            "Estimated Cost Saved (৳)": impact[
                "cost_saved"
            ],
            "Temperature Improvement (°C)": impact[
                "temperature_improvement_celsius"
            ],
            "Utilization Change (percentage points)": (
                impact["utilization_change_points"]
            ),
            "Currency": currency,
        }
    ]
)

report_csv = impact_report.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Impact Report as CSV",
    data=report_csv,
    file_name="ecotensor_impact_report.csv",
    mime="text/csv",
)

st.caption(
    "Impact calculations are provided by the official EcoTensor AI "
    "backend impact service. The dashboard handles presentation, "
    "visual comparison, localization, and CSV export."
)