"""Prepare and validate a safe Claude/Codex review packet for a spec draft.

The tool does not invoke Claude or make implementation decisions. It gives the
human a structured, redactable handoff, then validates written reviews before
they can be used in the Qwen improvement loop or a Codex implementation review.
"""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

from learning_agent import exclusion_reason
from safe_audit import record


REQUIRED_CLAUDE_FIELDS = {"overall_opinion", "scope_and_customer_clarity", "safety_and_risk", "required_changes", "test_scenarios", "decision"}
ALLOWED_DECISIONS = {"APPROVE_WITH_NOTES", "REVISE", "BLOCK"}


def load_json(path: Path) -> dict:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("JSON root must be an object")
    return payload


def prepare_packet(spec: dict) -> dict:
    if spec.get("report_type") != "ALEFRONTIER_TECHNICAL_SPEC_DRAFT":
        raise ValueError("input must be a technical spec draft")
    return {
        "packet_type": "ALEFRONTIER_CLAUDE_REVIEW_PACKET",
        "created_at": datetime.now(UTC).isoformat(),
        "data_policy": "Do not include customer names, personal data, credentials, internal addresses, contracts, or security-sensitive details.",
        "spec_draft": spec.get("specification", {}),
        "claude_review_template": {
            "overall_opinion": "",
            "scope_and_customer_clarity": "",
            "safety_and_risk": "",
            "required_changes": "",
            "test_scenarios": "",
            "decision": "REVISE"
        },
        "next_step": "Paste Claude's completed review into the template, validate it, then request Codex implementation/security/test review.",
    }


def validate_claude_review(review: dict) -> dict:
    if not isinstance(review, dict) or not REQUIRED_CLAUDE_FIELDS.issubset(review):
        raise ValueError("Claude review is missing required fields")
    if review.get("decision") not in ALLOWED_DECISIONS:
        raise ValueError("invalid Claude decision")
    if any(not isinstance(review[key], str) or not review[key].strip() for key in REQUIRED_CLAUDE_FIELDS):
        raise ValueError("Claude review fields must be non-empty strings")
    reason = exclusion_reason(review)
    if reason:
        raise PermissionError(f"Claude review blocked by data policy: {reason}")
    return {key: review[key] for key in REQUIRED_CLAUDE_FIELDS}


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare or validate a technical-spec review packet.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    prepare = subparsers.add_parser("prepare")
    prepare.add_argument("--spec", type=Path, required=True)
    prepare.add_argument("--output", type=Path, required=True)
    validate = subparsers.add_parser("validate-claude")
    validate.add_argument("--review", type=Path, required=True)
    validate.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            result = prepare_packet(load_json(args.spec))
            event = "packet_prepared"
        else:
            if not args.review.is_file():
                raise SystemExit(
                    f"Claude review file not found: {args.review}. Create it from .\\data\\claude-review.example.json "
                    "after Claude has completed the review template."
                )
            result = {"review_type": "ALEFRONTIER_VALIDATED_CLAUDE_REVIEW", "created_at": datetime.now(UTC).isoformat(), "review": validate_claude_review(load_json(args.review))}
            event = "claude_review_validated"
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        record("review_packet", event)
    except PermissionError as exc:
        raise SystemExit(f"Review blocked safely: {str(exc).split(': ')[-1]}") from exc


if __name__ == "__main__":
    main()
