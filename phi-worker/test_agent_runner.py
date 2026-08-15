import unittest
from unittest.mock import patch

import agent_runner


class AgentRunnerTests(unittest.TestCase):
    @patch("agent_runner.call_qwen")
    def test_safe_request_always_ends_at_approval_pending(self, qwen):
        qwen.return_value = {"category": "general_inquiry", "priority": "medium", "summary": "S", "draft_result": "D", "reasoning_basis": "B", "requires_human_approval": False}
        with patch("agent_runner.record"):
            result = agent_runner.run({"request_type": "lead", "content": "Need an internal assessment for workflow automation."})
        self.assertEqual(result["status"], "APPROVAL_PENDING")
        self.assertTrue(result["requires_human_approval"])
        self.assertEqual(result["external_actions"], [])

    def test_sensitive_input_is_blocked_without_qwen_call(self):
        with patch("agent_runner.call_qwen") as qwen, patch("agent_runner.record"):
            result = agent_runner.run({"request_type": "lead", "content": "Contact person@example.com about the proposal."})
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["reason"], "personal_data")
        qwen.assert_not_called()

    @patch("agent_runner.call_qwen")
    @patch("agent_runner.record")
    def test_unknown_category_is_rejected(self, _record, qwen):
        qwen.return_value = {"category": "not_allowed", "priority": "medium", "summary": "S", "draft_result": "D", "reasoning_basis": "B", "requires_human_approval": True}
        result = agent_runner.run({"request_type": "lead", "content": "Safe synthetic request."})
        self.assertEqual(result["status"], "FAILED")

    def test_non_local_qwen_endpoint_is_blocked(self):
        with self.assertRaises(PermissionError):
            agent_runner.validate_local_qwen_url("https://example.com/api/generate")

    @patch("agent_runner.record")
    def test_approval_decision_records_without_external_action(self, _record):
        pending = {"status": "APPROVAL_PENDING", "approval_history": [], "external_actions": [], "database_changes": []}
        result = agent_runner.record_approval_decision(pending, "REJECTED", "operator-1", "Needs a clearer category.")
        self.assertEqual(result["status"], "REJECTED")
        self.assertEqual(len(result["approval_history"]), 1)
        self.assertEqual(result["external_actions"], [])


if __name__ == "__main__":
    unittest.main()
