import json

from manual_review import apply_review, export_packet, start_case
from review_pipeline import Status


def test_manual_review_packets_are_sanitized_and_follow_order(tmp_path):
    records = tmp_path / "records.json"
    records.write_text(json.dumps([{"id": "work-1", "source": "GMAIL_READONLY", "task": "접촉·상담", "result": {"recommendation": {"next_action": "review", "email": "hidden@example.com"}}}]), encoding="utf-8")
    cases = tmp_path / "cases.json"
    case = start_case("work-1", records, str(cases))
    packet = json.loads(export_packet(case, "codex", tmp_path).read_text(encoding="utf-8"))
    assert "hidden@example.com" not in json.dumps(packet)
    apply_review(case, "codex", {"status": "REVIEWED", "findings": [], "improvements": []})
    assert case.status is Status.RESULTS_INTEGRATED
    apply_review(case, "claude", {"status": "REVIEWED", "findings": []})
    case.approve(True)
    assert export_packet(case, "claude_final", tmp_path).exists()
    apply_review(case, "claude_final", {"passed": True})
    assert case.status is Status.CLAUDE_VERIFIED
