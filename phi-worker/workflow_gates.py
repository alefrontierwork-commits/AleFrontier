"""Workflow gate definitions for the Qwen-first AleFrontier delivery process.

This records and validates the required order of work. It does not call any
model, alter a customer system, or approve deployment. Model reviews are
attached as safe JSON artefacts by a human operator.
"""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path

from safe_audit import record


STAGES = {
    "requirements": {
        "qwen": "Requirements, questions, and specification draft; self-check and revision.",
        "technical_review": "Codex: feasibility, security, and test review.",
        "qwen_revision": "Qwen: version-2 specification incorporating Codex feedback.",
        "quality_review": "Claude: problem fit, scope, risk, and omission review of version 2.",
        "human": "Human: scope, budget, and authority approval.",
    },
    "design": {
        "qwen": "Workflow, input/output, rules, and exception draft; self-check and revision.",
        "technical_review": "Codex: architecture, permissions, data, and audit-log review.",
        "qwen_revision": "Qwen: version-2 design incorporating Codex feedback.",
        "quality_review": "Claude: workflow clarity and autonomy-level review of version 2.",
        "human": "Human: autonomy and risk approval.",
    },
    "development": {
        "qwen": "Code, prompt, and test draft; self-test and revision.",
        "technical_review": "Codex: code, security, and regression-test review.",
        "qwen_revision": "Qwen: version-2 code plan or patch incorporating Codex feedback.",
        "quality_review": "Claude: requirements-to-result consistency review of version 2.",
        "human": "Human: implementation approval.",
    },
    "testing": {
        "qwen": "Synthetic test cases, execution, summary, and self-fix.",
        "technical_review": "Codex: failure analysis, regression, and security review.",
        "qwen_revision": "Qwen: version-2 test plan and results incorporating Codex feedback.",
        "quality_review": "Claude: missing exception and risk-scenario review of version 2.",
        "human": "Human: release-gate approval.",
    },
    "operations": {
        "qwen": "Safe-log analysis and ten improvement candidates.",
        "technical_review": "Codex: implementation impact, performance, and rollback review.",
        "qwen_revision": "Qwen: version-2 improvements incorporating Codex feedback.",
        "quality_review": "Claude: customer impact, priority, and safety review of version 2.",
        "human": "Human: improvement approval.",
    },
    "delivery": {
        "qwen": "Manual, FAQ, report, and delivery-package draft.",
        "technical_review": "Opus 5: customer explanation, limitations, and document-quality review.",
        "qwen_revision": "Qwen: version-2 delivery package incorporating Opus 5 feedback.",
        "quality_review": "GPT-5.6 Sol: smoke, security, and handover review of version 2.",
        "human": "Human: customer delivery and deployment approval.",
    },
}
REQUIRED_GATES = ("qwen", "technical_review", "qwen_revision", "quality_review", "human")


def create_packet(stage: str) -> dict:
    if stage not in STAGES:
        raise ValueError(f"unknown stage: {stage}")
    return {
        "packet_type": "ALEFRONTIER_QWEN_FIRST_WORKFLOW_GATE",
        "created_at": datetime.now(UTC).isoformat(),
        "stage": stage,
        "status": "QWEN_WORK_PENDING",
        "gates": [{"id": gate, "owner": STAGES[stage][gate].split(":", 1)[0], "instruction": STAGES[stage][gate], "status": "PENDING", "evidence": None} for gate in REQUIRED_GATES],
        "rule": "No implementation, deployment, external action, or customer-data use is authorized by this packet.",
    }


def validate_packet(packet: dict) -> dict:
    if not isinstance(packet, dict) or packet.get("stage") not in STAGES or not isinstance(packet.get("gates"), list):
        raise ValueError("invalid workflow packet")
    gate_map = {gate.get("id"): gate for gate in packet["gates"] if isinstance(gate, dict)}
    missing = [gate for gate in REQUIRED_GATES if gate not in gate_map]
    out_of_order = []
    for index, gate in enumerate(REQUIRED_GATES):
        current = gate_map.get(gate, {})
        if current.get("status") == "COMPLETE" and any(gate_map[prior].get("status") != "COMPLETE" for prior in REQUIRED_GATES[:index]):
            out_of_order.append(gate)
    final = gate_map.get("human", {}).get("status") == "COMPLETE" and not missing and not out_of_order
    return {"valid": not missing and not out_of_order, "ready_for_next_stage": final, "missing_gates": missing, "out_of_order_gates": out_of_order}


def main() -> None:
    parser = argparse.ArgumentParser(description="Create or validate a Qwen-first workflow-gate packet.")
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create")
    create.add_argument("stage", choices=sorted(STAGES))
    create.add_argument("--output", type=Path, required=True)
    validate = sub.add_parser("validate")
    validate.add_argument("packet", type=Path)
    args = parser.parse_args()
    if args.command == "create":
        result = create_packet(args.stage)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        record("workflow_gates", "packet_created", stage=args.stage)
    else:
        result = validate_packet(json.loads(args.packet.read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
