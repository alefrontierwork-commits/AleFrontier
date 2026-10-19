"""N3 local Alexa-style skill prototype.

Handles Alexa-shaped request JSON with synthetic data only. No network, no AWS.
Session state lives in Alexa sessionAttributes; the optional interaction log is a
local JSONL file of request metadata only (no speech text, no user ids).
See docs/amazon-developer-n3-plan.md section 5.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "interaction_model" / "ko-KR.json"
PLAN_PATH = ROOT / "fixtures" / "synthetic_plan.json"

MAX_ITEMS = 3
MAX_HISTORY = 10
REQUIRED_BUILTINS = {"AMAZON.HelpIntent", "AMAZON.StopIntent", "AMAZON.FallbackIntent"}

HELP_TEXT = "오늘 할 일 알려줘라고 말하면 오늘의 작업을 최대 세 개까지 읽어 드려요. 무엇을 도와드릴까요?"
FALLBACK_TEXT = "죄송해요, 이해하지 못했어요. " + HELP_TEXT
STOP_TEXT = "알겠어요. 다음에 또 불러 주세요."


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def build_response(text: str, end_session: bool, reprompt: str | None = None,
                   attributes: dict | None = None) -> dict:
    response: dict = {
        "outputSpeech": {"type": "PlainText", "text": text},
        "shouldEndSession": end_session,
    }
    if reprompt and not end_session:
        response["reprompt"] = {"outputSpeech": {"type": "PlainText", "text": reprompt}}
    envelope: dict = {"version": "1.0", "response": response}
    if attributes is not None and not end_session:
        envelope["sessionAttributes"] = attributes
    return envelope


def today_items(plan: dict, today: str) -> list[str]:
    return [i["title"] for i in plan.get("items", []) if i.get("date") == today]


def today_plan_text(plan: dict, today: str) -> str:
    items = today_items(plan, today)
    if not items:
        return "오늘 등록된 할 일이 없어요. 다른 도움이 필요하신가요?"
    shown = items[:MAX_ITEMS]
    text = f"오늘 할 일은 {len(items)}개예요. " + ", ".join(shown) + "."
    if len(items) > MAX_ITEMS:
        text += f" 나머지 {len(items) - MAX_ITEMS}개는 다음 알려줘라고 말하면 읽어 드려요."
    return text + " 더 필요한 게 있으신가요?"


def next_items_text(plan: dict, today: str, state: dict) -> tuple[str, int | None]:
    """Read the next page after state['offset']. Returns (text, new offset or None)."""
    offset = state.get("offset")
    if state.get("date") != today or not isinstance(offset, int):
        return "먼저 오늘 할 일 알려줘라고 말해 주세요.", None
    items = today_items(plan, today)
    rest = items[offset:offset + MAX_ITEMS]
    if not rest:
        return "더 읽어 드릴 할 일이 없어요. 다른 도움이 필요하신가요?", offset
    new_offset = offset + len(rest)
    text = "다음 할 일은 " + ", ".join(rest) + "."
    if new_offset < len(items):
        text += f" 아직 {len(items) - new_offset}개 남았어요."
    return text + " 더 필요한 게 있으신가요?", new_offset


def session_state(event: dict) -> dict:
    attrs = (event.get("session") or {}).get("attributes")
    return dict(attrs) if isinstance(attrs, dict) else {}


def with_history(state: dict, entry: str) -> dict:
    history = [h for h in state.get("history", []) if isinstance(h, str)]
    state["history"] = (history + [entry])[-MAX_HISTORY:]
    return state


def handle(event: dict, plan: dict, today: str) -> dict:
    """Return an Alexa-style response for a request envelope."""
    request = event.get("request") if isinstance(event, dict) else None
    if not isinstance(request, dict) or "type" not in request:
        return build_response("요청 형식이 올바르지 않아요.", end_session=True)

    rtype = request["type"]
    if rtype == "SessionEndedRequest":
        return {"version": "1.0", "response": {}}

    state = session_state(event)
    name = (request.get("intent") or {}).get("name") if rtype == "IntentRequest" else None
    with_history(state, name or rtype)

    if rtype == "LaunchRequest":
        return build_response("알레프론티어 도우미예요. " + HELP_TEXT, False, HELP_TEXT, state)
    if rtype != "IntentRequest":
        return build_response(FALLBACK_TEXT, False, HELP_TEXT, state)

    if name == "GetTodayPlanIntent":
        state.update(date=today, offset=min(MAX_ITEMS, len(today_items(plan, today))))
        return build_response(today_plan_text(plan, today), False, HELP_TEXT, state)
    if name == "GetNextItemsIntent":
        text, offset = next_items_text(plan, today, state)
        if offset is not None:
            state["offset"] = offset
        return build_response(text, False, HELP_TEXT, state)
    if name == "AMAZON.HelpIntent":
        return build_response(HELP_TEXT, False, HELP_TEXT, state)
    if name in ("AMAZON.StopIntent", "AMAZON.CancelIntent"):
        return build_response(STOP_TEXT, True)
    return build_response(FALLBACK_TEXT, False, HELP_TEXT, state)


LOG_FIELDS = ("requestId", "type", "intent", "shouldEndSession", "historyLength")


def log_entry(event: dict, resp: dict) -> dict:
    """Metadata-only record of one turn. Never stores speech text or user ids."""
    request = event.get("request") if isinstance(event, dict) else None
    request = request if isinstance(request, dict) else {}
    body = resp.get("response") or {}
    return {
        "requestId": request.get("requestId"),
        "type": request.get("type", "MALFORMED"),
        "intent": (request.get("intent") or {}).get("name"),
        "shouldEndSession": body.get("shouldEndSession"),
        "historyLength": len((resp.get("sessionAttributes") or {}).get("history", [])),
    }


def append_log(path: Path, event: dict, resp: dict) -> dict:
    entry = log_entry(event, resp)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def read_log(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def validate_model(model: dict) -> list[str]:
    errors: list[str] = []
    lm = model.get("interactionModel", {}).get("languageModel", {})
    inv = lm.get("invocationName", "")
    if not inv or len(inv.split()) < 1:
        errors.append("invocationName이 비어 있다")
    names = {i.get("name") for i in lm.get("intents", [])}
    for missing in sorted(REQUIRED_BUILTINS - names):
        errors.append(f"필수 내장 intent 누락: {missing}")
    seen: dict[str, str] = {}
    for intent in lm.get("intents", []):
        if intent.get("name", "").startswith("AMAZON."):
            continue
        if len(intent.get("samples", [])) < 3:
            errors.append(f"{intent.get('name')}: 샘플 발화 3개 미만")
        for s in intent.get("samples", []):
            if s in seen and seen[s] != intent["name"]:
                errors.append(f"발화 중복: '{s}' ({seen[s]}, {intent['name']})")
            seen[s] = intent["name"]
    return errors


def validate_response(resp: dict) -> list[str]:
    errors: list[str] = []
    if resp.get("version") != "1.0":
        errors.append("version != 1.0")
    body = resp.get("response")
    if not isinstance(body, dict):
        return errors + ["response 객체 없음"]
    if not body:  # SessionEndedRequest: empty response is allowed
        return errors
    speech = body.get("outputSpeech", {})
    if speech.get("type") != "PlainText" or not speech.get("text"):
        errors.append("outputSpeech.text 없음")
    if not isinstance(body.get("shouldEndSession"), bool):
        errors.append("shouldEndSession이 bool이 아님")
    if body.get("shouldEndSession") is False and "reprompt" not in body:
        errors.append("세션 유지 응답에 reprompt 없음")
    if len(speech.get("text", "")) > 8000:
        errors.append("outputSpeech 8000자 초과")
    attrs = resp.get("sessionAttributes")
    if attrs is not None and not isinstance(attrs, dict):
        errors.append("sessionAttributes가 객체가 아님")
    if body.get("shouldEndSession") is True and attrs is not None:
        errors.append("종료 응답에 sessionAttributes가 남아 있음")
    return errors
