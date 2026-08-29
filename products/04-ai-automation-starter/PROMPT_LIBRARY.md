# AI Automation Starter Pack — Prompt Library

## Workflow brief prompt

```text
Use only the source facts below. Mark missing information as UNKNOWN.

Source facts:
[paste approved facts]

Required output:
[state one bounded deliverable]

Review rules:
- Do not invent facts.
- Do not include credentials or customer data.
- List assumptions separately.
```

## Review prompt

```text
Compare the draft against the approved source facts and review rules.
Return: PASS, REVIEW, or BLOCK, followed by specific evidence.
Do not rewrite the source facts or infer missing details.
```
