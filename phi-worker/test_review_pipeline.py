import pytest
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from review_pipeline import ReviewCase, Status, request_claude_review, request_claude_verification, request_codex_review, sanitize, save_phi_learning_case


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


def test_sanitization_preserves_iso_timestamps_while_redacting_phone_numbers():
    value = "processed at 2026-08-14T12:23:21.878535+00:00; call 010-1234-5678"
    assert sanitize(value) == "processed at 2026-08-14T12:23:21.878535+00:00; call [PHONE]"


def test_sanitization_preserves_sha256_evidence_digest():
    digest = "1e9f91c3a94a9252cfba28ae8d9710ad4a60d27048496dc7d6a3f3c1f8ef9ab12"
    assert sanitize(digest) == digest


def test_sanitization_preserves_opaque_hex_path_segment_while_redacting_phone():
    run_id = "319f86f31cb448249901eb68d67fd003"
    value = f"C:/evidence/{run_id}/build.log; call 010-1234-5678"
    assert sanitize(value) == f"C:/evidence/{run_id}/build.log; call [PHONE]"


def test_sanitization_preserves_iso_date_in_product_filename_while_redacting_phone():
    value = "products/ISSUE_AUDIT_2026-09-05.log; call 010-1234-5678"
    assert sanitize(value) == "products/ISSUE_AUDIT_2026-09-05.log; call [PHONE]"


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


def test_configured_review_gateways_round_trip(monkeypatch):
    received = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            size = int(self.headers.get("Content-Length", "0"))
            received.append(json.loads(self.rfile.read(size)))
            response = {"status": "REVIEWED", "findings": []}
            data = json.dumps(response).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, *_args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    monkeypatch.setenv("CODEX_REVIEW_URL", base + "/codex")
    monkeypatch.setenv("CLAUDE_REVIEW_URL", base + "/claude")
    try:
        case = ReviewCase("gateway-case", {"email": "hidden@example.com"}, {"summary": "draft"})
        codex = request_codex_review(case)
        assert codex["status"] == "REVIEWED"
        case.add_codex_review(codex)
        case.integrate({"summary": "integrated", "phone": "010-1234-5678"})
        claude = request_claude_review(case)
        assert claude["status"] == "REVIEWED"
        assert "email" not in received[0]["input"]
        assert "phone" not in received[1]["integrated_result"]
    finally:
        server.shutdown()
        thread.join(timeout=2)


def test_final_claude_verification_requires_user_approval(monkeypatch):
    monkeypatch.delenv("CLAUDE_REVIEW_URL", raising=False)
    case = ReviewCase("final-check", {}, {})
    assert request_claude_verification(case)["status"] == "CLAUDE_VERIFICATION_BLOCKED"


def test_phi_learning_case_is_not_duplicated(tmp_path):
    case = ReviewCase("dedupe-case", {}, {})
    case.add_codex_review({"status": "REVIEWED", "findings": []})
    case.integrate({"summary": "final"})
    case.add_claude_review({"status": "REVIEWED"})
    case.approve(True)
    case.verify_with_claude({"passed": True})
    case.sanitize_for_phi(); case.mark_phi_learning_ready()
    path = str(tmp_path / "learning.jsonl")
    save_phi_learning_case(case, path)
    save_phi_learning_case(case, path)
    assert len((tmp_path / "learning.jsonl").read_text(encoding="utf-8").splitlines()) == 1
