"""PC-side continuous-improvement agent for AleFrontier.

This program is deliberately an *analysis-only* Qwen worker.  It accepts
sanitized operational observations, excludes records that may contain private,
secret, legally sensitive, or unsafe material, and asks local Qwen for exactly
ten improvement candidates.  It never trains a model, changes production
configuration, calls external services, or deploys code.

Candidates must pass the Claude, Codex, and human approval gates recorded in
the generated report before they can become implementation work.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from urllib.request import Request, urlopen

from safe_audit import record


QWEN_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/generate")
QWEN_MODEL = os.getenv("QWEN_MODEL", "qwen3:8b")

# Conservative block-list.  A matched observation is excluded in full rather
# than masked and retained: this is a learning-candidate gate, not a redactor.
EXCLUSION_PATTERNS = {
    "personal_data": [
        r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b",  # email
        r"\b01[0-9][- ]?\d{3,4}[- ]?\d{4}\b",  # Korean mobile number
        r"\b\d{6}[- ]?[1-4]\d{6}\b",  # Korean resident-registration format
        r"\b\d{3}[- ]?\d{2,3}[- ]?\d{4}\b",  # common phone format
    ],
    "security_or_secret": [
        r"\b(api[_ -]?key|password|passwd|secret|token|bearer|private key|ssh key)\b",
        r"\b(sk|pk)_[A-Za-z0-9_-]{16,}\b",
        r"-----BEGIN [A-Z ]+PRIVATE KEY-----",
    ],
    "legal_or_sensitive": [
        r"\b(lawsuit|litigation|investigation|disciplinary|criminal record|medical record)\b",
        r"\b(소송|수사|징계|범죄|의료정보|건강정보|주민등록)\b",
    ],
    "unsafe_or_illegal": [
        r"\b(hack|phishing|malware|fraud|bypass security|exploit)\b",
        r"\b(해킹|피싱|악성코드|사기|보안 우회)\b",
    ],
}


def exclusion_reason(observation: dict) -> str | None:
    """Return a category when an observation must not enter learning."""
    text = json.dumps(observation, ensure_ascii=False).lower()
    for category, patterns in EXCLUSION_PATTERNS.items():
        if any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns):
            return category
    return None


def load_safe_observations(path: Path) -> tuple[list[dict], Counter]:
    """Read JSONL observations and retain only safe, schema-limited fields."""
    safe, excluded = [], Counter()
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            excluded["invalid_json"] += 1
            continue
        if not isinstance(item, dict):
            excluded["invalid_shape"] += 1
            continue
        reason = exclusion_reason(item)
        if reason:
            excluded[reason] += 1
            continue
        # Do not pass arbitrary operational payloads to the model.  Only these
        # aggregate, non-identifying fields are eligible for improvement work.
        allowed = {key: item[key] for key in ("event_type", "component", "outcome", "error_category", "duration_ms", "occurred_on") if key in item}
        if not allowed or "event_type" not in allowed:
            excluded["missing_safe_schema"] += 1
            continue
        safe.append(allowed)
    return safe, excluded


def aggregate_observations(observations: list[dict]) -> dict:
    return {
        "total_observations": len(observations),
        "event_types": dict(Counter(item["event_type"] for item in observations)),
        "error_categories": dict(Counter(item.get("error_category", "none") for item in observations)),
        "outcomes": dict(Counter(item.get("outcome", "unknown") for item in observations)),
    }


def load_safe_reviews(path: Path) -> tuple[list[dict], Counter]:
    """Read Claude/Codex opinions while applying the same strict data gate."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError("Review file must be a JSON array") from exc
    if not isinstance(payload, list):
        raise ValueError("Review file must be a JSON array")
    safe, excluded = [], Counter()
    allowed_keys = {"candidate_id", "claude_opinion", "codex_opinion", "required_changes", "test_notes", "status"}
    for item in payload:
        if not isinstance(item, dict):
            excluded["invalid_shape"] += 1
            continue
        reason = exclusion_reason(item)
        if reason:
            excluded[reason] += 1
            continue
        safe_item = {key: value for key, value in item.items() if key in allowed_keys and isinstance(value, str)}
        if not safe_item.get("candidate_id"):
            excluded["missing_safe_schema"] += 1
            continue
        safe.append(safe_item)
    return safe, excluded


def request_candidates(summary: dict, review_feedback: list[dict] | None = None) -> list[dict]:
    """Ask local Qwen for candidates.  The output is proposal-only JSON."""
    prompt = """You are AleFrontier's internal improvement analyst. The input is
an aggregate of already-sanitized operational metadata. Produce exactly ten
distinct improvement PROPOSALS. Do not propose model training, data collection,
external messages, deployment, permission changes, or security bypasses.
Return JSON only: {\"candidates\":[{\"id\":\"v01\",\"title\":string,
\"problem\":string,\"change\":string,\"expected_effect\":string,
\"risk\":string,\"test\":string}]}.
INPUT:\n""" + json.dumps({"observations": summary, "approved_review_feedback": review_feedback or []}, ensure_ascii=False)
    required = {"id", "title", "problem", "change", "expected_effect", "risk", "test"}
    last_problem = "no_response"
    for attempt in range(1, 4):
        retry_instruction = "" if attempt == 1 else "\nYour previous response was incomplete. Include all seven required fields for all ten candidates."
        payload = {
            "model": QWEN_MODEL,
            "prompt": prompt + retry_instruction,
            "stream": False,
            "format": {"type": "object"},
            "think": False,
            "options": {"temperature": 0.2},
        }
        request = Request(QWEN_URL, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
        with urlopen(request, timeout=120) as response:
            result = json.loads(json.loads(response.read().decode("utf-8"))["response"])
        candidates = result.get("candidates") if isinstance(result, dict) else None
        if not isinstance(candidates, list):
            last_problem = "missing_candidates_array"
            continue
        complete = [item for item in candidates if isinstance(item, dict) and required.issubset(item) and all(isinstance(item[key], str) and item[key].strip() for key in required)]
        if len(complete) >= 10:
            # IDs are normalized here so downstream review can rely on a
            # stable ten-version naming convention even if Qwen varies them.
            return [{**item, "id": f"v{index:02d}"} for index, item in enumerate(complete[:10], start=1)]
        last_problem = f"only_{len(complete)}_complete_candidates"
    raise ValueError(f"Qwen candidate format remained incomplete after 3 attempts: {last_problem}")


def build_report(summary: dict, excluded: Counter, candidates: list[dict], review_feedback: list[dict] | None = None) -> dict:
    return {
        "report_type": "ALEFRONTIER_IMPROVEMENT_CANDIDATES",
        "created_at": datetime.now(UTC).isoformat(),
        "scope": "analysis_only_no_training_no_deployment",
        "data_policy": "Only schema-limited observations without detected personal, secret, legally sensitive, or unsafe content were used.",
        "observation_summary": summary,
        "excluded_counts": dict(excluded),
        "review_feedback_used": len(review_feedback or []),
        "candidates": [
            {
                **candidate,
                "status": "CLAUDE_REVIEW_PENDING",
                "claude_review": None,
                "codex_review": None,
                "human_approval": None,
            }
            for candidate in candidates
        ],
        "next_gate": "Claude records an opinion, risks, and required clarifications for each of all ten candidates; Codex then assesses implementation, security, and tests for each candidate; a human approves any implementation or deployment.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate safe Qwen improvement candidates from sanitized JSONL observations.")
    parser.add_argument("input", type=Path, help="JSONL input containing operational observations")
    parser.add_argument("--output", type=Path, required=True, help="Path for the proposal report JSON")
    parser.add_argument("--reviews", type=Path, help="Optional sanitized Claude/Codex opinion JSON for the next Qwen revision")
    args = parser.parse_args()
    if not args.input.is_file():
        raise SystemExit(
            f"Input file not found: {args.input}. Start with .\\data\\safe_observations.example.jsonl "
            "or create a JSONL file containing only approved, non-identifying operational metadata."
        )
    observations, excluded = load_safe_observations(args.input)
    if not observations:
        raise SystemExit("No safe observations available; no model request was made.")
    summary = aggregate_observations(observations)
    reviews = []
    if args.reviews:
        if not args.reviews.is_file():
            raise SystemExit(f"Review file not found: {args.reviews}")
        reviews, review_excluded = load_safe_reviews(args.reviews)
        excluded.update({f"review_{key}": value for key, value in review_excluded.items()})
    report = build_report(summary, excluded, request_candidates(summary, reviews), reviews)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    record("learning_agent", "proposal_report_created", safe_observations=len(observations), excluded=sum(excluded.values()), candidate_count=10)


if __name__ == "__main__":
    main()
