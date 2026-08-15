import unittest

import review_packet


class ReviewPacketTests(unittest.TestCase):
    def test_prepare_packet_has_redactable_template(self):
        packet = review_packet.prepare_packet({"report_type": "ALEFRONTIER_TECHNICAL_SPEC_DRAFT", "specification": {"purpose": "draft"}})
        self.assertEqual(packet["claude_review_template"]["decision"], "REVISE")

    def test_sensitive_review_is_blocked(self):
        review = {key: "ok" for key in review_packet.REQUIRED_CLAUDE_FIELDS}
        review["decision"] = "REVISE"
        review["overall_opinion"] = "Email person@example.com"
        with self.assertRaises(PermissionError):
            review_packet.validate_claude_review(review)


if __name__ == "__main__":
    unittest.main()
