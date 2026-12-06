
import os
import json
import secrets
import uuid

from pathlib import Path
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
import psycopg
from psycopg.types.json import Jsonb
import engine

DATA_DIR = Path(__file__).parent / "data"
API_KEY = os.getenv("API_ACCESS_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")

app = FastAPI(
    title="Autonomous PR & Production Incident Resolver",
    version="1.0.0",
    docs_url=None,
    redoc_url=None
)

class IncidentRequest(BaseModel):
    incident: str = Field(min_length=5, max_length=1000)

def authenticate(api_key):
    if not API_KEY:
        raise HTTPException(503, "API authentication is not configured.")

    if not api_key or not secrets.compare_digest(api_key, API_KEY):
        raise HTTPException(401, "Invalid API key.")

def read_json(filename):
    path = DATA_DIR / filename

    if not path.exists():
        raise HTTPException(404, "Project data unavailable.")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

@app.get("/health")
def health():
    return {
        "status": "API_RUNNING",
        "execution_mode": "SIMULATION_ONLY"
    }

@app.get("/dashboard-data")
def dashboard_data(x_api_key: str = Header(default=None)):
    authenticate(x_api_key)

    return {
        "project": "Autonomous PR & Production Incident Resolver",
        "incident_history": read_json("incident_history.json"),
        "predictions": read_json("stage36_predictive_intelligence_report.json"),
        "performance": read_json("stage37_performance_intelligence_report.json"),
        "safety": {
            "execution_mode": "SIMULATION_ONLY",
            "human_approval_required": True,
            "automatic_execution": False,
            "automatic_production_changes": False
        }
    }



@app.get("/incidents/history")
def get_incident_history(
    x_api_key: str = Header(default=None)
):
    authenticate(x_api_key)

    if not DATABASE_URL:
        raise HTTPException(503, "Database is not configured.")

    try:
        with psycopg.connect(
            DATABASE_URL,
            connect_timeout=15,
            sslmode="require"
        ) as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT incident_id, incident, analysis, created_at
                    FROM incident_records
                    ORDER BY created_at DESC
                    LIMIT 100
                """)
                rows = cur.fetchall()

        records = [
            {
                "incident_id": str(row[0]),
                "incident": row[1],
                "analysis": row[2],
                "timestamp": row[3].isoformat() if row[3] else None
            }
            for row in rows
        ]

        return {"total": len(records), "incidents": records}

    except Exception:
        raise HTTPException(503, "Could not retrieve incident history.")

@app.post("/incidents/analyze")
def submit_incident(
    request: IncidentRequest,
    x_api_key: str = Header(default=None)
):
    authenticate(x_api_key)

    if not DATABASE_URL:
        raise HTTPException(503, "Database is not configured.")

    incident_id = str(uuid.uuid4())

    try:
        severity = engine.infer_incident_severity(request.incident)

        analysis = engine.orchestrate_incident(
            request.incident,
            severity
        )

        if not isinstance(analysis, dict):
            raise ValueError("Invalid engine result.")

        analysis.update({
            "status": "ANALYZED_FOR_HUMAN_REVIEW",
            "incident_id": incident_id,
            "human_approval_required": True,
            "automatic_execution": False,
            "automatic_production_changes": False,
            "execution_mode": "SIMULATION_ONLY"
        })

    except Exception:
        raise HTTPException(
            500,
            "Incident intelligence analysis failed. No production action was performed."
        )

    try:
        with psycopg.connect(
            DATABASE_URL,
            connect_timeout=15,
            sslmode="require"
        ) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO incident_records
                    (incident_id, incident, analysis)
                    VALUES (%s, %s, %s)
                    """,
                    (incident_id, request.incident, Jsonb(analysis))
                )

    except Exception:
        raise HTTPException(
            503,
            "Incident could not be saved. No production action was performed."
        )

    return {
        "incident_id": incident_id,
        "incident": request.incident,
        **analysis,
        "message": "Incident saved for human review. No production action was performed."
    }
