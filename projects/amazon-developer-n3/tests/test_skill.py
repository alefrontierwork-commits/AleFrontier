import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import skill  # noqa: E402

TODAY = "2026-10-19"
PLAN = skill.load_json(skill.PLAN_PATH)
REQUESTS = sorted((ROOT / "fixtures" / "requests").glob("*.json"))


def run(name: str) -> dict:
    event = json.loads((ROOT / "fixtures" / "requests" / name).read_text(encoding="utf-8"))
    return skill.handle(event, PLAN, TODAY)


def speech(resp: dict) -> str:
    return resp["response"]["outputSpeech"]["text"]


def test_at_least_five_synthetic_requests():
    assert len(REQUESTS) >= 5


def test_interaction_model_valid():
    assert skill.validate_model(skill.load_json(skill.MODEL_PATH)) == []


def test_model_validator_catches_missing_builtin_and_duplicates():
    bad = {"interactionModel": {"languageModel": {"invocationName": "x", "intents": [
        {"name": "A", "samples": ["a", "b", "c"]},
        {"name": "B", "samples": ["a", "d", "e"]},
    ]}}}
    errors = skill.validate_model(bad)
    assert any("AMAZON.HelpIntent" in e for e in errors)
    assert any("발화 중복" in e for e in errors)


@pytest.mark.parametrize("path", REQUESTS, ids=lambda p: p.stem)
def test_every_fixture_yields_schema_valid_response(path):
    event = json.loads(path.read_text(encoding="utf-8"))
    assert skill.validate_response(skill.handle(event, PLAN, TODAY)) == []


def test_today_plan_reads_max_three_and_counts_rest():
    text = speech(run("02_today_plan.json"))
    assert "4개" in text and "샘플 작업 A 검수" in text and "샘플 테스트 실행" in text
    assert "샘플 회고 메모" not in text and "나머지 1개" in text
    assert "다음 날 샘플 작업" not in text


def test_empty_day():
    event = json.loads((ROOT / "fixtures/requests/02_today_plan.json").read_text(encoding="utf-8"))
    assert "없어요" in speech(skill.handle(event, PLAN, "2026-12-31"))


def test_stop_ends_session_and_help_keeps_it():
    assert run("04_stop.json")["response"]["shouldEndSession"] is True
    assert run("03_help.json")["response"]["shouldEndSession"] is False


def test_unknown_and_fallback_give_help():
    for name in ("05_fallback.json", "06_unknown_intent.json"):
        assert "이해하지 못했어요" in speech(run(name))


def test_malformed_request_is_rejected_safely():
    resp = run("08_malformed_no_request.json")
    assert resp["response"]["shouldEndSession"] is True
    assert "올바르지" in speech(resp)


def test_response_validator_flags_missing_reprompt():
    bad = {"version": "1.0", "response": {"outputSpeech": {"type": "PlainText", "text": "x"}, "shouldEndSession": False}}
    assert "세션 유지 응답에 reprompt 없음" in skill.validate_response(bad)


def test_no_network_or_aws_imports():
    src = (ROOT / "skill.py").read_text(encoding="utf-8")
    for banned in ("import boto3", "import requests", "urllib.request", "import socket"):
        assert banned not in src
