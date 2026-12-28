"""Release boundary: public demonstration uses a fixed synthetic workflow."""


def held_tool_response():
    return {
        "error": "Clinical tools are not available in the public demonstration.",
        "data_classification": "SYNTHETIC",
        "clinical_use": False,
    }


def demo_workflow():
    # Fictional process status, not medical advice or a real patient record.
    return {
        "demo_id": "fictional-workflow-001",
        "data_classification": "SYNTHETIC",
        "clinical_use": False,
        "steps": [
            {"name": "Source record", "status": "synthetic fixture"},
            {"name": "Review checklist", "status": "human review required"},
            {"name": "Draft handover", "status": "illustration only"},
        ],
        "notice": "Educational software demonstration. Do not submit real patient data.",
    }
