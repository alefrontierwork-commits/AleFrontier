# N3 local conversation prototype

Scope: D02–D05 plus the authorized local D06–D14 preparation. Selected Alexa-style contracts as a local engineering experiment, not a launch commitment. English en-US is used for the model; the Korean invocation in the initial plan was only a placeholder. No speech recognition or Korean locale support is claimed.

Run from this folder:

```powershell
C:/AleFrontier/phi-worker/.venv/Scripts/python.exe -m unittest -v test_skill
```

Flow: launch → today's plan → complete next task → history → complete next task → empty plan → stop. The interaction model contains seven intents and no slots. Tests cover malformed envelopes and state, duplicate completion requests, input immutability, exhausted tasks, a new empty session, help/fallback/stop and response fields. The handler returns JSON-compatible responses. It does not parse natural speech.

The runtime is Python's standard library: no installation, network calls, keys, account, billing or cloud resources. Nothing reads the user's real calendar. The caller passes returned sessionAttributes into the next envelope. Completion history lasts only within that session; it is not durable storage and does not survive a fresh session. Replaying a completion request against the updated state does not advance another task. This is not distributed replay protection against stale concurrent requests.

## Local demonstration and recovery

Run `python demo.py` from this directory. The seven-turn JSON transcript includes the exact request and response for replay. CLI use: pipe a synthetic version 1.0 request JSON into `python skill.py`; malformed input exits 2 with a diagnostic on stderr and no success response. Session-ended requests return an empty response; they do not invent a completion.

If session attributes are invalid, preserve the failed synthetic fixture for diagnosis and start a new empty session only after informing the tester that demo history resets. Unknown intents reprompt rather than mutate state. Help explains the available actions. No customer or account identifiers belong in demo fixtures.

## Platform suitability and handoff

This demonstrates short fixed voice-style interactions. It does not yet establish that Alexa is the right production channel for a personal task manager: authentication, real data integrations, durable storage, locale availability and user demand remain unproven. Keep the local prototype as the decision artifact. A future authorized console test must import the interaction model, connect an authenticated endpoint and test each utterance on the simulator/device. Do not mark those steps complete from this replay.

## Validation boundary

Local tests cover request dispatch, error handling and response fields only. Developer Console import, invocation availability, speech recognition, actual device playback, endpoint authentication and Amazon certification remain untested. Do not deploy this handler as a public HTTP endpoint: it has no request signature or application-ID authentication.

Official contract reference checked October 19, 2026: https://developer.amazon.com/en-US/docs/alexa/custom-skills/request-and-response-json-reference.html . Simulator testing requires a separately configured developer skill; no free-cloud or account eligibility claim is established by these local tests.
