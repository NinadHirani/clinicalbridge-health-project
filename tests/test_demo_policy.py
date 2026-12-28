import unittest
from clinicalbridge.demo_policy import demo_workflow, held_tool_response

class DemoPolicyTest(unittest.TestCase):
    def test_synthetic_workflow_not_clinical_advice(self):
        sample=demo_workflow()
        self.assertEqual(sample["data_classification"],"SYNTHETIC")
        self.assertFalse(sample["clinical_use"])
        self.assertTrue(sample["steps"])

    def test_held_response_never_echoes_inputs(self):
        held=held_tool_response()
        self.assertFalse(held["clinical_use"])
        self.assertIn("error",held)
