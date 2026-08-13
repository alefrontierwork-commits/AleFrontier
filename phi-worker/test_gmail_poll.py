import json

import gmail_poll
import laptop_agent


def test_poll_writes_only_recommendations_and_seen_state(tmp_path, monkeypatch):
    source = tmp_path / "export.json"
    source.write_text(json.dumps({"emails": [{"id": "m1", "from_": "a@example.com", "subject": "문의", "body": "도움이 필요합니다."}]}), encoding="utf-8")
    output = tmp_path / "recommendations.json"
    state = tmp_path / "seen.json"
    monkeypatch.setenv("ALEFRONTIER_AUDIT_FILE", str(tmp_path / "audit.jsonl"))
    monkeypatch.setattr(laptop_agent, "DATA_FILE", tmp_path / "records.json")
    monkeypatch.setattr("sys.argv", ["gmail_poll.py", str(source), "--output", str(output), "--state", str(state)])
    gmail_poll.main()
    result = json.loads(output.read_text(encoding="utf-8"))
    assert len(result) == 1
    assert state.exists()
    assert len(json.loads((tmp_path / "records.json").read_text(encoding="utf-8"))) == 1


def test_poll_accepts_power_shell_utf8_bom_export(tmp_path, monkeypatch):
    source = tmp_path / "export.json"
    source.write_bytes(b'\xef\xbb\xbf' + json.dumps({"emails": []}).encode())
    monkeypatch.setenv("ALEFRONTIER_AUDIT_FILE", str(tmp_path / "audit.jsonl"))
    monkeypatch.setattr("sys.argv", ["gmail_poll.py", str(source), "--output", str(tmp_path / "result.json"), "--state", str(tmp_path / "seen.json")])
    gmail_poll.main()
