"""Offline request-contract prototype; not an authenticated Alexa endpoint."""
import json
import sys

PLAN = ("Review the synthetic order sample", "Check the draft delivery package")


def read_state(event):
    session = event.get("session", {})
    if not isinstance(session, dict):
        raise ValueError("Expected session object")
    raw = session.get("attributes", {})
    if not isinstance(raw, dict) or set(raw) - {"completed", "completion_requests"}:
        raise ValueError("Unexpected session attributes")
    completed = raw.get("completed", [])
    requests = raw.get("completion_requests", [])
    if not isinstance(completed, list) or completed not in ([], [0], [0, 1]) or any(type(i) is not int for i in completed):
        raise ValueError("Invalid completion history")
    if not isinstance(requests, list) or len(requests) != len(completed) or any(not isinstance(i, str) or not i.strip() or len(i) > 256 for i in requests) or len(set(requests)) != len(requests):
        raise ValueError("Invalid completion request history")
    return {"completed": completed.copy(), "completion_requests": requests.copy()}


def handle(event):
    if not isinstance(event, dict) or event.get("version") != "1.0":
        raise ValueError("Expected a version 1.0 request object")
    request = event.get("request")
    if not isinstance(request, dict) or not isinstance(request.get("type"), str):
        raise ValueError("Expected request.type")
    kind = request["type"]
    if kind == "SessionEndedRequest":
        return {"version": "1.0", "response": {}}
    state = read_state(event)
    end = False
    if kind == "LaunchRequest":
        speech = "Welcome to the synthetic plan demo. Ask for today's plan."
    elif kind == "IntentRequest":
        intent = request.get("intent")
        if not isinstance(intent, dict) or not isinstance(intent.get("name"), str):
            raise ValueError("Expected intent.name")
        name = intent["name"]
        if name == "GetTodayPlanIntent":
            pending = [task for i, task in enumerate(PLAN) if i not in state["completed"]]
            speech = "Synthetic plan: " + ". ".join(pending) + "." if pending else "All synthetic tasks are complete."
        elif name == "CompleteNextTaskIntent":
            request_id = request.get("requestId")
            if not isinstance(request_id, str) or not request_id.strip() or len(request_id) > 256:
                raise ValueError("Completion requires a bounded requestId")
            if request_id in state["completion_requests"]:
                speech = "This completion request was already recorded."
            elif len(state["completed"]) == len(PLAN):
                speech = "All synthetic tasks are already complete."
            else:
                index = len(state["completed"])
                state["completed"].append(index)
                state["completion_requests"].append(request_id)
                speech = "Demo completion recorded: " + PLAN[index] + "."
        elif name == "GetHistoryIntent":
            speech = "Synthetic completion history: " + ". ".join(PLAN[i] for i in state["completed"]) + "." if state["completed"] else "No synthetic completions recorded."
        elif name == "AMAZON.HelpIntent":
            speech = "Say today's plan to hear two synthetic tasks, complete next task, history, or stop to finish."
        elif name in ("AMAZON.StopIntent", "AMAZON.CancelIntent"):
            speech, end = "Goodbye.", True
        else:
            speech = "I did not understand. Ask for today's plan or say help."
    else:
        raise ValueError("Unsupported request type")
    response = {"outputSpeech": {"type": "PlainText", "text": speech}, "shouldEndSession": end}
    if not end:
        response["reprompt"] = {"outputSpeech": {"type": "PlainText", "text": "Say today's plan, complete next task, history, help, or stop."}}
    return {"version": "1.0", "sessionAttributes": state, "response": response}


if __name__ == "__main__":
    try:
        print(json.dumps(handle(json.load(sys.stdin)), ensure_ascii=False))
    except (ValueError, TypeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
