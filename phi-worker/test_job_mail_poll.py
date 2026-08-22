import json

import job_mail_poll
import laptop_agent

SAMPLE_BODY = (
    "AI Automation Specialist\n"
    "Posted 2 hours ago\n"
    "Budget: $2,000 Fixed-price\n"
    "Build an LLM based automation pipeline.\n"
    "Skills: Python, LLM\n"
    "https://www.upwork.com/jobs/~021111111111111111\n"
)


def test_poll_scores_and_registers_new_job(tmp_path, monkeypatch):
    payload = {"emails": [{"id": "m1", "from_": "jobs-noreply@upwork.com", "subject": "New job", "body": SAMPLE_BODY}]}
    output = tmp_path / "out.json"
    state = tmp_path / "seen.json"
    monkeypatch.setenv("ALEFRONTIER_AUDIT_FILE", str(tmp_path / "audit.jsonl"))
    monkeypatch.setattr(laptop_agent, "DATA_FILE", tmp_path / "records.json")
    result = job_mail_poll.process_payload(payload, output, state)
    assert result["processed"] == 1
    assert result["registered"] == 1
    saved = json.loads(output.read_text(encoding="utf-8"))
    assert saved[0]["score"]["recommendation"] == "REVIEW"
    assert saved[0]["score"]["requires_human_approval"] is True
    records = json.loads((tmp_path / "records.json").read_text(encoding="utf-8"))
    assert records[0]["result"]["recommendation"]["recommendation"] == "REVIEW"
    assert records[0]["source"] == "UPWORK_JOB_ALERT_READONLY"


def test_poll_ignores_non_upwork_senders(tmp_path, monkeypatch):
    payload = {"emails": [{"id": "m2", "from_": "someone@example.com", "subject": "Not a job", "body": SAMPLE_BODY}]}
    monkeypatch.setenv("ALEFRONTIER_AUDIT_FILE", str(tmp_path / "audit.jsonl"))
    monkeypatch.setattr(laptop_agent, "DATA_FILE", tmp_path / "records.json")
    result = job_mail_poll.process_payload(payload, tmp_path / "out.json", tmp_path / "seen.json")
    assert result["processed"] == 0
    assert result["registered"] == 0


def test_poll_deduplicates_by_job_id(tmp_path, monkeypatch):
    payload = {"emails": [{"id": "m3", "from_": "jobs-noreply@upwork.com", "subject": "New job", "body": SAMPLE_BODY}]}
    monkeypatch.setenv("ALEFRONTIER_AUDIT_FILE", str(tmp_path / "audit.jsonl"))
    monkeypatch.setattr(laptop_agent, "DATA_FILE", tmp_path / "records.json")
    state = tmp_path / "seen.json"
    job_mail_poll.process_payload(payload, tmp_path / "out1.json", state)
    second = job_mail_poll.process_payload(payload, tmp_path / "out2.json", state)
    assert second["processed"] == 0
    assert second["registered"] == 0
