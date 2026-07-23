import streamlit as st

st.set_page_config(
    page_title="Workload Manager",
    page_icon="📋",
    layout="wide",
)

st.title("Workload Manager")

st.write(
    "View, add, inspect, and manage AI workloads running "
    "inside the simulated GPU cluster."
)

st.info(
    "Workload data and controls will be connected to "
    "Pronoy's backend simulator later."
)