"""Test Patient Summary Tool"""

import pytest
from unittest.mock import AsyncMock, patch
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from clinicalbridge.tools import get_patient_summary


@pytest.mark.asyncio
async def test_patient_summary_missing_patient_id():
    """Test that patient_summary returns error when patient_id is missing."""
    result = await get_patient_summary("", ctx=None)
    assert "error" in result


@pytest.mark.asyncio
async def test_patient_summary_data_classification():
    """Test that all results include data_classification."""
    fixture = {"resourceType": "Patient", "id": "fixture-patient",
               "name": [{"given": ["Synthetic"], "family": "Example"}]}
    with patch("clinicalbridge.tools.FHIRClient") as client:
        fhir = client.return_value
        fhir.get_patient = AsyncMock(return_value=fixture)
        fhir.get_medications = AsyncMock(return_value=[])
        fhir.get_conditions = AsyncMock(return_value=[])
        fhir.get_allergies = AsyncMock(return_value=[])
        result = await get_patient_summary("fixture-patient", ctx=None)
    assert "error" not in result
    assert result["data_classification"] == "SYNTHETIC"
