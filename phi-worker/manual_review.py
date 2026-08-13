"""Manual Codex/Claude review exchange for subscription-only accounts."""
import argparse
import json
from pathlib import Path

from laptop_agent import DATA_FILE, _read
from review_pipeline import ReviewCase, Status, load_review_case, sanitize, save_phi_learning_case, save_review_case


def start_case(record_id, data_file=DATA_FILE, case_file=None):
    record = next((item for item in _read(Path(data_file)) if item.get("id") == record_id), None)
    if not record:
        raise KeyError(record_id)
    case_id = f"review-{record_id}"
    case = load_review_case(case_id, case_file)
    if case:
        return case
    result = record.get("result", {})
    case = ReviewCase(case_id, {"work_id": record_id, "source": record.get("source")}, {
        "task": record.get("task"),
        "analysis_status": result.get("analysis_status"),
        "recommendation": result.get("recommendation", {}),
    })
    save_review_case(case, case_file)
    return case


def export_packet(case, reviewer, output_dir):
    reviewer = reviewer.upper()
    if reviewer == "CODEX" and case.status != Status.PHI_ANALYZED:
        raise RuntimeError("Codex packet requires PHI_ANALYZED")
    if reviewer == "CLAUDE" and case.status != Status.RESULTS_INTEGRATED:
        raise RuntimeError("Claude packet requires RESULTS_INTEGRATED")
    if reviewer == "CLAUDE_FINAL" and case.status != Status.USER_APPROVED:
        raise RuntimeError("Final Claude packet requires USER_APPROVED")
    data = case.phi_result if reviewer == "CODEX" else case.integrated_result
    if reviewer == "CLAUDE_FINAL": data = {"integrated_result": case.integrated_result, "claude_review": case.claude_review, "user_approval": case.user_approval}
    payload = {"case_id": case.case_id, "reviewer": reviewer, "data": sanitize(data)}
    payload["response_schema"] = {"status": "REVIEWED", "findings": [{"severity": "LOW|MEDIUM|HIGH|CRITICAL", "description": "string"}], "improvements": ["string"]}
    target = Path(output_dir) / f"{case.case_id}-{reviewer.lower()}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return target


def apply_review(case, reviewer, review):
    reviewer = reviewer.upper()
    if reviewer == "CODEX":
        case.add_codex_review(review)
        if case.status == Status.CODEX_REVIEWED:
            case.integrate({"phi_result": case.phi_result, "codex_findings": review.get("findings", []), "improvements": review.get("improvements", [])})
    elif reviewer == "CLAUDE":
        case.add_claude_review(review)
    elif reviewer == "CLAUDE_FINAL":
        case.verify_with_claude(review)
    else:
        raise ValueError("reviewer must be CODEX, CLAUDE, or CLAUDE_FINAL")
    return case


def main():
    parser = argparse.ArgumentParser(description="Manual subscription review workflow")
    parser.add_argument("action", choices=("start", "export", "apply", "approve", "learn", "status"))
    parser.add_argument("case_id")
    parser.add_argument("--reviewer", choices=("codex", "claude", "claude_final"))
    parser.add_argument("--file", type=Path)
    parser.add_argument("--record")
    parser.add_argument("--cases", type=Path, default=Path.home() / "AleFrontier" / "review_cases.json")
    parser.add_argument("--packets", type=Path, default=Path.home() / "AleFrontier" / "review_packets")
    args = parser.parse_args()
    case = start_case(args.record, case_file=str(args.cases)) if args.action == "start" else load_review_case(args.case_id, str(args.cases))
    if not case:
        raise KeyError(args.case_id)
    if args.action == "export":
        if not args.reviewer: raise ValueError("--reviewer is required")
        output = export_packet(case, args.reviewer, args.packets)
        print(output)
        return
    if args.action == "apply":
        if not args.reviewer or not args.file: raise ValueError("--reviewer and --file are required")
        apply_review(case, args.reviewer, json.loads(args.file.read_text(encoding="utf-8-sig")))
    elif args.action == "approve":
        case.approve(True, "user approved")
    elif args.action == "learn":
        case.sanitize_for_phi(); case.mark_phi_learning_ready(); save_phi_learning_case(case)
    save_review_case(case, str(args.cases))
    print(json.dumps({"case_id": case.case_id, "status": case.status.value}, ensure_ascii=False))


if __name__ == "__main__":
    main()
