import streamlit as st

st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide",
)

st.title("Settings")

st.write(
    "Configure EcoTensor AI operating mode and simulation preferences."
)

mode = st.selectbox(
    "Operating Mode",
    ["Performance Mode", "Balanced Mode", "Eco Mode"],
)

st.success(f"Selected operating mode: {mode}")

st.info(
    "The selected mode will later be connected to EcoTensor AI's "
    "policy-driven and risk-aware decision engine."
)