# 🛡️ Autonomous PR & Production Incident Resolver

An AI-assisted production incident intelligence system built with Python, FastAPI, Supabase PostgreSQL and Streamlit.

**Live API:** https://autonomous-pr-incident-resolver.onrender.com

## 🎯 Project Overview

This project explores how intelligent automation can support production incident management.

It analyzes incidents, assesses severity and business impact, identifies potential root causes, predicts risks and recommends actions for human review.

## ✨ Key Features

- Incident classification and severity assessment.
- Business impact and priority calculation.
- Root cause hypotheses and evidence extraction.
- Incident trend analysis and risk forecasting.
- Proactive recommendations and alerts.
- Response performance analytics.
- Human approval workflow.
- Persistent incident records using Supabase.
- Streamlit incident dashboard.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Production Incident] --> B[FastAPI]
    B --> C[Authentication and Validation]
    C --> D[Incident Intelligence Engine]
    D --> E[Risk and Impact Analysis]
    E --> F[Recommendations]
    F --> G[Human Approval]
    F --> H[Supabase Database]
    H --> I[Streamlit Dashboard]
    C[Authentication and Validation]
    C --> D[Incident Intelligence Engine]
    D --> E[Risk and Impact Analysis]
    E --> F[Recommendations]
    F --> G[Human Approval]
    F --> H[Supabase Database]
    H --> I[Streamlit Dashboard]

## Technology Stack

- Python
- FastAPI
- Streamlit
- PostgreSQL and Supabase
- Pytest
- GitHub
- Render
- Google Colab

## Safety

The system operates in simulation-only mode.

- Human approval is required.
- Automatic execution is disabled.
- Automatic production changes are disabled.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | API health check |
| POST | /incidents/analyze | Analyze an incident |

The analysis endpoint requires API key authentication through the x-api-key header.

## Local Installation

Clone the repository:

    git clone https://github.com/elit-doings/autonomous-pr-incident-resolver.git

Install dependencies:

    pip install -r requirements.txt

Start the API:

    uvicorn main:app --reload

Start the dashboard:

    streamlit run incident_dashboard.py

Configure API_ACCESS_KEY and DATABASE_URL as environment variables. Never commit real credentials.

## Current Verification Status

| Component | Status |
|---|---|
| Render API deployment | Verified |
| API health check | Passed |
| Supabase persistence | Verified |
| Authentication | Tested |
| Input validation | Tested |
| Recovered engine functions | 28 verified |
| Stage 36 predictive report | Completed |
| Stage 37 performance report | Completed |
| Dashboard syntax | Passed |
| Dashboard server health | Passed |
| Dashboard visual inspection | Pending |
| Historical 38-stage audit | Incomplete |

## Future Improvements

- Expand automated test coverage.
- Complete historical stage recovery.
- Improve dashboard design.
- Add advanced monitoring.
- Explore LLM-powered incident investigation.
- Integrate Retrieval-Augmented Generation.
- Develop human-approved remediation workflows.

## Author

**Victor Simon**

AI Engineering | Python | Machine Learning | Intelligent Automation

GitHub: https://github.com/elit-doings

---

This is an evolving engineering project. Verification status reflects the current implementation.
