"""Synthetic model-input preparation only; no generated/model results."""
CASES = (
    {"id": "SYNTH-A", "quantity": -2, "status": "Completed", "expected": "REVIEW"},
    {"id": "SYNTH-B", "quantity": -1, "status": "Returned", "expected": "NO_RULE_FLAG"},
    {"id": "SYNTH-C", "quantity": 2, "status": "Completed", "expected": "NO_RULE_FLAG"},
)


def prepare(case):
    if not isinstance(case, dict) or set(case) != {"id", "quantity", "status", "expected"}:
        raise ValueError("Unexpected fields")
    if type(case["quantity"]) is not int or case["status"] not in ("Completed", "Returned"):
        raise ValueError("Invalid synthetic quantity or status")
    if not isinstance(case["id"], str) or not case["id"].startswith("SYNTH-"):
        raise ValueError("Synthetic ID required")
    flag = "REVIEW" if case["quantity"] < 0 and case["status"] == "Completed" else "NO_RULE_FLAG"
    if case["expected"] != flag:
        raise ValueError("Fixture expectation disagrees with the baseline rule")
    return {"case_id": case["id"], "baseline": flag, "model_response": None,
            "human_rating": None, "status": "MODEL_NOT_RUN",
            "prompt": f"Quantity={case['quantity']}; Status={case['status']}. Explain possible inconsistencies and suggest source checks. Do not modify data or invent context."}
