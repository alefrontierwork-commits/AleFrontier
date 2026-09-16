# Code Review

## Findings

Findings are ordered by severity. No Critical or High issues were found — this is a small (84-line) local validation prototype, and every gap below is a scope gap rather than a crash in the demo path itself.

### Medium — Duplicate `OrderCreated` events for the same order are silently collapsed, not detected

- **Location:** `src/validate_events.py:31` — `orders = {e["order_id"]: e for e in events if e["event_type"] == "OrderCreated"}`
- **Trigger:** two `OrderCreated` events with different `event_id`s but the same `order_id` (e.g., a producer retry that regenerates a new event id instead of replaying the same one).
- **Failure mode:** the dict comprehension keeps only the last `OrderCreated` event for that `order_id` and silently discards the earlier one. The `duplicate_ids` check earlier in the function only catches duplicate `event_id`s, not duplicate `order_id`s among `OrderCreated` events, so this case produces no validation error at all — the README's claim that the validator checks "`event_id`의 유일성" is accurate, but a reader could reasonably expect duplicate order creation to also be caught and it is not.
- **Evidence:** traced the dict-comprehension overwrite behavior and the `duplicate_ids` check's scope (it Counter()s `event_id`, never `order_id`).
- **Smallest correction:** after building `orders`, separately check for `order_id`s that appear more than once across all `OrderCreated` events (not just by `event_id`), and report a distinct error for it.
- **Confidence:** verified by inspection; not exercised by the current fixture (`generate_demo_events.py` never emits a duplicate order).

### Medium — Event ordering is checked only against order creation time, not against the event's actual predecessor

- **Location:** `src/validate_events.py:36-43`
- **Trigger:** a `DeliveryCompleted` event whose `event_time` is after `OrderCreated` but before the `DispatchResult` event for the same order (i.e., a delivery timestamped as completed before it was ever dispatched).
- **Failure mode:** the only ordering check is `event_time < order["event_time"]` — it compares every non-`OrderCreated` event against the order's creation time, never against the specific dispatch event it logically depends on. A `DeliveryCompleted` event that precedes its own `DispatchResult` would pass validation even though it describes an impossible sequence.
- **Evidence:** the loop at line 36 only ever looks up `orders.get(event["order_id"])`; it never looks up the matching `DispatchResult` by `dispatch_id` for a `DeliveryCompleted` event.
- **Smallest correction:** for `DeliveryCompleted` events, additionally look up the `DispatchResult` sharing the same `dispatch_id` and reject if the delivery's `event_time` precedes it.
- **Confidence:** verified by inspection; not exercised by the current fixture, whose six hardcoded events are already in correct chronological order.

### Low — Missing or malformed event fields crash with a raw `KeyError` instead of a validation error

- **Location:** `src/validate_events.py:27-43`
- **Trigger:** a JSONL line missing `event_id`, `event_type`, `order_id`, or `event_time` (e.g., a truncated or malformed producer record).
- **Failure mode:** every field access (`e["event_id"]`, `e["event_type"]`, etc.) is a direct dict subscript with no `.get()` fallback or presence check, so a malformed line raises `KeyError` and aborts the whole run with a traceback instead of appearing as a readable line in the `errors` list alongside the other validation failures.
- **Evidence:** no try/except or `.get()` usage anywhere in `main()`.
- **Smallest correction:** validate required-field presence first, collecting a readable error per malformed line, before touching type- or lineage-specific checks that assume the fields exist.
- **Confidence:** verified by inspection; not exercised by the current fixture, which is hardcoded and always well-formed.

### Low — `DispatchResult` fields have no contract validation despite the README describing "이벤트 계약" checks

- **Location:** `src/validate_events.py` (whole file) vs. `README.md:75-81`
- **Trigger:** a `DispatchResult` event with an invalid `result` value (something other than an expected `accepted`/`rejected`/similar) or a negative/absurd `eta_minutes`.
- **Failure mode:** none — the validator has no accepted-value or range check for any `DispatchResult` field. Only `experiment_variant` (on `OrderCreated`) gets an accepted-value check. A reader of the README's "이벤트 계약·중복·참조 무결성·시간 순서 규칙을 검사" line could reasonably expect dispatch-result fields to be contract-checked too.
- **Evidence:** grep of `validate_events.py` shows exactly one `ALLOWED_VARIANTS` check; no equivalent for `result` or `eta_minutes`.
- **Smallest correction:** either add an accepted-value check for `result` and a sane range check for `eta_minutes`, or narrow the README's wording to state precisely which fields carry contract checks today.
- **Confidence:** verified by inspection.

### Low — The demo generator always emits the same fixed 6-event, 2-order fixture

- **Location:** `src/generate_demo_events.py:10-17`
- **Trigger:** any attempt to test the validator against a larger or randomized event set without hand-editing the source file.
- **Failure mode:** there is no `--count`, `--seed`, or scale parameter (unlike `commerce-analytics-engineering-lab`'s generator), so this project cannot currently produce its own benchmark-scale fixtures the way the commerce lab project does.
- **Evidence:** `EVENTS` is a hardcoded module-level list with no parameterization in `main()`.
- **Smallest correction:** not required for the current scope (this project's README already scopes out production-scale claims), but worth noting as a gap if this project is later asked to produce its own benchmark numbers the way `commerce-analytics-engineering-lab` does.
- **Confidence:** verified by inspection.

## Cleared surfaces

- `event_id` duplication is correctly detected for events sharing the same id.
- Orphan `DispatchResult`/`DeliveryCompleted` events (referencing an `order_id` with no `OrderCreated` event) are correctly detected.
- `experiment_variant` is correctly restricted to `{control, treatment}`.
- Validation collects all errors before reporting, rather than stopping at the first one — a reader gets the full picture in one run.
- The README and `docs/PLAN.md` are explicit and consistent that Kafka/Spark/Airflow/Trino are design-only and not implemented — no code in this repository claims to run them.

## Verification performed

- Ran `python src/generate_demo_events.py --output data/demo/delivery_events.jsonl` followed by `python src/validate_events.py --input data/demo/delivery_events.jsonl`: produced `Validation passed: 6 events, 2 orders`
- Read every line of `src/generate_demo_events.py` and `src/validate_events.py` for this review
- Compared the validator's actual checks against the README's and `docs/data-model.md`'s claims to find the two Low findings about scope mismatch

## Unreviewed or unavailable evidence

- Kafka/Spark/Airflow/Trino behavior — explicitly design-only, not implemented, not reviewed here
- `sql/mart_delivery_daily.sql` was not executed against a real warehouse; it is a SQL example, not a running query in this repository
- Real delivery event volume, timing distributions, or rider behavior (synthetic by design)

ROOT_CAUSE_ALIGNMENT: NOT_APPLICABLE — this is a portfolio code review, not a defect repair.
