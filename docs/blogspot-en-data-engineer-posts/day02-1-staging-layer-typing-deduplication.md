# Building the Staging Layer: Typing and Deduplicating Seven Commerce Sources

Series: 1-Year Data Engineer Roadmap — Week 1 (commerce-analytics-engineering-lab), Day 2 (1 of 2)
Platform: Blogspot (English) | Status: Draft, pending approval before publishing

---

In [yesterday's post](#) I laid out the problem this project solves: orders, payments, refunds, and inventory events live in separate systems, and none of them alone can answer "what did we actually sell today?" Today's post covers the first concrete implementation step — the staging layer that every downstream model in this project reads from.

## Why a staging layer, and not just query the raw CSVs directly

The raw seed files (`raw_orders.csv`, `raw_payments.csv`, and five others) come in with three problems baked in:

1. **Loose typing.** Amounts and timestamps land as generic columns with no guaranteed type.
2. **Inconsistent casing.** Status values like `Completed`, `completed`, and `COMPLETED` can all appear across a messy source.
3. **Duplicate records.** The same `payment_id` or `order_id` can show up more than once when a source re-sends an update instead of only sending deltas.

If every downstream model handled these three problems independently, the business logic (which comes later, in the intermediate and marts layers) would be duplicated seven times and drift out of sync. The staging layer exists to solve typing, casing, and deduplication exactly once, in one place, for each source.

## The pattern: cast, normalize, then keep only the latest row

Every staging model in this project follows the same three-step shape. Here is `stg_orders.sql` in full:

```sql
with typed as (
  select
    cast(order_id as varchar) as order_id,
    cast(customer_id as varchar) as customer_id,
    lower(cast(order_status as varchar)) as order_status,
    cast(ordered_at as timestamp) as ordered_at,
    cast(updated_at as timestamp) as updated_at
  from {{ ref('raw_orders') }}
)

select *
from typed
qualify row_number() over (
  partition by order_id
  order by updated_at desc
) = 1
```

Three things are happening here, in order:

- **Casting** — every column gets an explicit type (`varchar`, `decimal(18, 2)`, `timestamp`) so nothing downstream has to guess what it is dealing with.
- **Normalizing** — `lower()` on the status column means `order_status = 'completed'` always matches, regardless of how the source formatted it.
- **Deduplicating** — the `qualify row_number() ... = 1` clause keeps exactly one row per `order_id`: the one with the most recent `updated_at`. This is the mechanism that lets a source re-send an updated record and have the staging layer automatically pick up the newest version instead of producing two conflicting rows.

`stg_payments.sql` applies the identical shape, just against `payment_id` instead of `order_id`. The other five staging models (`stg_order_items`, `stg_refunds`, `stg_products`, `stg_customers`, `stg_inventory_events`) repeat this same cast → normalize → deduplicate pattern against their own natural key. Having one predictable shape across seven models is what makes the intermediate layer (tomorrow's topic) able to trust that every input is already clean.

## What this buys the rest of the pipeline

Because the staging layer already guarantees "one row per entity, correctly typed, with a lowercase status," the intermediate layer that reconciles orders against payments and refunds never has to check for duplicates or worry about a stray `Completed` slipping past a `= 'completed'` filter. That reconciliation logic — and the late-arriving refund scenario I will cover in a later post this week — is built entirely on top of this staging output.

## Evidence, not a claim

This project's principle is to only mark something "done" once it has actually been run and checked, so here is what was actually verified for the staging layer specifically:

- All 7 staging models build successfully against the checked-in synthetic seed files with dbt 1.9.8 and dbt-duckdb 1.9.6.
- Schema tests (`not_null`, `unique` on each staging model's natural key) pass as part of the project's full test suite of 47 data tests.
- The deduplication logic was exercised against the seed data as-is; a dedicated multi-version-of-the-same-record stress test is not part of this project's fixtures, so I am not claiming that edge case is separately proven beyond what `qualify row_number()` guarantees by construction.

**Still not done:** containerizing this pipeline in Docker Compose remains blocked by the environment constraint noted in yesterday's post — everything above ran directly against local DuckDB, not inside a container.

## Coming up

Tomorrow's post moves one layer up: the intermediate models that take these seven clean staging tables and actually reconcile order amounts against completed payments and completed refunds — including the late-arriving refund case that restates a past date's revenue.

---

*This post is a draft covering Week 1, Day 2 (1 of 2) of `docs/annual-content-roadmap.md`, based on the actual implementation in `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab`. It has not been published yet — actual publishing to Blogspot and any GitHub push happen only after human approval, per the project's standing rule to confirm the target repository at push time.*
