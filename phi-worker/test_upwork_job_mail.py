from upwork_job_mail import extract_jobs_from_email, is_job_alert_sender

SAMPLE_BODY = """New jobs matching your saved search

AI Workflow Automation Specialist Needed
Posted 3 hours ago
Budget: $500 - $1,000 Fixed-price
We need someone to build a Python automation pipeline that connects several APIs and produces a report.
Skills: Python, Automation, API Integration
https://www.upwork.com/jobs/~021847293847293847

Simple Logo Design
Posted 1 day ago
Budget: $50 Fixed-price
Looking for a quick logo.
Skills: Illustrator
https://www.upwork.com/jobs/~021938472938472938
"""


def test_upwork_sender_is_recognized():
    assert is_job_alert_sender("Upwork <jobs-noreply@upwork.com>")
    assert not is_job_alert_sender("someone@example.com")


def test_extracts_multiple_jobs_from_one_alert_email():
    jobs = extract_jobs_from_email({"message_id": "m1", "subject": "New jobs", "body": SAMPLE_BODY})
    assert len(jobs) == 2
    first = jobs[0]
    assert first["job_id"] == "021847293847293847"
    assert first["title"] == "AI Workflow Automation Specialist Needed"
    assert first["budget"] == 1000.0
    assert "Python" in first["skills"]
    assert first["source_url"].endswith("021847293847293847")
    assert first["source_message_id"] == "m1"
    assert jobs[1]["title"] == "Simple Logo Design"


def test_falls_back_to_subject_when_title_missing():
    body = "Posted just now\nBudget: $200\nhttps://www.upwork.com/jobs/~021000000000000000\n"
    jobs = extract_jobs_from_email({"message_id": "m2", "subject": "Job alert: Data entry", "body": body})
    assert jobs[0]["title"] == "Job alert: Data entry"


def test_no_urls_means_no_jobs():
    assert extract_jobs_from_email({"message_id": "m3", "subject": "x", "body": "no job links here"}) == []


def test_never_fetches_any_url():
    import upwork_job_mail
    assert not hasattr(upwork_job_mail, "urlopen")
