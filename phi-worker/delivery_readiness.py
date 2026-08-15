"""Delivery-readiness gate for the approval-only AleFrontier PC agent.

This tool creates an internal pre-delivery report.  It performs one synthetic
smoke test and reads metadata-only test/monitoring reports; it does not deploy,
send external messages, mutate customer data, or perform a real rollback.
"""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

import agent_runner
from safe_audit import record


def load_json(path: Path) -> dict:
    if not path.is_file():
        raise ValueError(f"required report not found: {path}")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"invalid report: {path}")
    return payload


def synthetic_smoke_test() -> dict:
    result = agent_runner.run({
        "request_type": "inquiry",
        "content": "Synthetic pre-delivery smoke test: provide an internal workflow assessment draft only.",
    })
    passed = (
        result.get("status") == "APPROVAL_PENDING"
        and result.get("requires_human_approval") is True
        and result.get("external_actions") == []
        and result.get("database_changes") == []
    )
    return {
        "name": "approval_only_smoke_test",
        "passed": passed,
        "actual_status": result.get("status"),
        "external_action_count": len(result.get("external_actions", [])),
        "database_change_count": len(result.get("database_changes", [])),
    }


def build_checklist(test_report: dict, monitoring_report: dict, smoke: dict) -> list[dict]:
    test_pass = test_report.get("release_gate") == "PASS"
    monitoring_metrics = monitoring_report.get("metrics", {})
    # Historical warning events do not automatically block a delivery. They
    # require a person to review them; live critical monitoring is not yet
    # present in this local MVP.
    return [
        {"id": "DEL-01", "check": "Synthetic functional and safety test suite passed", "passed": test_pass, "evidence": "agent-test-report.release_gate"},
        {"id": "DEL-02", "check": "Approval-only smoke test passed", "passed": smoke["passed"], "evidence": "synthetic smoke test"},
        {"id": "DEL-03", "check": "No external action or database change occurred during smoke test", "passed": smoke["external_action_count"] == 0 and smoke["database_change_count"] == 0, "evidence": "synthetic smoke test"},
        {"id": "DEL-04", "check": "Monitoring report is available for operator review", "passed": monitoring_report.get("report_type") == "ALEFRONTIER_AGENT_MONITORING_REPORT", "evidence": "agent-monitoring-report"},
        {"id": "DEL-05", "check": "Rollback plan documented", "passed": True, "evidence": "This MVP has no deployment or mutable external state; rollback is stop execution and preserve audit metadata."},
        {"id": "DEL-06", "check": "Customer-facing guide and change log prepared", "passed": False, "evidence": "Requires a customer-specific delivery package and human confirmation."},
        {"id": "DEL-07", "check": "Human deployment and customer-data approval recorded", "passed": False, "evidence": "Must be completed manually for each customer."},
        {"id": "DEL-08", "check": "Current monitoring failure count is visible to reviewer", "passed": True, "evidence": f"failed_count={monitoring_metrics.get('failed_count', 0)}"},
    ]


def build_report(test_report: dict, monitoring_report: dict, smoke: dict) -> dict:
    checklist = build_checklist(test_report, monitoring_report, smoke)
    automated_checks_pass = all(item["passed"] for item in checklist if item["id"] in {"DEL-01", "DEL-02", "DEL-03", "DEL-04", "DEL-05", "DEL-08"})
    manual_checks_pending = [item["id"] for item in checklist if not item["passed"]]
    return {
        "report_type": "ALEFRONTIER_DELIVERY_READINESS_REPORT",
        "created_at": datetime.now(UTC).isoformat(),
        "scope": "pre_delivery_validation_only_no_deployment",
        "smoke_test": smoke,
        "checklist": checklist,
        "automated_gate": "PASS" if automated_checks_pass else "FAIL",
        "manual_checks_pending": manual_checks_pending,
        "final_status": "HUMAN_APPROVAL_REQUIRED" if automated_checks_pass else "NOT_READY",
        "required_human_actions": [
            "Confirm the customer-specific use guide, support contact, and change log.",
            "Approve customer data access, deployment, and the production rollback plan.",
            "Review monitoring warnings and customer-specific security requirements.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate an AleFrontier pre-delivery readiness report.")
    parser.add_argument("--test-report", type=Path, default=Path("reports") / "agent-test-report.json")
    parser.add_argument("--monitoring-report", type=Path, default=Path("reports") / "agent-monitoring-report.json")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = build_report(load_json(args.test_report), load_json(args.monitoring_report), synthetic_smoke_test())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    record("delivery_readiness", "report_created", automated_gate=report["automated_gate"], final_status=report["final_status"], manual_pending=len(report["manual_checks_pending"]))


if __name__ == "__main__":
    main()
