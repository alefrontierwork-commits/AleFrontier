# Technical Guide: From Raw Tickets to Risk-Routed AI Assist

This guide explains the project for readers new to CS operations analytics. It focuses on what each stage does, why it exists, and what changes in a production environment.

## 1. What this pipeline does

`src/operations_pipeline.py` reads synthetic tickets and AI-assist records, then in one pass per ticket:

1. Masks PII in the ticket body
2. Retrieves the most relevant, currently-valid policy document
3. Classifies the ticket (locally, or optionally via OpenAI)
4. Scores risk and decides whether the ticket needs specialist review or can go to normal agent approval
5. Writes a JSON summary, a review queue CSV, a Markdown daily report, and an audit CSV

There is no orchestrator, database, or web service — `main()` is a single-pass batch script (`python src/operations_pipeline.py`).

## 2. Essential terms

### Ticket vs. assist record

A **ticket** (`synthetic_tickets.csv`) is the customer inquiry itself: id, body, status, channel, handle time. An **assist record** (`synthetic_ai_assist.csv`) is a separate row tracking whether an AI draft was used for that ticket and how the reviewer treated it (`approved`/`edited`/`rejected`). They share `ticket_id` but are never joined in code — the summary aggregates each independently (see Finding 3 below).

### Risk score vs. route

`risk_and_route()` returns an integer risk score built from four additive signals (reopened, still open, high urgency, weak policy match, SLA-hour flag). A ticket routes to `specialist_review` at risk ≥ 4, otherwise `agent_approval`. The score is not a probability — it is a rule-based point total with no calibration against actual outcomes, because there are no real outcomes to calibrate against yet.

### Policy eligibility window

Each policy in `policies.json` has `effective_from`/`effective_to`. `retrieve_policy()` filters to policies valid on the ticket's creation date before scoring relevance, so an AI answer can never cite a policy that had not taken effect yet or had already been superseded.

## 3. Data flow

```text
synthetic_tickets.csv + synthetic_ai_assist.csv + policies.json
        ↓
validate() — duplicate ticket_id, negative handle_minutes
        ↓ (raises and halts on any failure — no partial processing)
mask_pii() — email/phone redaction
        ↓
retrieve_policy() — keyword-overlap match within the eligible policy window
        ↓
classify_local() or classify_with_openai() — issue_type, urgency, summary
        ↓
risk_and_route() — risk score → specialist_review | agent_approval
        ↓
make_summary() + write_outputs() — JSON summary, review queue, daily report, audit CSV
```

## 4. Why validation fails closed

`validate()` collects every error it finds, but `main()` raises and stops on the first non-empty error list rather than skipping bad rows and continuing. This is a deliberate choice for a CS pipeline: silently dropping a duplicate or malformed ticket could hide a real customer issue. The tradeoff is that one bad row currently blocks the whole batch — there is no dead-letter/quarantine path yet (see code review).

## 5. Why PII masking runs before classification

`ticket["masked_body"] = mask_pii(ticket["body"])` happens before the ticket is handed to either classifier or to `retrieve_policy()`. Both the local rule-based classifier and the optional OpenAI classifier only ever see `masked_body`, never the raw `body` — this is what keeps a real email or phone number from being sent to an external API if `--use-openai` is used.

## 6. Local vs. OpenAI classification

The default path (`classify_local`) is a fixed rule: urgency is `"high"` if a high-risk keyword appears or the issue type is `"결제"` (payment), otherwise `"normal"`. This is deterministic and reproducible without any API key, which is why it is the default. `--use-openai` swaps in `classify_with_openai()`, which requires `OPENAI_API_KEY` from the environment (never from a file or argument) and validates that the response is well-formed JSON with an allowed `urgency` value before accepting it — a malformed or out-of-contract LLM response raises rather than silently passing through.

## 7. Extension path for a production version

- Replace the CSV-file data source with a real ticketing system's export or streaming API, keeping the same validate → mask → classify → route contract
- Base the SLA signal on elapsed time since creation (`now - created_at`) rather than the ticket's creation hour alone (see code review Finding 2)
- Join ticket and assist records explicitly so review-outcome metrics can be sliced by ticket attributes (issue type, channel), not just reported in aggregate
- Add a quarantine path for invalid rows instead of failing the entire batch
- Calibrate the risk score against real specialist-review outcomes once they exist, instead of the current fixed point weights
