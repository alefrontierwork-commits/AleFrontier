"""Read-only Upwork-style job intake and recommendation scoring."""
from dataclasses import asdict, dataclass
from typing import Any
from urllib.parse import urlparse


BLOCKED_ACTIONS = frozenset({"apply", "submit_proposal", "send_message", "contract", "payment"})


@dataclass(frozen=True)
class Job:
    job_id: str
    platform: str
    title: str
    description: str
    budget: float | None = None
    deadline_days: int | None = None
    skills: tuple[str, ...] = ()
    client_rating: float | None = None


def assert_allowed(action: str) -> None:
    if action in BLOCKED_ACTIONS:
        raise PermissionError(f"External job action blocked: {action}")


def ingest_job(payload: dict[str, Any]) -> dict[str, Any]:
    required = ("job_id", "title", "description")
    if any(not isinstance(payload.get(field), str) or not payload[field].strip() for field in required):
        raise ValueError("job_id, title, and description are required")
    job = Job(
        job_id=payload["job_id"], platform=str(payload.get("platform", "Upwork")),
        title=payload["title"], description=payload["description"],
        budget=payload.get("budget"), deadline_days=payload.get("deadline_days"),
        skills=tuple(payload.get("skills", ()) or ()), client_rating=payload.get("client_rating"),
    )
    return asdict(job)


def ingest_user_submission(text: str, url: str | None = None) -> dict[str, Any]:
    """Create a reviewable job from user-provided text; never fetches the URL."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("user-provided job text is required")
    if url:
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.netloc.lower() not in {"www.upwork.com", "upwork.com"}:
            raise ValueError("only an HTTPS Upwork URL is accepted")
    return {
        "source": "USER_PROVIDED",
        "source_url": url,
        "fetch_performed": False,
        "status": "READY_FOR_ANALYSIS",
        "text": text.strip(),
        "requires_human_approval": True,
    }


def score_job(job: dict[str, Any], known_skills: set[str] | None = None) -> dict[str, Any]:
    known = {skill.lower() for skill in (known_skills or {"python", "ai", "automation", "llm", "rag", "api"})}
    skills = {str(skill).lower() for skill in job.get("skills", ())}
    fit = min(5, len(skills & known))
    budget = job.get("budget")
    budget_score = 5 if isinstance(budget, (int, float)) and budget >= 1500 else 3 if budget else 0
    days = job.get("deadline_days")
    schedule_score = 5 if isinstance(days, int) and days >= 7 else 2 if days else 0
    client_score = 2 if isinstance(job.get("client_rating"), (int, float)) and job["client_rating"] >= 4.5 else 0
    risk = 0
    if not budget: risk += 2
    if isinstance(days, int) and days < 3: risk += 2
    total = fit + budget_score + schedule_score + client_score - risk
    return {
        "job_id": job["job_id"], "platform": job["platform"], "title": job["title"],
        "score": total, "recommendation": "RECOMMEND" if total >= 10 else "REVIEW" if total >= 6 else "SKIP",
        "reasons": {"skill_fit": fit, "budget_fit": budget_score, "schedule_fit": schedule_score, "client_signal": client_score},
        "risks": ["예산 미확인"] if not budget else [],
        "next_action": "업무 범위와 예산을 검토한 뒤 지원 여부를 사람이 결정하세요.",
        "requires_human_approval": True,
    }


def phi_input(job: dict[str, Any]) -> str:
    return f"Platform: {job['platform']}\nTitle: {job['title']}\nDescription:\n{job['description']}\nSkills: {', '.join(job.get('skills', ())) }"


def demo() -> None:
    job = ingest_job({"job_id": "upwork-001", "title": "AI workflow automation", "description": "Build a Python LLM workflow.", "budget": 2500, "deadline_days": 14, "skills": ["Python", "LLM"]})
    result = score_job(job)
    assert result["recommendation"] == "RECOMMEND"
    assert "AI workflow automation" in phi_input(job)
    try:
        assert_allowed("apply")
    except PermissionError:
        pass
    else:
        raise AssertionError("apply must remain blocked")


if __name__ == "__main__":
    demo()
