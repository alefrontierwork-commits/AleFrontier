import json
import unittest
from pathlib import Path
from skill import handle


def event(kind, name=None):
    request = {"type": kind, "requestId": "synthetic-request", "locale": "en-US"}
    if name is not None:
        request["intent"] = {"name": name, "slots": {}}
    return {"version": "1.0", "request": request}


class SkillTests(unittest.TestCase):
    def test_launch(self):
        result = handle(event("LaunchRequest"))
        self.assertFalse(result["response"]["shouldEndSession"])
        self.assertIn("synthetic", result["response"]["outputSpeech"]["text"])

    def test_plan(self):
        result = handle(event("IntentRequest", "GetTodayPlanIntent"))
        self.assertIn("order sample", result["response"]["outputSpeech"]["text"])

    def test_help(self):
        self.assertIn("two synthetic tasks", handle(event("IntentRequest", "AMAZON.HelpIntent"))["response"]["outputSpeech"]["text"])

    def test_stop_and_cancel(self):
        for name in ("AMAZON.StopIntent", "AMAZON.CancelIntent"):
            result = handle(event("IntentRequest", name))["response"]
            self.assertTrue(result["shouldEndSession"])
            self.assertNotIn("reprompt", result)

    def test_fallback(self):
        for name in ("AMAZON.FallbackIntent", "UnknownIntent"):
            self.assertIn("did not understand", handle(event("IntentRequest", name))["response"]["outputSpeech"]["text"])

    def test_session_end(self):
        self.assertEqual(handle(event("SessionEndedRequest"))["response"], {})

    def test_invalid_envelopes(self):
        for value in (None, [], {}, {"version": "1.0", "request": None}, event("BadType"), event("IntentRequest")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                handle(value)

    def test_model_intents(self):
        model = json.loads(Path(__file__).with_name("interaction_model.json").read_text())
        intents = model["interactionModel"]["languageModel"]["intents"]
        self.assertEqual(len({i["name"] for i in intents}), 7)
        for intent in intents:
            result = handle(event("IntentRequest", intent["name"]))
            self.assertEqual(result["version"], "1.0")
            self.assertEqual(result["response"]["outputSpeech"]["type"], "PlainText")

    def test_completion_history_and_retry(self):
        first = event("IntentRequest", "CompleteNextTaskIntent")
        result = handle(first)
        self.assertEqual(result["sessionAttributes"]["completed"], [0])
        first["session"] = {"attributes": result["sessionAttributes"]}
        duplicate = handle(first)
        self.assertEqual(duplicate["sessionAttributes"]["completed"], [0])
        first["request"]["requestId"] = "second-request"
        second = handle(first)
        self.assertEqual(first["session"]["attributes"]["completed"], [0])
        self.assertEqual(second["sessionAttributes"]["completed"], [0, 1])
        for intent in ("GetTodayPlanIntent", "GetHistoryIntent", "CompleteNextTaskIntent"):
            req = event("IntentRequest", intent)
            req["session"] = {"attributes": second["sessionAttributes"]}
            self.assertEqual(handle(req)["sessionAttributes"]["completed"], [0, 1])

    def test_invalid_state_and_completion_id(self):
        for attributes in ({"completed": [True]}, {"completed": [1]}, {"completed": [0]}, {"extra": "x"}, {"completion_requests": ["x"]}, []):
            req = event("LaunchRequest")
            req["session"] = {"attributes": attributes}
            with self.assertRaises(ValueError):
                handle(req)
        for request_id in (None, "", "x" * 257, 1):
            req = event("IntentRequest", "CompleteNextTaskIntent")
            req["request"]["requestId"] = request_id
            with self.assertRaises(ValueError):
                handle(req)

    def test_new_session_is_empty(self):
        self.assertEqual(handle(event("LaunchRequest"))["sessionAttributes"]["completed"], [])


if __name__ == "__main__":
    unittest.main()
