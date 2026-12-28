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


def test_public_tools_are_held():
    for path in ("/tools/get_icd10_suggestions", "/tools/find_followup_slots",
                 "/tools/get_patient_summary", "/tools/check_drug_interactions",
                 "/tools/generate_discharge_summary"):
        result = client.post(path, json={})
        assert result.status_code == 403
        assert result.json()["clinical_use"] is False

def test_synthetic_demo():
    result = client.get("/demo")
    assert result.status_code == 200
    assert result.json()["data_classification"] == "SYNTHETIC"
    assert result.json()["clinical_use"] is False
