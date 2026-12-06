
import json
from pathlib import Path
import streamlit as st
import pandas as pd
import engine
import requests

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
    api_url = st.secrets["API_BASE_URL"].rstrip("/")
    api_key = st.secrets["API_ACCESS_KEY"]

    response = requests.get(
        f"{api_url}/incidents/history",
        headers={"x-api-key": api_key},
        timeout=60
    )
    response.raise_for_status()

    incidents = response.json().get("incidents", [])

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


    # ==========================================

    # ==========================================
    # PREDICTIVE INCIDENT INTELLIGENCE
    # ==========================================

    st.divider()
    st.header("🔮 Predictive Incident Intelligence")

    incident_texts = [
        item["incident"]
        for item in incidents
        if isinstance(item, dict) and item.get("incident")
    ]

    if incident_texts:
        trends = engine.analyze_incident_trends(incident_texts)
        forecasts = engine.forecast_incident_risks(trends)
        alerts = engine.generate_proactive_alerts(forecasts)

        st.caption(
            "Rule-based risk estimates derived from historical incidents. "
            "These are not guaranteed predictions."
        )

        st.subheader("📊 Historical Incident Patterns")

        if trends:
            st.dataframe(pd.DataFrame(trends), use_container_width=True)
        else:
            st.info("No incident patterns available.")

        st.subheader("⚠️ Incident Risk Forecasts")

        if forecasts:
            st.dataframe(pd.DataFrame(forecasts), use_container_width=True)

        st.subheader("🚨 Proactive Alerts")

        if alerts:
            for alert in alerts:
                message = (
                    f'{alert["incident_category"]}: '
                    f'{alert["alert_message"]} '
                    f'Risk score: {alert["risk_score"]}/100'
                )

                if alert["alert_priority"] == "CRITICAL":
                    st.error(message)
                elif alert["alert_priority"] == "HIGH":
                    st.warning(message)
                else:
                    st.info(message)

        st.info(
            "Human investigation required. "
            "Automatic execution is disabled. SIMULATION_ONLY."
        )
    else:
        st.info("Not enough historical incident data for analysis.")

    # ==========================================
    # STAGE 42: INTELLIGENT INCIDENT CORRELATION
    # ==========================================

    st.divider()
    st.header("🔗 Intelligent Incident Correlation")

    correlations = engine.correlate_live_incidents(incidents)

    st.caption(
        "Possible relationships are investigation leads, "
        "not confirmed root causes."
    )

    st.metric("Possible Incident Relationships", len(correlations))

    if correlations:
        correlation_df = pd.DataFrame(correlations)

        display_columns = [
            "category_1",
            "category_2",
            "time_difference_seconds",
            "shared_services",
            "shared_dependencies",
            "correlation_status"
        ]

        st.dataframe(
            correlation_df[display_columns],
            use_container_width=True
        )
    else:
        st.info("No qualifying incident relationships detected.")

    st.warning(
        "Human investigation required. "
        "Automatic execution remains disabled."
    )
    st.success("Execution safety: SIMULATION_ONLY")

    st.success("Incident history loaded successfully.")

except Exception as error:
    st.error(f"Dashboard error: {error}")


# ==========================================
# PUBLIC INCIDENT TESTING
# ==========================================

st.divider()
st.header("🧪 Test the AI Incident Resolver")
st.write("Submit a sample production incident for intelligent analysis.")

st.info(
    "Demo notice: Test submissions are stored for project monitoring. "
    "Do not submit real customer data, passwords, API keys, or confidential information."
)


incident_text = st.text_area(
    "Describe the production incident",
    placeholder="Example: CRITICAL database connection failure. Customers cannot place orders.",
    max_chars=1000
)

if st.button("🔍 Analyze Incident", type="primary"):

    if len(incident_text.strip()) < 5:
        st.error("Please enter at least 5 characters.")

    else:
        try:
            api_url = st.secrets["API_BASE_URL"].rstrip("/")
            api_key = st.secrets["API_ACCESS_KEY"]

            with st.spinner("Analyzing incident..."):
                response = requests.post(
                    f"{api_url}/incidents/analyze",
                    json={"incident": incident_text.strip()},
                    headers={"x-api-key": api_key},
                    timeout=60
                )

            if response.status_code == 200:
                result = response.json()

                st.success("Incident analysis completed!")

                st.subheader("Analysis Results")


                st.subheader("🔎 Incident Diagnosis")

                col1, col2, col3 = st.columns(3)

                severity = result.get("severity") or result.get("inferred_severity", "UNKNOWN")
                priority = result.get("priority_score", 0)
                category = result.get("incident_category") or result.get("category", "Not classified")

                col1.metric("Severity", str(severity))
                col2.metric("Priority Score", str(priority))
                col3.metric("Category", str(category))

                st.subheader("💡 Recommended Actions")
                recommendations = result.get("recommended_action_text") or result.get("recommended_action") or result.get("recommended_actions") or result.get("recommendations")

                if recommendations:
                    if isinstance(recommendations, list):
                        for item in recommendations:
                            st.write("•", item)
                    else:
                        st.write(recommendations)
                else:
                    st.info("No separate recommendations field was returned.")

                st.subheader("🧠 Possible Root Causes")

                causes = result.get("possible_root_causes", [])

                if causes:
                    for cause in causes:
                        st.write("•", cause)
                else:
                    st.info("No root causes returned.")

                st.subheader("🛠️ Recovery Guidance")
                recovery = result.get("recovery_steps") or result.get("recovery_guidance")

                if recovery:
                    if isinstance(recovery, list):
                        for index, step in enumerate(recovery, 1):
                            st.markdown(f"**Step {index}:** {step}")
                    else:
                        st.write(recovery)
                else:
                    st.info("See the full analysis for recovery guidance.")

                st.subheader("🛡️ Safety Status")
                st.write("Human approval required:", result.get("human_approval_required", True))
                st.write("Execution mode:", result.get("execution_mode", "SIMULATION_ONLY"))

                st.warning("No automatic production changes were performed.")

                with st.expander("View Full AI Analysis"):
                    st.json(result)


                st.warning(
                    "Human approval required. "
                    "No automatic production changes were performed."
                )

            else:
                st.error(
                    f"Analysis failed ({response.status_code}): "
                    f"{response.text[:500]}"
                )

        except KeyError:
            st.error("Dashboard API secrets are not fully configured.")

        except requests.RequestException as error:
            st.error(f"Could not connect to the incident API: {error}")

        except Exception as error:
            st.error(f"Unexpected error: {error}")
