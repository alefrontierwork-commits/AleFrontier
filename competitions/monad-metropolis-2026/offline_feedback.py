"""Prepare an unsigned local review record; never send data to a chain."""
import hashlib
import json


def prepare_feedback(evidence, decision):
    if decision not in ("approve", "reject"):
        raise ValueError("An explicit human approve/reject decision is required")
    if not isinstance(evidence, dict) or set(evidence) != {"event_id", "rule", "synthetic"}:
        raise ValueError("Only event_id, rule and synthetic are permitted")
    if evidence["synthetic"] is not True:
        raise ValueError("Only synthetic events are supported")
    if not isinstance(evidence["event_id"], str) or not evidence["event_id"].startswith("SYNTH-"):
        raise ValueError("Expected a SYNTH- event ID")
    if evidence["rule"] not in ("NEGATIVE_COMPLETED_QUANTITY", "MISSING_ORDER_ID"):
        raise ValueError("Unsupported rule")
    digest = hashlib.sha256(json.dumps(evidence, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {"mode": "LOCAL_UNSIGNED_DRAFT", "evidence_sha256": digest,
            "human_decision": decision, "value": 100 if decision == "approve" else 0}
