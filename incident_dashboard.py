
import json
from pathlib import Path
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Autonomous Incident Intelligence",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Autonomous Incident Intelligence Dashboard")
st.caption("Production incident analysis and decision support")

DATA_FILE = Path(__file__).parent / "data" / "incident_history.json"

st.warning(
    "SIMULATION ONLY: Human approval required. "
    "No automatic production changes are performed."
)

if not DATA_FILE.exists():
    st.error("Incident history file not found.")
    st.stop()

try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        incidents = json.load(file)

    if isinstance(incidents, dict):
        incidents = incidents.get("incidents", [])

    if not isinstance(incidents, list):
        st.error("Unexpected incident history format.")
        st.stop()

    df = pd.DataFrame(incidents)

    st.subheader("Incident Overview")

    if df.empty:
        st.info("No incident records available.")
        st.stop()

    severity_values = []

    for incident in incidents:
        analysis = incident.get("analysis", {})
        if not isinstance(analysis, dict):
            analysis = {}

        value = (
            incident.get("severity")
            or incident.get("incident_severity")
            or analysis.get("severity")
            or analysis.get("incident_severity")
        )

        severity_values.append(
            str(value).upper() if value else "UNAVAILABLE"
        )

    severity = pd.Series(severity_values)
    known = severity[severity != "UNAVAILABLE"]

    critical = int((known == "CRITICAL").sum())
    high = int((known == "HIGH").sum())
    unavailable = int((severity == "UNAVAILABLE").sum())

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Incidents", len(df))
    col2.metric(
        "Critical Incidents",
        critical if len(known) else "N/A"
    )
    col3.metric(
        "High Incidents",
        high if len(known) else "N/A"
    )
    col4.metric("Severity Unavailable", unavailable)

    st.subheader("Incident History")
    st.dataframe(df, use_container_width=True)

    if len(known):
        st.subheader("Severity Distribution")
        st.bar_chart(known.value_counts())
    else:
        st.info("Severity information is unavailable for these records.")

    st.success("Incident history loaded successfully.")

except Exception as error:
    st.error(f"Dashboard error: {error}")
