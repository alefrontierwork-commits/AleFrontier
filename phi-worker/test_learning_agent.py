import json
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import learning_agent


class LearningAgentTests(unittest.TestCase):
    def test_excludes_sensitive_observations_without_retaining_them(self):
        payload = "\n".join([
            json.dumps({"event_type": "classification", "component": "sales", "outcome": "ok"}),
            json.dumps({"event_type": "error", "component": "sales", "error_category": "timeout", "contact": "person@example.com"}),
            json.dumps({"event_type": "error", "component": "agent", "error_category": "denied", "note": "API_KEY=abc"}),
        ])
        with patch.object(Path, "read_text", return_value=payload):
            source = Path("observations.jsonl")
            safe, excluded = learning_agent.load_safe_observations(source)
        self.assertEqual(safe, [{"event_type": "classification", "component": "sales", "outcome": "ok"}])
        self.assertEqual(excluded["personal_data"], 1)
        self.assertEqual(excluded["security_or_secret"], 1)

    def test_report_requires_all_review_gates(self):
        candidate = {"id": "v01", "title": "T", "problem": "P", "change": "C", "expected_effect": "E", "risk": "R", "test": "T"}
        report = learning_agent.build_report({"total_observations": 1}, {}, [candidate] * 10)
        self.assertEqual(len(report["candidates"]), 10)
        self.assertEqual(report["candidates"][0]["status"], "CLAUDE_REVIEW_PENDING")
        self.assertIsNone(report["candidates"][0]["codex_review"])
        self.assertIn("no_training_no_deployment", report["scope"])
        self.assertIn("each of all ten candidates", report["next_gate"])

    def test_review_loader_excludes_sensitive_feedback(self):
        payload = json.dumps([
            {"candidate_id": "v01", "claude_opinion": "Add an approval state", "codex_opinion": "Add a test"},
            {"candidate_id": "v02", "claude_opinion": "Email person@example.com for details"},
        ])
        with patch.object(Path, "read_text", return_value=payload):
            reviews, excluded = learning_agent.load_safe_reviews(Path("reviews.json"))
        self.assertEqual(len(reviews), 1)
        self.assertEqual(excluded["personal_data"], 1)

    @patch("learning_agent.urlopen")
    def test_candidate_generator_retries_then_normalizes_versions(self, urlopen):
        incomplete = {"candidates": [{"title": "Missing fields"}]}
        candidate = {"id": "any", "title": "T", "problem": "P", "change": "C", "expected_effect": "E", "risk": "R", "test": "T"}
        complete = {"candidates": [candidate] * 10}
        def response_for(payload):
            response = MagicMock()
            response.__enter__.return_value = response
            response.read.return_value = json.dumps({"response": json.dumps(payload)}).encode()
            return response
        urlopen.side_effect = [response_for(incomplete), response_for(complete)]
        candidates = learning_agent.request_candidates({"total_observations": 1})
        self.assertEqual(len(candidates), 10)
        self.assertEqual(candidates[0]["id"], "v01")
        self.assertEqual(urlopen.call_count, 2)


if __name__ == "__main__":
    unittest.main()
