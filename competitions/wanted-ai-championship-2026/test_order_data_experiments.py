import unittest

from contracts import build_order_import_contract, derive_policy_questions, validate_agent_input, validate_order_import_contract
from order_data_experiments import EXPECTED_DECISIONS, SCENARIOS, build_agent_input, evaluate_matrix, generate_orders, profile_orders


class OrderDataExperimentTests(unittest.TestCase):
    def test_all_controlled_risk_scenarios_have_expected_decisions(self):
        for scenario in SCENARIOS:
            diagnostic = profile_orders(generate_orders(scenario, 100, seed=7))
            self.assertEqual(diagnostic.decision, EXPECTED_DECISIONS[scenario])

    def test_matrix_covers_many_independent_synthetic_cases(self):
        result = evaluate_matrix(rows_per_case=500, variants=20)
        self.assertEqual(result["cases"], len(SCENARIOS) * 20)
        self.assertEqual(result["rows_profiled"], len(SCENARIOS) * 20 * 500)
        self.assertTrue(result["expected_decisions_matched"])

    def test_agent_input_excludes_source_rows_and_identifiers(self):
        diagnostic = profile_orders(generate_orders("combined_risks", 100, seed=8))
        payload = build_agent_input(diagnostic, "sales_dashboard")
        encoded = str(payload)
        self.assertNotIn("ord_", encoded)
        self.assertNotIn("Customer", encoded)
        self.assertEqual(payload["diagnostic"]["decision"], "BLOCK")

    def test_invalid_input_is_rejected(self):
        with self.assertRaises(ValueError):
            generate_orders("unknown", 100, 1)
        with self.assertRaises(ValueError):
            generate_orders("clean", 9, 1)
        with self.assertRaises(ValueError):
            profile_orders([])
        with self.assertRaises(ValueError):
            build_agent_input(profile_orders(generate_orders("clean", 10, 1)), "unknown")

    def test_aggregate_only_questions_and_contract_are_validated(self):
        payload = build_agent_input(profile_orders(generate_orders("combined_risks", 100, 8)), "sales_dashboard")
        questions = derive_policy_questions(payload)
        answers = {question["id"]: "exclude pending business policy" for question in questions["questions"]}
        contract = build_order_import_contract(payload, questions, answers)
        self.assertEqual(validate_order_import_contract(contract)["evidence"]["raw_rows_transmitted"], False)
        self.assertEqual(contract["unknown_risk_flags"], [])

    def test_contract_rejects_raw_rows_unknown_fields_and_missing_answers(self):
        payload = build_agent_input(profile_orders(generate_orders("cancelled_orders", 100, 8)), "inventory")
        questions = derive_policy_questions(payload)
        with self.assertRaises(ValueError):
            validate_agent_input({**payload, "rows": [{"OrderID": "not allowed"}]})
        with self.assertRaises(ValueError):
            build_order_import_contract(payload, questions, {})

    def test_unknown_policy_answer_keeps_the_contract_in_review(self):
        payload = build_agent_input(profile_orders(generate_orders("cancelled_orders", 100, 9)), "sales_dashboard")
        questions = derive_policy_questions(payload)
        answers = {question["id"]: "UNKNOWN" for question in questions["questions"]}
        contract = build_order_import_contract(payload, questions, answers)
        self.assertEqual(contract["decision"], "REVIEW")
        self.assertEqual(contract["unknown_risk_flags"], ["CANCELLATION_POLICY_REQUIRED"])


if __name__ == "__main__":
    unittest.main()
