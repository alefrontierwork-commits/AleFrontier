import pytest

from job_recommendation import BLOCKED_ACTIONS, assert_allowed, ingest_job, ingest_user_submission, score_job
from job_agent_gui import mask_sensitive


def test_good_job_is_recommended():
    job = ingest_job({"job_id": "u1", "title": "LLM automation", "description": "Python API", "budget": 2000, "deadline_days": 10, "skills": ["Python", "LLM"]})
    assert score_job(job)["recommendation"] == "RECOMMEND"


@pytest.mark.parametrize("action", sorted(BLOCKED_ACTIONS))
def test_external_actions_are_blocked(action):
    with pytest.raises(PermissionError):
        assert_allowed(action)


def test_user_submission_never_fetches_upwork():
    job = ingest_user_submission("Build an AI workflow", "https://www.upwork.com/jobs/~01abc")
    assert job["source"] == "USER_PROVIDED"
    assert job["fetch_performed"] is False


def test_only_upwork_https_links_are_accepted():
    with pytest.raises(ValueError):
        ingest_user_submission("Build an AI workflow", "http://example.com/job")


def test_sensitive_data_is_masked_before_phi():
    safe = mask_sensitive("담당자: 홍길동, email: person@example.com, phone: 010-1234-5678, api_key=secret")
    assert "person@example.com" not in safe
    assert "010-1234-5678" not in safe
    assert "secret" not in safe


@pytest.mark.parametrize("field", ["job_id", "title", "description"])
def test_missing_required_job_field_is_rejected(field):
    payload = {"job_id": "u1", "title": "LLM automation", "description": "Python API"}
    payload[field] = ""
    with pytest.raises(ValueError):
        ingest_job(payload)


def test_recommendation_has_required_json_fields():
    result = score_job(ingest_job({"job_id": "u1", "title": "LLM automation", "description": "Python API", "budget": 2000, "deadline_days": 10, "skills": ["Python"]}))
    assert {"job_id", "platform", "title", "score", "recommendation", "reasons", "risks", "next_action", "requires_human_approval"} <= result.keys()
