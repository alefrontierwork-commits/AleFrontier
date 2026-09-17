# The Staging Layer's Quiet Assumption: What If Two Updates Share a Timestamp?

Series: 1-Year Data Engineer Roadmap — Week 1 (commerce-analytics-engineering-lab), Day 2 (2 of 2)
Platform: Blogspot (English) | Status: Draft, pending approval before publishing

---

This morning's post walked through the staging layer's cast → normalize → deduplicate pattern, built around `qualify row_number() over (partition by order_id order by updated_at desc) = 1`. That line looks airtight. It is not, and writing the code review for this project is what surfaced why — so this follow-up post is about the one assumption that pattern quietly makes, and what would need to change before I would trust it in production.

## The assumption: `updated_at` uniquely orders every version of a record

`row_number()` needs a strict order to produce a deterministic "latest" row. `stg_orders.sql`, `stg_payments.sql`, and `stg_inventory_events.sql` all order by a single timestamp column. That works perfectly as long as no two versions of the same `order_id` (or `payment_id`, or `event_id`) ever carry the exact same `updated_at`.

For this project's checked-in synthetic fixtures, that assumption holds — there is no timestamp tie anywhere in the seed data, so every staging model builds cleanly and every test passes. But "the fixtures don't happen to trigger it" is a very different statement from "the logic is correct," and the code review for this project calls that gap out directly:

> **Medium — Latest-record selection is nondeterministic when timestamps tie.** Two records for the same business ID can share the same `updated_at` but carry different values. `ROW_NUMBER()` has no unique final ordering key, so the selected record can depend on physical input order or execution behavior. Status, revenue, or inventory can change across runs or platforms.

In other words: if a source ever sends two updates for the same order in the same millisecond — which is exactly the kind of thing a retry, a batch re-send, or a clock-skewed producer can cause — this staging layer has no rule for which one wins. It will pick one, but which one is not guaranteed to be the same one every time you rebuild.

## Why I did not fix this today

This is a Medium-severity, verified-from-the-code finding, not a Critical one, and it's worth being explicit about why. The fixtures don't exercise it, so there's no failing test to point at and no observed incorrect output to reproduce — only a structural argument for why the current query cannot guarantee determinism in the general case. Shipping a fix without a fixture that actually exercises the tie would mean adding code I can't verify against anything, which runs against this project's own rule of only calling something "done" once it's been run and checked. The honest move is to record the gap precisely, in a form specific enough that fixing it later is a five-minute change, not a re-investigation.

## What the real fix looks like

The correction is small in scope even though it matters: add a second, deterministic tie-breaker to the `order by` clause. In a real pipeline, the natural candidate is whatever the source actually guarantees is monotonic and unique — a CDC log sequence number (LSN), a Kafka partition offset, a database commit sequence, or an ingestion-time monotonic counter assigned at landing time. None of those exist in this project's CSV fixtures, which is exactly why the gap exists here and wouldn't in a system fed by a real CDC stream. The fallback for a source that truly cannot offer one is to fail the build or quarantine the conflicting rows rather than silently pick a winner — silence is what turns a data quality gap into a debugging session three weeks later.

## One place this project already got the timestamp choice right

It's worth contrasting this with a decision the staging layer does get right: `stg_refunds.sql` orders by `ingested_at` instead of `updated_at`, unlike orders and payments. That's not an inconsistency — it's a deliberate response to late-arriving data. A refund's business event can happen on one day and only reach the warehouse two days later; ordering by when the system actually saw the record, rather than when the business event claims to have happened, is what lets the late-refund scenario (covered in a later post this week) restate the correct historical date instead of silently trusting a source-reported timestamp that arrived out of order. The tie-breaking gap above and this `ingested_at` choice are two sides of the same theme: staging-layer ordering decisions look like a one-line detail, but they're where correctness actually lives.

## Confidence and scope of this claim

To be precise about what is and isn't proven here: the nondeterminism itself is verified by reading the window function definition — it's a structural property of the query, not something I'm speculating about. What is not known is how often two records would actually tie in a real production source; that depends entirely on the upstream system's write patterns, which this synthetic project has no way to observe.

---

*This post is a draft covering Week 1, Day 2 (2 of 2) of `docs/annual-content-roadmap.md`, based on the Medium-severity finding in `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab/docs/CODE_REVIEW.md`. It has not been published yet — actual publishing to Blogspot and any GitHub push happen only after human approval, per the project's standing rule to confirm the target repository at push time. Local copy: `docs/blogspot-en-data-engineer-posts/day02-2-staging-layer-tiebreak-limitation.md`*
