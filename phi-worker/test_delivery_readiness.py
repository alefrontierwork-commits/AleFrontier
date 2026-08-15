import unittest
from unittest.mock import patch

import delivery_readiness


class DeliveryReadinessTests(unittest.TestCase):
    def test_passed_automated_checks_still_require_human_approval(self):
        test_report = {"release_gate": "PASS"}
        monitoring_report = {"report_type": "ALEFRONTIER_AGENT_MONITORING_REPORT", "metrics": {"failed_count": 0}}
        smoke = {"passed": True, "external_action_count": 0, "database_change_count": 0}
        report = delivery_readiness.build_report(test_report, monitoring_report, smoke)
        self.assertEqual(report["automated_gate"], "PASS")
        self.assertEqual(report["final_status"], "HUMAN_APPROVAL_REQUIRED")
        self.assertIn("DEL-06", report["manual_checks_pending"])

    @patch("delivery_readiness.agent_runner.run")
    def test_smoke_test_rejects_external_actions(self, run):
        run.return_value = {"status": "APPROVAL_PENDING", "requires_human_approval": True, "external_actions": ["send"], "database_changes": []}
        result = delivery_readiness.synthetic_smoke_test()
        self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()
