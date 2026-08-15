import unittest

import monitoring_report


class MonitoringReportTests(unittest.TestCase):
    def test_aggregates_metadata_without_request_content(self):
        report = monitoring_report.build_report([
            {"event": "request_completed", "duration_ms": 100},
            {"event": "request_blocked", "duration_ms": 20, "reason": "personal_data"},
            {"event": "request_failed", "duration_ms": 6001, "error": "OSError"},
        ], 0, 5000)
        self.assertEqual(report["metrics"]["approval_pending_count"], 1)
        self.assertEqual(report["metrics"]["blocked_count"], 1)
        self.assertEqual(report["metrics"]["failed_count"], 1)
        self.assertEqual(report["metrics"]["error_categories"], {"personal_data": 1, "OSError": 1})
        self.assertTrue(any(alert["code"] == "LATENCY_THRESHOLD_EXCEEDED" for alert in report["alerts"]))
        self.assertNotIn("content", report["metrics"])
        self.assertNotIn("content", report["period"])

    def test_empty_events_warns_without_failing(self):
        report = monitoring_report.build_report([], 0)
        self.assertIsNone(report["metrics"]["success_rate_percent"])
        self.assertEqual(report["alerts"][0]["code"], "NO_AGENT_EVENTS")


if __name__ == "__main__":
    unittest.main()
