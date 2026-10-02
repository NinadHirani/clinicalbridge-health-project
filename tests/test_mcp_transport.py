"""Smoke tests: verify the HTTP server responds correctly.

Runs in-process with FastAPI's TestClient, so no server needs to be running.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fastapi.testclient import TestClient

from clinicalbridge.server import app

client = TestClient(app)


def test_health():
    """Health check endpoint."""
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_agent_card():
    """Agent card lists all five tools with their REST endpoints."""
    r = client.get("/agent_card.json")
    assert r.status_code == 200
    data = r.json()
    assert data["protocol"] == "mcp"
    assert data["transport"] == "http"
    assert len(data["tools"]) == 5
    assert all(tool["name"] and tool["endpoint"].startswith("/tools/") for tool in data["tools"])


def test_dashboard():
    """Root serves the HTML dashboard."""
    r = client.get("/")
    assert r.status_code == 200
    assert "ClinicalBridge MCP" in r.text


def test_icd10_endpoint():
    """ICD-10 tool maps a known condition to its code."""
    r = client.post("/tools/get_icd10_suggestions", json=["hypertension"])
    assert r.status_code == 200
    data = r.json()
    assert data["suggestions"][0]["primary_code"] == "I10"


def test_followup_slots_endpoint():
    """Follow-up tool returns synthetic slots for the requested specialty."""
    r = client.post(
        "/tools/find_followup_slots",
        params={"specialty": "cardiology", "zip_code": "94102"},
    )
    assert r.status_code == 200
    data = r.json()
    assert data["specialty"] == "cardiology"
    assert len(data["slots"]) > 0
