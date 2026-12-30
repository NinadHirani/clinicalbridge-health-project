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

def test_demo_is_fixed_and_held_paths_discard_input(monkeypatch):
    from clinicalbridge.server import app

    def no_network(*args, **kwargs):
        raise AssertionError("Demo must not contact a provider")

    monkeypatch.setattr("socket.create_connection", no_network)
    with TestClient(app) as demo_client:
        fixture = demo_client.get("/demo").json()
        assert demo_client.get("/demo", params={"patient_id": "fixture-private"}).json() == fixture
        response = demo_client.post("/tools/get_patient_summary",
            params={"patient_id": "fixture-private"}, json={"note": "fixture-private"})
        assert response.status_code == 403
        assert "fixture-private" not in response.text
        dashboard = demo_client.get("/")
        assert "clinical tools disabled" in dashboard.text
        for step in fixture["steps"]:
            assert step["name"] in dashboard.text
        assert "/tools/get_patient_summary" not in dashboard.text
