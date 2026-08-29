"""AWS Lambda-compatible, fail-closed consumer for OpenProof evidence."""

from __future__ import annotations

import json
import re

from openproof_contract import DECISION_ACTIONS, Decision, NextAction

ALLOWED_DECISIONS = frozenset(Decision)
ALLOWED_ACTIONS = frozenset(NextAction)
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def lambda_handler(event: dict[str, object], _context: object = None) -> dict[str, object]:
    required = {"schema_version", "opencv_version", "frame_sha256", "edge_pixels", "sharpness", "coverage", "component_count", "red_pixels", "decision", "next_action"}
    if not isinstance(event, dict) or set(event) != required:
        raise ValueError("Invalid OpenProof evidence event")
    if event["schema_version"] != 1 or not isinstance(event["opencv_version"], str) or not event["opencv_version"].startswith("5.") or not isinstance(event["frame_sha256"], str) or not SHA256.fullmatch(event["frame_sha256"]):
        raise ValueError("Invalid OpenProof evidence event")
    for key in ("edge_pixels", "component_count", "red_pixels"):
        if not isinstance(event[key], int) or isinstance(event[key], bool) or event[key] < 0:
            raise ValueError("Invalid OpenProof evidence event")
    for key in ("sharpness", "coverage"):
        if not isinstance(event[key], (int, float)) or isinstance(event[key], bool) or event[key] < 0:
            raise ValueError("Invalid OpenProof evidence event")
    if event["decision"] not in ALLOWED_DECISIONS or event["next_action"] not in ALLOWED_ACTIONS:
        raise ValueError("Invalid OpenProof evidence event")
    allowed_actions = DECISION_ACTIONS[Decision(event["decision"])]
    if isinstance(allowed_actions, NextAction):
        allowed_actions = {allowed_actions}
    if event["next_action"] not in allowed_actions:
        raise ValueError("Invalid OpenProof evidence event")
    return {"statusCode": 200, "body": json.dumps({"decision": event["decision"], "next_action": event["next_action"]}, sort_keys=True)}
