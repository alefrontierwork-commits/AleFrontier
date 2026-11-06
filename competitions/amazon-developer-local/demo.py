"""Run synthetic conversation locally and emit replayable JSON evidence."""
import json
from skill import handle

state = {}
transcript = []
for index, intent in enumerate((None, "GetTodayPlanIntent", "CompleteNextTaskIntent", "GetHistoryIntent", "CompleteNextTaskIntent", "GetTodayPlanIntent", "AMAZON.StopIntent")):
    request = {"type": "IntentRequest" if intent else "LaunchRequest", "requestId": f"SYNTH-{index}"}
    if intent:
        request["intent"] = {"name": intent}
    envelope = {"version": "1.0", "session": {"attributes": state}, "request": request}
    response = handle(envelope)
    transcript.append({"input": envelope, "output": response})
    state = response["sessionAttributes"]
assert state["completed"] == [0, 1]
assert transcript[-1]["output"]["response"]["shouldEndSession"]
print(json.dumps(transcript, indent=2))
