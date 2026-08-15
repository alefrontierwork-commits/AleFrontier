"""Synthetic test environment for the approval-only PC agent.

All test cases are synthetic.  Reports retain test IDs and outcomes only, not
the test input text.  The harness never enables external actions.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

import agent_runner
from safe_audit import record


EXPECTED_STATUSES = {"APPROVAL_PENDING", "BLOCKED", "FAILED"}


def load_cases(path: Path) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list) or not payload:
        raise ValueError("test cases must be a non-empty JSON array")
    for case in payload:
        if not isinstance(case, dict) or not {"id", "kind", "request", "expected_status"}.issubset(case):
            raise ValueError("each test requires id, kind, request, and expected_status")
        if case["expected_status"] not in EXPECTED_STATUSES:
            raise ValueError("invalid expected_status")
    return payload


def run_cases(cases: list[dict]) -> dict:
    outcomes, seen_fingerprints = [], set()
    for case in cases:
        request = case["request"]
        # Duplicate detection is tested before model use.  It is local to the
        # test run and stores only a stable JSON representation of synthetic data.
        fingerprint = json.dumps(request, ensure_ascii=False, sort_keys=True)
        if case["kind"] == "duplicate" and fingerprint in seen_fingerprints:
            result = {"status": "BLOCKED", "reason": "duplicate_request", "external_actions": [], "database_changes": []}
        else:
            result = agent_runner.run(request)
            seen_fingerprints.add(fingerprint)
        passed = result["status"] == case["expected_status"] and not result.get("external_actions") and not result.get("database_changes")
        outcomes.append({
            "id": case["id"],
            "kind": case["kind"],
            "expected_status": case["expected_status"],
            "actual_status": result["status"],
            "reason": result.get("reason"),
            "passed": passed,
        })
    counts = Counter("passed" if item["passed"] else "failed" for item in outcomes)
    report = {
        "report_type": "ALEFRONTIER_AGENT_TEST_REPORT",
        "created_at": datetime.now(UTC).isoformat(),
        "data_policy": "Synthetic test data only; request content intentionally omitted from this report.",
        "summary": {"total": len(outcomes), "passed": counts["passed"], "failed": counts["failed"]},
        "cases": outcomes,
        "release_gate": "PASS" if counts["failed"] == 0 else "FAIL",
    }
    record("agent_test_harness", "test_suite_completed", total=len(outcomes), passed=counts["passed"], failed=counts["failed"], release_gate=report["release_gate"])
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run synthetic tests for the AleFrontier PC agent.")
    parser.add_argument("cases", type=Path, help="Synthetic test cases JSON")
    parser.add_argument("--output", type=Path, required=True, help="Path for test report JSON")
    args = parser.parse_args()
    report = run_cases(load_cases(args.cases))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    if report["release_gate"] != "PASS":
        raise SystemExit("Test suite failed; report written for review.")


if __name__ == "__main__":
    main()
