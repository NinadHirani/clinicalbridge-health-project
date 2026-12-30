"""Run the supported fixed demo and verify held routes without any live provider."""
import json

from fastapi.testclient import TestClient
from clinicalbridge.server import app


def main():
    with TestClient(app) as client:
        demo = client.get("/demo")
        demo.raise_for_status()
        fixture = demo.json()
        assert fixture["data_classification"] == "SYNTHETIC"
        assert fixture["clinical_use"] is False
        card = client.get("/agent_card.json").json()
        assert card["tools_enabled"] is False
        for tool in card["tools"]:
            response = client.post(tool["endpoint"], json={})
            assert response.status_code == 403, tool["name"]
        print(json.dumps(fixture, indent=2))


if __name__ == "__main__":
    main()
