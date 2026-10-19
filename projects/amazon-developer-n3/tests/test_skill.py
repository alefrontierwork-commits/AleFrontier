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


# D06: session state, paging, interaction log

def chain(intents: list[str], today: str = TODAY) -> list[dict]:
    """Run a multi-turn session, feeding sessionAttributes back like Alexa does."""
    attrs: dict | None = None
    out = []
    for i, name in enumerate(intents):
        request = {"type": "LaunchRequest"} if name == "Launch" else {"type": "IntentRequest", "intent": {"name": name}}
        request["requestId"] = f"synthetic-chain-{i}"
        event = {"version": "1.0", "session": {"new": i == 0, "sessionId": "s"}, "request": request}
        if attrs is not None:
            event["session"]["attributes"] = attrs
        resp = skill.handle(event, PLAN, today)
        assert skill.validate_response(resp) == []
        attrs = resp.get("sessionAttributes")
        out.append(resp)
    return out


def test_next_reads_remaining_item_after_today_plan():
    _, today, nxt = chain(["Launch", "GetTodayPlanIntent", "GetNextItemsIntent"])
    assert today["sessionAttributes"]["offset"] == 3
    assert "샘플 회고 메모" in speech(nxt) and "남았어요" not in speech(nxt)
    assert nxt["sessionAttributes"]["offset"] == 4


def test_next_after_everything_read_says_nothing_left():
    *_, last = chain(["GetTodayPlanIntent", "GetNextItemsIntent", "GetNextItemsIntent"])
    assert "더 읽어 드릴 할 일이 없어요" in speech(last)


def test_next_without_state_asks_for_today_first():
    assert "먼저 오늘 할 일" in speech(run("10_next_without_state.json"))


def test_stale_state_from_other_day_is_ignored():
    event = json.loads((ROOT / "fixtures/requests/09_next_items.json").read_text(encoding="utf-8"))
    assert "먼저 오늘 할 일" in speech(skill.handle(event, PLAN, "2026-10-20"))


def test_history_is_recorded_and_capped():
    resps = chain(["Launch"] + ["AMAZON.HelpIntent"] * 12)
    history = resps[-1]["sessionAttributes"]["history"]
    assert len(history) == skill.MAX_HISTORY and history[-1] == "AMAZON.HelpIntent"
    assert chain(["Launch", "GetTodayPlanIntent"])[-1]["sessionAttributes"]["history"] == ["LaunchRequest", "GetTodayPlanIntent"]


def test_stop_drops_session_attributes():
    assert "sessionAttributes" not in chain(["GetTodayPlanIntent", "AMAZON.StopIntent"])[-1]


def test_corrupt_session_attributes_do_not_crash():
    event = json.loads((ROOT / "fixtures/requests/09_next_items.json").read_text(encoding="utf-8"))
    event["session"]["attributes"] = {"date": TODAY, "offset": "three", "history": "not-a-list"}
    resp = skill.handle(event, PLAN, TODAY)
    assert skill.validate_response(resp) == [] and "먼저 오늘 할 일" in speech(resp)


def test_interaction_log_keeps_metadata_only(tmp_path):
    log = tmp_path / "interactions.jsonl"
    for path in REQUESTS:
        event = json.loads(path.read_text(encoding="utf-8"))
        skill.append_log(log, event, skill.handle(event, PLAN, TODAY))
    entries = skill.read_log(log)
    assert len(entries) == len(REQUESTS)
    assert all(set(e) == set(skill.LOG_FIELDS) for e in entries)
    raw = log.read_text(encoding="utf-8")
    assert "샘플 작업" not in raw and "outputSpeech" not in raw and "sessionId" not in raw
    assert any(e["type"] == "MALFORMED" for e in entries)


def test_response_validator_flags_attributes_on_end():
    bad = {"version": "1.0", "sessionAttributes": {"x": 1},
           "response": {"outputSpeech": {"type": "PlainText", "text": "x"}, "shouldEndSession": True}}
    assert "종료 응답에 sessionAttributes가 남아 있음" in skill.validate_response(bad)
