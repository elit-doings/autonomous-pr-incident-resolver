# 🛡️ Autonomous PR & Production Incident Resolver

### AI-Assisted Incident Intelligence and Controlled Remediation

An AI-assisted incident management system built with Python, FastAPI, PostgreSQL, Supabase and Streamlit.

**Live API:** https://autonomous-pr-incident-resolver.onrender.com

**Live Dashboard:** https://autonomous-pr-incident-resolver-evjvarcxszkdejdcbtttsv.streamlit.app

**GitHub:** https://github.com/elit-doings/autonomous-pr-incident-resolver

---

## Project Overview

This project explores how intelligent systems can help engineering teams investigate production incidents, identify potential root causes, assess operational risks and coordinate safer remediation.

## Key Features

### Incident Intelligence
- Incident classification and severity assessment.
- Business impact and priority calculation.
- Incident correlation and root-cause hypotheses.
- Risk forecasting and trend analysis.

### AI-Assisted Investigation
- Investigation guidance and recommendations.
- Potential root-cause identification.
- Evidence-based investigation summaries.

### Controlled Remediation
- Repair proposal generation.
- Static repair validation.
- Allowlisted sandbox actions.
- Signed approval verification.
- Execution policy enforcement.
- Recovery verification.

### Security and Governance
- API key authentication and input validation.
- Human approval gates.
- HMAC-based approval integrity checks.
- Execution audit logging.
- Production execution restrictions.

## Architecture Diagram

![System Architecture](assets/architecture.png)

## System Architecture

```mermaid
flowchart TD
    A[Production Incident] --> B[FastAPI]
    B --> C[Authentication and Validation]
    C --> D[Incident Intelligence Engine]
    D --> E[Classification and Risk Analysis]
    E --> F[Root Cause Investigation]
    F --> G[Repair Recommendation]
    G --> H[Repair Validation]
    H --> I[Human Approval Gate]
    I --> J[Execution Policy]
    J --> K[Controlled Sandbox]
    K --> L[Execution Audit]
    L --> M[Recovery Verification]
    D --> N[Supabase PostgreSQL]
    N --> O[Streamlit Dashboard]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| FastAPI | Backend API |
| Streamlit | Monitoring dashboard |
| PostgreSQL | Persistent data storage |
| Supabase | Database infrastructure |
| Pytest | Automated testing |
| GitHub | Version control |
| Render | API deployment |
| Google Colab | Development and testing |
| Groq | LLM integration |

## Safety Architecture

The deployed application operates in `SIMULATION_ONLY` mode.

The local controlled execution engine operates in `SANDBOX_ONLY` mode.

- Human approval verification is implemented.
- Signed approval integrity checks are implemented.
- Only allowlisted sandbox actions are accepted.
- Severity, risk and repair-validation policies are enforced.
- Execution audit records are maintained.
- Automatic production deployment is disabled.

**Important limitations:** Sandbox actions simulate state transitions in temporary files. They do not perform real database recovery, worker restarts or cache operations. HMAC verification does not independently authenticate a real human identity. Production remediation is not enabled.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API availability |
| POST | `/incidents/analyze` | Analyze an incident |

The analysis endpoint requires API key authentication through the `x-api-key` header.

## Live Demonstration

- [Live API](https://autonomous-pr-incident-resolver.onrender.com)
- [Live Dashboard](https://autonomous-pr-incident-resolver-evjvarcxszkdejdcbtttsv.streamlit.app)
- [GitHub Repository](https://github.com/elit-doings/autonomous-pr-incident-resolver)

## Local Installation

Clone the repository:

```bash
git clone https://github.com/elit-doings/autonomous-pr-incident-resolver.git
cd autonomous-pr-incident-resolver
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure `API_ACCESS_KEY`, `DATABASE_URL` and `GROQ_API_KEY` as environment variables. Never commit real credentials.

Start the API:

```bash
uvicorn main:app --reload
```

Start the dashboard:

```bash
streamlit run incident_dashboard.py
```

## Testing and Verification

| Component | Verification |
|---|---|
| API health endpoint | Verified |
| API authentication | Tested |
| Incident intelligence | Tested |
| Sandbox execution | Controlled tests passed |
| Signed approval verification | Security tests passed |
| Execution audit logging | Tested |
| Recovery verification | Controlled tests passed |
| Production execution | Disabled |

See `FINAL_PROJECT_STATUS.md` and `PHASE2_SANDBOX_REPORT.md` for details.


## Dashboard Screenshots

### 1. Incident Dashboard Overview
![Dashboard Overview](assets/dashboard-overview.jpg)

### 2. Predictive Incident Intelligence
![Dashboard Intelligence](assets/dashboard-intelligence.jpg)

### 3. Live Incident Analysis
![Incident Analysis](assets/incident-analysis.jpg)

### 4. Detailed Incident Analysis and Safety Controls
![Incident Analysis Details](assets/incident-analysis-details.jpg)

---

## Future Improvements

- Independently authenticated human approval.
- Isolated runtime testing of generated repairs.
- Real service health verification.
- Secure audit-log integrity and access controls.
- Tested rollback mechanisms.
- Supervised integration with real operational systems.

## Developer

**AI Engineering | Python | Machine Learning | LLM Applications | AI Agents**

GitHub: https://github.com/elit-doings

---

**Development milestone:** Completed  
**Controlled sandbox testing:** Passed  
**Production execution:** Disabled

This project is an engineering exploration of safer AI-assisted incident investigation and remediation.


## 🎬 Live Project Demonstration

Watch the full project walkthrough:

[▶️ Watch Autonomous PR & Production Incident Resolver](https://youtu.be/DFOWllRlVkE)

The demonstration covers:
- Incident submission and classification
- AI-assisted incident analysis
- Root-cause investigation
- Risk assessment
- Human approval and safety controls

**Execution Mode:** SIMULATION_ONLY  
**Production Execution:** DISABLED
