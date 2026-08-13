from audit_log import write_event


def test_audit_log_excludes_content(tmp_path):
    path = tmp_path / "audit.jsonl"
    write_event("phi_analysis", "FAILED", "r1", "TIMEOUT", str(path))
    text = path.read_text(encoding="utf-8")
    assert "FAILED" in text and "TIMEOUT" in text
    assert "prompt" not in text and "body" not in text
