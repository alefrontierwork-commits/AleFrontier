import unittest
from unittest.mock import patch

import spec_generator


REQUIREMENT = {
    "project_name": "Synthetic Agent", "business_problem": "Need a draft.", "workflow_goal": "Create a safe draft.",
    "success_criteria": "No external action.", "allowed_tools": "Local only.", "approval_actions": "Human approval required."
}
SPEC = {key: "present" for key in spec_generator.REQUIRED_SPEC_FIELDS}


class SpecGeneratorTests(unittest.TestCase):
    @patch("spec_generator.call_qwen", return_value=SPEC)
    @patch("spec_generator.record")
    def test_creates_approval_gated_draft(self, _record, _qwen):
        result = spec_generator.generate(REQUIREMENT)
        self.assertEqual(result["status"], "HUMAN_SPEC_APPROVAL_REQUIRED")
        self.assertIn("no_code", result["scope"])
        self.assertEqual(set(result["specification"]), spec_generator.REQUIRED_SPEC_FIELDS)

    @patch("spec_generator.call_qwen", return_value=SPEC)
    @patch("spec_generator.record")
    def test_records_review_feedback_used(self, _record, _qwen):
        result = spec_generator.generate(REQUIREMENT, {"claude": {"decision": "REVISE"}, "codex": {"decision": "REVISE"}})
        self.assertEqual(result["review_feedback_used"], ["claude", "codex"])

    @patch("spec_generator.call_qwen")
    @patch("spec_generator.record")
    def test_blocks_sensitive_requirement_before_qwen(self, _record, qwen):
        result = spec_generator.generate({**REQUIREMENT, "business_problem": "Contact person@example.com"})
        self.assertEqual(result["status"], "BLOCKED")
        qwen.assert_not_called()


if __name__ == "__main__":
    unittest.main()
