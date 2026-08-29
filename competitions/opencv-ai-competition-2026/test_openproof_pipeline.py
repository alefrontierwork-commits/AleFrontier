import json
import unittest

import cv2
import numpy as np

from openproof_contract import Decision, NextAction
from openproof_lambda import lambda_handler
from openproof_pipeline import SCENARIO_EXPECTATIONS, analyze_frame, baseline_b0, evaluate_suite, synthetic_frame


class OpenProofPipelineTests(unittest.TestCase):
    def test_70_case_suite_locks_decision_action_and_lambda_contract(self):
        records = evaluate_suite()
        self.assertEqual(cv2.__version__, "5.0.0")
        self.assertEqual(len(records), 70)
        for record in records:
            self.assertEqual(record["openproof"]["decision"], record["expected_decision"])
            self.assertEqual(record["openproof"]["next_action"], record["expected_next_action"])
            self.assertEqual(lambda_handler(record["openproof"])["statusCode"], 200)
        self.assertEqual({record["scenario"] for record in records}, set(SCENARIO_EXPECTATIONS))

    def test_b0_accepts_cases_that_openproof_sends_to_reobservation_or_review(self):
        records = evaluate_suite()
        baseline_misses = [record for record in records if record["baseline_b0"] == Decision.EVIDENCE_SUFFICIENT and record["openproof"]["decision"] != Decision.EVIDENCE_SUFFICIENT]
        self.assertEqual(len(baseline_misses), 50)

    def test_lambda_accepts_only_complete_typed_evidence(self):
        evidence = analyze_frame(synthetic_frame())
        response = lambda_handler(evidence.__dict__)
        self.assertEqual(json.loads(response["body"])["next_action"], "HUMAN_REVIEW")
        for bad_event in ({}, {**evidence.__dict__, "decision": "UNKNOWN"}, {**evidence.__dict__, "edge_pixels": "286"}, {**evidence.__dict__, "decision": Decision.EVIDENCE_SUFFICIENT, "next_action": NextAction.REMOVE_OBSTACLE_AND_REOBSERVE}):
            with self.assertRaises(ValueError):
                lambda_handler(bad_event)

    def test_invalid_frame_is_rejected(self):
        with self.assertRaises(ValueError):
            analyze_frame(np.zeros((32, 32), dtype=np.uint8))
        with self.assertRaises(ValueError):
            analyze_frame(cv2.cvtColor(synthetic_frame("S-07"), cv2.COLOR_BGR2GRAY))

    def test_b0_is_single_edge_count_rule(self):
        self.assertEqual(baseline_b0(synthetic_frame("S-02")), Decision.REOBSERVE)


if __name__ == "__main__":
    unittest.main()
