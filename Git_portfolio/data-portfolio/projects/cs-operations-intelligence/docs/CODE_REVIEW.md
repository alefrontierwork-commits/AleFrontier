# Code Review

## Findings

Findings are ordered by severity. No Critical or High issues were found; the pipeline fails closed on the data-quality problems it does check for.

### Medium — "SLA risk" is a function of creation hour, not elapsed time

- **Location:** `src/operations_pipeline.py:40` — `risk_and_route()`
- **Trigger:** any open ticket created outside the 09:00–16:59 window (verified: `(hour - 9) % 24 >= 8` is `True` for every hour except 9–16).
- **Failure mode:** the flag is named and documented as an "SLA 위험" (SLA risk) signal, but it never reads the current time or `now - created_at`. It only looks at the hour-of-day the ticket was *created*. A ticket created at 17:00 and closed one minute later is flagged the same as a ticket created at 17:00 and still open three days later; a ticket created at 10:00 and open for a week is never flagged by this signal at all.
- **Evidence:** synthetic tickets are generated with `created.hour = randrange(9, 19)` (`data/generate_synthetic_data.py:33`), so roughly half of all tickets (17:00–18:00) are unconditionally SLA-flagged regardless of actual queue time, while tickets created 09:00–16:00 never trigger this signal no matter how long they stay open.
- **Smallest correction:** compute risk from `datetime.now(UTC) - datetime.fromisoformat(ticket["created_at"])` compared against an explicit SLA threshold, not from the creation hour alone.
- **Confidence:** verified — reproduced the hour-by-hour truth table before writing this finding.

### Medium — `retrieve_policy` crashes instead of degrading when no policy is eligible

- **Location:** `src/operations_pipeline.py:24-28` — `retrieve_policy()`
- **Trigger:** a ticket's `created_at` date falls outside every policy's `[effective_from, effective_to]` window (e.g., a ticket dated before the earliest policy's `effective_from`, or a policy set with a gap between two policies' windows).
- **Failure mode:** `eligible` becomes an empty list, and `max(...)` over an empty generator raises `ValueError: max() arg is an empty sequence`. Because `main()` does not catch this, the entire batch run aborts with a raw traceback instead of routing the ticket to review with a "no policy match" reason.
- **Evidence:** current fixtures never trigger this because tickets start 2026-08-01 and every policy's `effective_from` is 2026-01-01 or 2026-02-01 with `effective_to` "9999-12-31" — but nothing in the code enforces that relationship, so it is a latent gap rather than a currently-observed failure.
- **Smallest correction:** when `eligible` is empty, route the ticket to `specialist_review` with reason `"정책 근거 없음"` instead of letting `max()` raise.
- **Confidence:** verified from the code path; not observed against current fixtures (the trigger condition doesn't occur in the checked-in synthetic data).

### Medium — `validate()` itself can crash on the row it is meant to be checking

- **Location:** `src/operations_pipeline.py:51` — `validate()`
- **Trigger:** a row where `handle_minutes` is missing or non-numeric (e.g., empty string from a malformed export).
- **Failure mode:** `int(row["handle_minutes"])` raises `KeyError` or `ValueError` directly, before `validate()` can add a clean "negative handle_minutes" — style error message to its own `errors` list. The function meant to produce a readable data-quality report instead produces an unhandled exception.
- **Evidence:** `int(row["handle_minutes"]) < 0` has no surrounding try/except, unlike the duplicate-ID check on the line above it, which cannot raise.
- **Smallest correction:** wrap the conversion in a try/except and append a `"non-numeric handle_minutes"` error instead of letting the cast raise.
- **Confidence:** verified by inspection; not observed against current fixtures (the generator always writes a valid integer).

### Low — Ticket and AI-assist records are never joined, only aggregated separately

- **Location:** `src/operations_pipeline.py:62` — `make_summary()`
- **Trigger:** any attempt to answer "which *type* of ticket has the worst AI review outcome?"
- **Failure mode:** `review_routes` and `ai_review_outcomes` are counted from `audits` and `assists` independently of ticket attributes (`issue_type`, `channel`). The summary can report an overall reopen rate or an overall AI-assist usage rate, but cannot slice either by issue type, because `ticket_id` is never used to join the two record sets in aggregation.
- **Evidence:** `make_summary()` takes `tickets`, `assists`, and `audits` as three separate lists and only ever aggregates within each list, never across them.
- **Smallest correction:** join `assists`/`audits` to `tickets` on `ticket_id` before aggregating, or add a documented limitation to the README instead of silently under-delivering the "which tickets are risky" question the project's own README poses.
- **Confidence:** verified by inspection.

### Low — `write_outputs` assumes at least one audit row exists

- **Location:** `src/operations_pipeline.py:66` — `fields = list(audits[0])`
- **Trigger:** an empty `synthetic_tickets.csv` (zero tickets processed, so zero audits produced).
- **Failure mode:** `audits[0]` raises `IndexError` instead of writing an empty (but valid) CSV with headers.
- **Evidence:** no length check precedes the indexing.
- **Smallest correction:** derive `fields` from a fixed constant list of audit column names instead of the first row, so an empty run still produces a well-formed empty CSV.
- **Confidence:** verified by inspection; not observed (the generator always produces tickets).

### Low — Phone-number masking pattern is narrower than real-world formats

- **Location:** `src/operations_pipeline.py:15` — `PII_PATTERNS`
- **Trigger:** a phone number written with spaces (`010 1234 5678`) or without a `01x` mobile prefix (a landline number).
- **Failure mode:** `\b01[0-9]-?\d{3,4}-?\d{4}\b` only matches Korean mobile numbers with `-` or no separator; it does not match space-separated or landline formats, so those would pass through unmasked.
- **Evidence:** the regex has no alternation for spaces or landline prefixes.
- **Smallest correction:** document the pattern's scope explicitly in the README ("Korean mobile numbers, dash or no separator") so a reviewer does not assume broader PII coverage than is actually implemented.
- **Confidence:** verified by inspection.

## Cleared surfaces

- PII masking runs before the ticket body reaches either classifier, local or OpenAI-based — verified by reading the call order in `main()`.
- The OpenAI adapter reads the API key only from the environment and validates the response shape (`urgency` in `{normal, high}`, both `issue_type` and `summary` present) before accepting it, raising rather than silently passing through a malformed response.
- Policy retrieval correctly excludes policies outside their effective date window for the three unit-tested scenarios (masking, expired-policy exclusion, high-risk routing).
- `validate()`'s duplicate-ID check cannot itself raise (string comparison and set membership only).
- The pipeline fails the entire batch on any data-quality error rather than silently dropping rows — a deliberate, defensible choice for CS data, documented in the technical guide.

## Verification performed

- Ran `python -m unittest discover -s tests -v`: 3 tests, all passing (`test_masks_email_and_phone`, `test_expired_policy_is_not_retrieved`, `test_high_risk_ticket_routes_to_specialist`)
- Manually reproduced the SLA-hour truth table in Finding 1 (hours 9–16 never flag, every other hour always flags) before writing it up
- Read every line of `src/operations_pipeline.py`, `src/llm_adapter.py`, `data/generate_synthetic_data.py`, and `tests/test_operations_pipeline.py` for this review

## Unreviewed or unavailable evidence

- Real ticket volume, real reopen rates, real specialist review outcomes (all synthetic by design)
- OpenAI classification path was read but not executed (would require a real `OPENAI_API_KEY` and network access)
- No load or concurrency testing — this is a single-process batch script over a CSV file, not a service

ROOT_CAUSE_ALIGNMENT: NOT_APPLICABLE — this is a portfolio code review, not a defect repair.
