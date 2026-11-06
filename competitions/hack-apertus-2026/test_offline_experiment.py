import unittest
from offline_experiment import CASES, prepare


class ExperimentTests(unittest.TestCase):
    def test_cases_preserve_unknown_model_results(self):
        for case in CASES:
            result = prepare(case)
            self.assertEqual(result["baseline"], case["expected"])
            self.assertIsNone(result["model_response"])
            self.assertIsNone(result["human_rating"])
            self.assertEqual(result["status"], "MODEL_NOT_RUN")
            self.assertIn(str(case["quantity"]), result["prompt"])

    def test_reject_invalid_or_extra_fields(self):
        for case in (dict(CASES[0], contact="synthetic"), dict(CASES[0], quantity=True), dict(CASES[0], expected="NO_RULE_FLAG"), None):
            with self.assertRaises(ValueError):
                prepare(case)


if __name__ == "__main__":
    unittest.main()
