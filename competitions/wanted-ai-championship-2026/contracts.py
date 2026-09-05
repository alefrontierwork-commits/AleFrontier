"""Versioned, aggregate-only contracts for the SchemaLens AI boundary.

These validators are deliberately provider-independent.  They define the
only payload shape a future serverless adapter may accept or return; no order
rows or customer identifiers are valid contract fields.
"""

from __future__ import annotations

from typing import Any, Mapping


SCHEMA_VERSION = 1
PURPOSES = frozenset({"sales_dashboard", "inventory", "settlement_review"})
DECISIONS = frozenset({"READY", "REVIEW", "BLOCK"})
RISK_FLAGS = frozenset(
    {
        "MISSING_REQUIRED_FIELD",
        "DUPLICATE_ORDER_ID",
        "CANCELLATION_POLICY_REQUIRED",
        "DATE_POLICY_REQUIRED",
        "QUANTITY_POLICY_REQUIRED",
        "PRICE_POLICY_REQUIRED",
    }
)
QUESTION_BY_FLAG = {
    "CANCELLATION_POLICY_REQUIRED": ("cancelled_status", "How should cancelled orders affect KPIs?"),
    "DATE_POLICY_REQUIRED": ("date_format", "Which date format should this import require?"),
    "QUANTITY_POLICY_REQUIRED": ("nonpositive_quantity", "How should non-positive quantities be treated?"),
    "PRICE_POLICY_REQUIRED": ("nonpositive_price", "How should non-positive prices be treated?"),
    "DUPLICATE_ORDER_ID": ("duplicate_order_id", "What is the authoritative rule for duplicate OrderIDs?"),
    "MISSING_REQUIRED_FIELD": ("missing_required_field", "Should records missing required fields be rejected?"),
}
DIAGNOSTIC_KEYS = frozenset(
    {
        "schema_version",
        "row_count",
        "missing_required",
        "duplicate_order_ids",
        "cancelled_orders",
        "mixed_date_formats",
        "nonpositive_quantities",
        "nonpositive_prices",
        "decision",
        "risk_flags",
    }
)


def _fail(message: str) -> None:
    raise ValueError(message)


def _mapping(value: Any, label: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        _fail(f"{label} must be an object")
    return value


def _require_exact_keys(value: Mapping[str, Any], keys: frozenset[str], label: str) -> None:
    if set(value) != keys:
        _fail(f"{label} fields must be exactly {sorted(keys)}")


def validate_diagnostic(value: Any) -> dict[str, Any]:
    diagnostic = _mapping(value, "diagnostic")
    _require_exact_keys(diagnostic, DIAGNOSTIC_KEYS, "diagnostic")
    if diagnostic["schema_version"] != SCHEMA_VERSION:
        _fail("unsupported diagnostic schema_version")
    for key in DIAGNOSTIC_KEYS - {"schema_version", "decision", "risk_flags"}:
        if not isinstance(diagnostic[key], int) or diagnostic[key] < 0:
            _fail(f"diagnostic.{key} must be a non-negative integer")
    if diagnostic["row_count"] < 1:
        _fail("diagnostic.row_count must be at least 1")
    if diagnostic["decision"] not in DECISIONS:
        _fail("diagnostic.decision is invalid")
    flags = diagnostic["risk_flags"]
    if not isinstance(flags, list) or len(flags) != len(set(flags)) or not set(flags) <= RISK_FLAGS:
        _fail("diagnostic.risk_flags is invalid")
    return dict(diagnostic)


def validate_agent_input(value: Any) -> dict[str, Any]:
    payload = _mapping(value, "agent input")
    _require_exact_keys(payload, frozenset({"schema_version", "purpose", "columns", "diagnostic", "instruction"}), "agent input")
    if payload["schema_version"] != SCHEMA_VERSION or payload["purpose"] not in PURPOSES:
        _fail("agent input version or purpose is invalid")
    columns = payload["columns"]
    if not isinstance(columns, list) or not columns or not all(isinstance(column, str) and column.strip() for column in columns):
        _fail("agent input columns must be non-empty strings")
    if not isinstance(payload["instruction"], str) or not payload["instruction"].strip():
        _fail("agent input instruction is required")
    return {**payload, "diagnostic": validate_diagnostic(payload["diagnostic"])}


def derive_policy_questions(agent_input: Any) -> dict[str, Any]:
    payload = validate_agent_input(agent_input)
    questions = [
        {"id": question_id, "prompt": prompt, "risk_flag": flag}
        for flag, (question_id, prompt) in QUESTION_BY_FLAG.items()
        if flag in payload["diagnostic"]["risk_flags"]
    ]
    return {"schema_version": SCHEMA_VERSION, "questions": questions}


def validate_policy_questions(value: Any) -> dict[str, Any]:
    response = _mapping(value, "policy questions")
    _require_exact_keys(response, frozenset({"schema_version", "questions"}), "policy questions")
    if response["schema_version"] != SCHEMA_VERSION or not isinstance(response["questions"], list):
        _fail("policy questions schema is invalid")
    ids = set()
    for question in response["questions"]:
        question = _mapping(question, "policy question")
        _require_exact_keys(question, frozenset({"id", "prompt", "risk_flag"}), "policy question")
        if question["risk_flag"] not in QUESTION_BY_FLAG or question["id"] != QUESTION_BY_FLAG[question["risk_flag"]][0]:
            _fail("policy question id or risk_flag is invalid")
        if not isinstance(question["prompt"], str) or not question["prompt"].strip() or question["id"] in ids:
            _fail("policy question prompt or id is invalid")
        ids.add(question["id"])
    return {"schema_version": SCHEMA_VERSION, "questions": [dict(question) for question in response["questions"]]}


def validate_policy_answers(value: Any, questions: Any) -> dict[str, str]:
    validated_questions = validate_policy_questions(questions)["questions"]
    answers = _mapping(value, "policy answers")
    expected = {question["id"] for question in validated_questions}
    if set(answers) != expected:
        _fail("policy answer ids must exactly match the requested questions")
    if not all(isinstance(answer, str) and answer.strip() for answer in answers.values()):
        _fail("policy answers must be non-empty strings")
    return dict(answers)


def build_order_import_contract(agent_input: Any, questions: Any, answers: Any) -> dict[str, Any]:
    payload = validate_agent_input(agent_input)
    validated_questions = validate_policy_questions(questions)
    validated_answers = validate_policy_answers(answers, validated_questions)
    unresolved = [question["risk_flag"] for question in validated_questions["questions"] if validated_answers[question["id"]] == "UNKNOWN"]
    contract = {
        "schema_version": SCHEMA_VERSION,
        "purpose": payload["purpose"],
        "decision": "REVIEW" if unresolved else payload["diagnostic"]["decision"],
        "required_fields": ["OrderID", "OrderDate", "Status", "Quantity", "UnitPrice"],
        "policy_answers": validated_answers,
        "unknown_risk_flags": unresolved,
        "evidence": {"diagnostic_decision": payload["diagnostic"]["decision"], "raw_rows_transmitted": False},
    }
    return validate_order_import_contract(contract)


def validate_order_import_contract(value: Any) -> dict[str, Any]:
    contract = _mapping(value, "order-import contract")
    expected = frozenset({"schema_version", "purpose", "decision", "required_fields", "policy_answers", "unknown_risk_flags", "evidence"})
    _require_exact_keys(contract, expected, "order-import contract")
    if contract["schema_version"] != SCHEMA_VERSION or contract["purpose"] not in PURPOSES or contract["decision"] not in DECISIONS:
        _fail("order-import contract version, purpose, or decision is invalid")
    if not isinstance(contract["required_fields"], list) or not all(isinstance(field, str) and field for field in contract["required_fields"]):
        _fail("order-import contract required_fields is invalid")
    if not isinstance(contract["policy_answers"], Mapping) or not all(isinstance(answer, str) and answer.strip() for answer in contract["policy_answers"].values()):
        _fail("order-import contract policy_answers is invalid")
    if not isinstance(contract["unknown_risk_flags"], list) or not set(contract["unknown_risk_flags"]) <= RISK_FLAGS:
        _fail("order-import contract unknown_risk_flags is invalid")
    evidence = _mapping(contract["evidence"], "order-import contract evidence")
    _require_exact_keys(evidence, frozenset({"diagnostic_decision", "raw_rows_transmitted"}), "order-import contract evidence")
    if evidence["diagnostic_decision"] not in DECISIONS or evidence["raw_rows_transmitted"] is not False:
        _fail("order-import contract evidence is invalid")
    return {**contract, "policy_answers": dict(contract["policy_answers"]), "evidence": dict(evidence)}
