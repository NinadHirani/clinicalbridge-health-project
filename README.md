# ClinicalBridge

Educational synthetic discharge-workflow demonstration built with Python, FastAPI and MCP tool interfaces. The current review version does not accept patient records or perform clinical decisions. No provider credentials, live FHIR records or network calls are required for the fixed workflow.

## Quick start

From a clean checkout using Python 3.11 or later:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -e '.[dev]'
HOST=127.0.0.1 python -m clinicalbridge.server
```

Open http://127.0.0.1:8080/ for the fictional workflow. The same fixed fixture is available at `GET /demo`; `GET /health` checks the service. Clinical REST calls return HTTP 403, and MCP tool functions return a held response. The discovery card identifies the tools as disabled.

## Architecture

```mermaid
flowchart LR
    Browser --> HTTP[FastAPI HTTP app]
    HTTP --> Fixture[Fixed synthetic workflow]
    HTTP --> Gate[Clinical route hold]
    Gate --> Denied[403 held response]
    MCP[MCP tool interfaces] --> Hold[Held response]
```

The historical FHIR, SHARP and LLM integrations remain in the source for review. They are outside the supported demo path. Legacy implementation tests use synthetic mocks. Do not configure a real clinical connection.

## Verification

```bash
python -m pytest tests/ -q
```

The test suite exercises the fixed fixture, discovery, clinical route holds, dashboard and synthetic mocked patient-summary implementation. The original hackathon documentation is preserved in [docs/hackathon-history.md](docs/hackathon-history.md) as historical context. No clinical validation or production deployment is claimed.

The project is an educational engineering demonstration, not a clinical service. Real-world use would require a separate independent review.
