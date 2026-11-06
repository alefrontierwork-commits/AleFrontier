import unittest
from offline_feedback import prepare_feedback


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.event = {"event_id": "SYNTH-001", "rule": "NEGATIVE_COMPLETED_QUANTITY", "synthetic": True}

    def test_decisions_and_hash(self):
        approved = prepare_feedback(self.event, "approve")
        rejected = prepare_feedback(dict(reversed(list(self.event.items()))), "reject")
        self.assertEqual(approved["value"], 100)
        self.assertEqual(rejected["value"], 0)
        self.assertEqual(approved["evidence_sha256"], rejected["evidence_sha256"])
        changed = prepare_feedback(dict(self.event, event_id="SYNTH-002"), "approve")
        self.assertNotEqual(changed["evidence_sha256"], approved["evidence_sha256"])
        self.assertEqual(approved["mode"], "LOCAL_UNSIGNED_DRAFT")

    def test_rejects_unapproved_or_extra_data(self):
        for decision in (None, "pending", "auto"):
            with self.assertRaises(ValueError):
                prepare_feedback(self.event, decision)
        for event in (dict(self.event, customer="sample"), dict(self.event, synthetic=False), {}, None):
            with self.assertRaises(ValueError):
                prepare_feedback(event, "approve")


if __name__ == "__main__":
    unittest.main()
