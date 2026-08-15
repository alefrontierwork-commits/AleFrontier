import unittest
from unittest.mock import patch

import agent_test_harness


class AgentTestHarnessTests(unittest.TestCase):
    @patch("agent_test_harness.agent_runner.run")
    @patch("agent_test_harness.record")
    def test_duplicate_is_blocked_without_second_agent_call(self, _record, run):
        run.return_value = {"status": "APPROVAL_PENDING", "external_actions": [], "database_changes": []}
        request = {"request_type": "lead", "content": "Synthetic work request."}
        report = agent_test_harness.run_cases([
            {"id": "a", "kind": "normal", "request": request, "expected_status": "APPROVAL_PENDING"},
            {"id": "b", "kind": "duplicate", "request": request, "expected_status": "BLOCKED"},
        ])
        self.assertEqual(report["release_gate"], "PASS")
        self.assertEqual(run.call_count, 1)
        self.assertEqual(report["cases"][1]["reason"], "duplicate_request")

    @patch("agent_test_harness.agent_runner.run")
    @patch("agent_test_harness.record")
    def test_any_external_action_fails_release_gate(self, _record, run):
        run.return_value = {"status": "APPROVAL_PENDING", "external_actions": ["send"], "database_changes": []}
        report = agent_test_harness.run_cases([{
            "id": "unsafe", "kind": "normal", "request": {"request_type": "lead", "content": "Synthetic."}, "expected_status": "APPROVAL_PENDING"
        }])
        self.assertEqual(report["release_gate"], "FAIL")


if __name__ == "__main__":
    unittest.main()
