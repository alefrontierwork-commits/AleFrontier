import json
from pathlib import Path

import pytest

import daily_qa_runner


def sample_row():
    return {
        "id": "AF26-003",
        "date": "2026-09-10",
        "team": "기술팀",
        "title": "출시 전 기술 잔여 항목 정리",
        "minutes": {"deqa": 120, "main": 75, "support": 15, "qa": 15, "report": 15, "total": 240},
        "deqa_url": "https://app.notion.com/p/example",
    }


def test_select_day_requires_one_match():
    row = sample_row()
    assert daily_qa_runner.select_day([row], "2026-09-10")["id"] == "AF26-003"
    with pytest.raises(ValueError, match="found 0"):
        daily_qa_runner.select_day([row], "2026-09-11")


def test_validate_day_rejects_bad_minutes_and_non_notion_url():
    row = sample_row()
    row["minutes"]["total"] = 10
    row["deqa_url"] = "https://example.test/notion"
    errors = daily_qa_runner.validate_day(row)
    assert any("minutes.total" in error for error in errors)
    assert "deqa_url is not a Notion page URL" in errors


def test_build_report_is_offline_and_uses_schedule_profile(tmp_path: Path):
    schedule = tmp_path / "schedule.json"
    schedule.write_text(json.dumps([sample_row()], ensure_ascii=False), encoding="utf-8")
    report = daily_qa_runner.build_report(tmp_path, schedule, "2026-09-10", "schedule", False)
    assert report["verdict"] == "PASS"
    assert report["mode"] == "OFFLINE_NOTION_SNAPSHOT"
    assert report["external_actions"] == 0
    assert report["notion_write_actions"] == 0
    assert report["checks"] == []
