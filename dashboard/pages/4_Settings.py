import streamlit as st

from backend.core.operating_modes import (
    OperatingMode,
    get_mode_config,
)


st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide",
)

st.title("Settings")

st.write(
    "Configure EcoTensor AI operating priorities for performance, "
    "efficiency, thermal safety, and workload delay."
)

# ---------------------------------------------------------
# Operating mode selection
# ---------------------------------------------------------

mode_values = [
    mode.value
    for mode in OperatingMode
]

# Permanent value shared across all dashboard pages.
if "operating_mode" not in st.session_state:
    st.session_state["operating_mode"] = OperatingMode.BALANCED.value


def save_operating_mode() -> None:
    """
    Copy the temporary widget value into permanent session state.
    """

    st.session_state["operating_mode"] = st.session_state[
        "_operating_mode"
    ]


# Restore the permanent value whenever the Settings page opens.
st.session_state["_operating_mode"] = st.session_state[
    "operating_mode"
]

st.selectbox(
    "Operating Mode",
    options=mode_values,
    key="_operating_mode",
    on_change=save_operating_mode,
)

selected_mode = OperatingMode(
    st.session_state["operating_mode"]
)

mode_config = get_mode_config(selected_mode)

st.success(
    f"Selected operating mode: {mode_config.mode.value}"
)

st.info(mode_config.description)

# ---------------------------------------------------------
# Mode priorities
# ---------------------------------------------------------

st.divider()
st.subheader("Decision Priorities")

priority_column_1, priority_column_2, priority_column_3 = st.columns(3)

priority_column_1.metric(
    "Performance Weight",
    f"{mode_config.performance_weight * 100:.0f}%",
)

priority_column_2.metric(
    "Efficiency Weight",
    f"{mode_config.efficiency_weight * 100:.0f}%",
)

priority_column_3.metric(
    "Thermal Weight",
    f"{mode_config.thermal_weight * 100:.0f}%",
)

st.markdown("#### Performance Priority")
st.progress(mode_config.performance_weight)

st.markdown("#### Energy-Efficiency Priority")
st.progress(mode_config.efficiency_weight)

st.markdown("#### Thermal-Safety Priority")
st.progress(mode_config.thermal_weight)

# ---------------------------------------------------------
# Delay policy
# ---------------------------------------------------------

st.divider()
st.subheader("Workload Delay Policy")

if mode_config.allow_delay:
    st.success(
        "Safe delay is allowed for delay-tolerant workloads when "
        "deadline, workload, and thermal risks remain acceptable."
    )
else:
    st.warning(
        "Workload delay is disabled. The mode prioritizes immediate "
        "execution while still respecting safety boundaries."
    )

# ---------------------------------------------------------
# Mode comparison
# ---------------------------------------------------------

st.divider()
st.subheader("Operating Mode Comparison")

comparison_rows = []

for mode in OperatingMode:
    config = get_mode_config(mode)

    comparison_rows.append(
        {
            "Mode": config.mode.value,
            "Performance Weight": (
                f"{config.performance_weight * 100:.0f}%"
            ),
            "Efficiency Weight": (
                f"{config.efficiency_weight * 100:.0f}%"
            ),
            "Thermal Weight": (
                f"{config.thermal_weight * 100:.0f}%"
            ),
            "Delay Allowed": config.allow_delay,
            "Description": config.description,
        }
    )

st.dataframe(
    comparison_rows,
    use_container_width=True,
    hide_index=True,
)

st.caption(
    "Operating-mode configurations come from the shared backend. "
    "The selected mode is stored for the current dashboard session. "
    "The decision engine does not yet consume this mode automatically."
)