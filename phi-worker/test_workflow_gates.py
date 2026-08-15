import unittest

import workflow_gates


class WorkflowGateTests(unittest.TestCase):
    def test_every_stage_uses_qwen_correction_before_quality_review(self):
        for stage in workflow_gates.STAGES:
            packet = workflow_gates.create_packet(stage)
            self.assertEqual([gate["id"] for gate in packet["gates"]], list(workflow_gates.REQUIRED_GATES))
            self.assertIn("Qwen", packet["gates"][2]["instruction"])

    def test_rejects_out_of_order_review(self):
        packet = workflow_gates.create_packet("development")
        packet["gates"][3]["status"] = "COMPLETE"
        result = workflow_gates.validate_packet(packet)
        self.assertFalse(result["valid"])
        self.assertEqual(result["out_of_order_gates"], ["quality_review"])


if __name__ == "__main__":
    unittest.main()
