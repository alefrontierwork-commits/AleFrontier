import pytest

from review_pipeline import ReviewCase, Status, request_claude_review, request_codex_review, save_phi_learning_case


def test_pipeline_requires_exact_order():
    case = ReviewCase("case-1", {"stage": "시장 탐색"}, {"summary": "draft"})
    case.add_codex_review({"status": "REVIEWED", "passed": True, "findings": []})
    case.integrate({"summary": "improved"})
    case.add_claude_review({"passed": True})
    case.approve(True, "approved")
    case.verify_with_claude({"passed": True})
    case.sanitize_for_phi()
    learning = case.mark_phi_learning_ready()
    assert case.status is Status.PHI_LEARNING_READY
    assert learning == {"summary": "improved"}


def test_cannot_skip_user_approval_or_final_verification():
    case = ReviewCase("case-2", {}, {})
    case.add_codex_review({"status": "REVIEWED", "passed": True, "findings": []})
    case.integrate({"email": "person@example.com"})
    case.add_claude_review({"passed": True})
    with pytest.raises(RuntimeError):
        case.sanitize_for_phi()
    case.approve(True)
    with pytest.raises(RuntimeError):
        case.sanitize_for_phi()


def test_failed_final_verification_blocks_learning():
    case = ReviewCase("case-3", {}, {})
    case.add_codex_review({"status": "REVIEWED", "findings": []})
    case.integrate({"contact": "010-1234-5678"})
    case.add_claude_review({})
    case.approve(True)
    case.verify_with_claude({"passed": False})
    assert case.status is Status.NEEDS_REVISION


def test_sanitization_removes_sensitive_fields_and_values():
    case = ReviewCase("case-4", {}, {})
    case.add_codex_review({"status": "REVIEWED", "findings": []})
    case.integrate({"email": "person@example.com", "note": "call 010-1234-5678"})
    case.add_claude_review({})
    case.approve(True)
    case.verify_with_claude({"passed": True})
    case.sanitize_for_phi()
    assert case.learning_data == {"note": "call [PHONE]"}


def test_codex_review_requires_explicit_gateway(monkeypatch):
    monkeypatch.delenv("CODEX_REVIEW_URL", raising=False)
    case = ReviewCase("case-5", {}, {"summary": "draft"})
    result = request_codex_review(case)
    assert result["status"] == "CODEX_REVIEW_PENDING"


def test_high_codex_finding_blocks_pipeline():
    case = ReviewCase("case-6", {}, {"summary": "draft"})
    case.add_codex_review({"status": "REVIEWED", "findings": [{"severity": "HIGH", "description": "risk"}]})
    assert case.status is Status.CODEX_BLOCKED
    with pytest.raises(RuntimeError):
        case.integrate({"summary": "should not pass"})


def test_claude_review_requires_integrated_result():
    case = ReviewCase("case-7", {}, {"summary": "draft"})
    result = request_claude_review(case)
    assert result["status"] == "CLAUDE_REVIEW_BLOCKED"


def test_phi_learning_case_is_saved_only_after_all_gates(tmp_path):
    case = ReviewCase("case-8", {}, {"summary": "draft"})
    case.add_codex_review({"status": "REVIEWED", "findings": []})
    case.integrate({"summary": "final"})
    case.add_claude_review({"status": "REVIEWED"})
    case.approve(True)
    case.verify_with_claude({"passed": True})
    case.sanitize_for_phi(); case.mark_phi_learning_ready()
    path = save_phi_learning_case(case, str(tmp_path / "learning.jsonl"))
    assert "learning.jsonl" in path
    assert "case-8" in (tmp_path / "learning.jsonl").read_text(encoding="utf-8")
