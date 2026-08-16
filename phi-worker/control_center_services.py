"""통합 관제실에서 사용하는 외주·메일 분석 서비스."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from gmail_sync import process_gmail_payload
from job_agent_gui import phi_job_analysis
from job_recommendation import ingest_job, ingest_user_submission, score_job


def analyze_job_submission(payload: dict[str, Any]) -> dict[str, Any]:
    title = str(payload.get("title", "")).strip()
    description = str(payload.get("description", "")).strip()
    source = ingest_user_submission(description, str(payload.get("url", "")).strip() or None)
    job = ingest_job({
        "job_id": "user-submitted", "platform": "Upwork", "title": title,
        "description": description, "budget": payload.get("budget"),
        "deadline_days": payload.get("deadline_days"), "skills": payload.get("skills", []),
        "client_rating": payload.get("client_rating"),
    })
    score = score_job(job)
    phi = phi_job_analysis(job)
    return {
        "kind": "JOB", "title": title, "description": description,
        "source": source, "score": score, "analysis": phi,
        "human_approval_required": True,
    }


def analyze_gmail_export(source: Path | str) -> list[dict[str, Any]]:
    path = Path(source)
    payload = json.loads(path.read_text(encoding="utf-8-sig"))
    return process_gmail_payload(payload, os.getenv("ROUTER_API_TOKEN"))


def analysis_to_work_draft(result: dict[str, Any]) -> dict[str, Any]:
    if result.get("kind") == "JOB":
        score = result.get("score", {})
        recommendation = score.get("recommendation", "REVIEW")
        description = result.get("description", "")
        return {
            "title": result.get("title") or "외주 일감 검토",
            "description": f"추천 상태: {recommendation}\n{description}".strip(),
            "work_type": "AI_ANALYSIS", "priority": "HIGH" if score.get("score", 0) >= 10 else "MEDIUM",
        }
    mail = result.get("mail", {})
    recommendation = result.get("recommendation", {})
    return {
        "title": recommendation.get("title") or mail.get("subject") or "메일 문의 검토",
        "description": recommendation.get("next_action") or "메일 문의 내용을 확인하세요.",
        "work_type": "AI_ANALYSIS", "priority": "HIGH" if recommendation.get("urgency") in {"high", "urgent"} else "MEDIUM",
    }
