import json

import control_center_services as services


def test_job_analysis_can_become_work_draft(monkeypatch):
    monkeypatch.setattr(services, "phi_job_analysis", lambda _job: {"status": "RULE_ONLY"})
    result = services.analyze_job_submission({
        "title": "자동화 구축", "description": "Python 자동화가 필요합니다.",
        "budget": 2000, "deadline_days": 10, "skills": ["Python", "AI"],
    })
    draft = services.analysis_to_work_draft(result)
    assert result["kind"] == "JOB"
    assert draft["title"] == "자동화 구축"
    assert draft["work_type"] == "AI_ANALYSIS"


def test_gmail_export_accepts_utf8_bom(tmp_path, monkeypatch):
    source = tmp_path / "mail.json"
    source.write_bytes(b"\xef\xbb\xbf" + json.dumps({"emails": []}).encode())
    monkeypatch.setattr(services, "process_gmail_payload", lambda payload, _token: payload["emails"])
    assert services.analyze_gmail_export(source) == []
