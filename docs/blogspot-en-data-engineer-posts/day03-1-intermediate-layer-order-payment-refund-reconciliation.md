# Reconciling Orders, Payments, and Refunds: The Intermediate Layer

Series: 1-Year Data Engineer Roadmap — Week 1 (commerce-analytics-engineering-lab), Day 3 (1 of 2)
Platform: Blogspot (English) | Status: Draft, pending approval before publishing

---

Two days ago I built the staging layer: seven sources, each typed, normalized, and deduplicated down to one row per entity. On its own, that layer doesn't answer the question this whole project exists to answer — "what did we actually sell?" That question needs orders, order items, payments, and refunds combined, which is exactly what today's intermediate layer does.

## Two questions, two models

The intermediate layer splits the reconciliation problem into two separate questions, because they depend on genuinely different inputs.

**Question 1: What was ordered?** `int_order_amounts.sql` answers this by joining orders to their line items and summing up what was actually put in the cart:

```sql
select
  o.order_id,
  o.customer_id,
  o.order_status,
  o.ordered_at,
  o.updated_at,
  cast(sum(i.quantity * i.list_price) as decimal(18, 2)) as gross_product_amount,
  cast(sum(i.discount_amount) as decimal(18, 2)) as discount_amount,
  cast(sum(i.item_net_amount) as decimal(18, 2)) as ordered_net_amount
from {{ ref('stg_orders') }} o
join {{ ref('stg_order_items') }} i using (order_id)
group by 1, 2, 3, 4, 5
```

This produces gross product amount, discount amount, and ordered net amount — all describing intent, not cash. An order can exist here with a large ordered amount and still turn out to be worth zero in actual revenue, because nobody has paid for it yet.

**Question 2: What money actually moved?** `int_payment_refund_reconciliation.sql` answers a completely different question — not what was ordered, but what was paid and what was refunded:

```sql
with completed_payments as (
  select
    order_id,
    cast(sum(paid_amount) as decimal(18, 2)) as completed_payment_amount
  from {{ ref('stg_payments') }}
  where payment_status = 'completed'
  group by 1
),

completed_refunds as (
  select
    p.order_id,
    cast(sum(r.refund_amount) as decimal(18, 2)) as completed_refund_amount,
    max(r.ingested_at) as latest_refund_ingested_at
  from {{ ref('stg_refunds') }} r
  join {{ ref('stg_payments') }} p using (payment_id)
  where r.refund_status = 'completed'
  group by 1
)

select
  o.order_id,
  coalesce(p.completed_payment_amount, 0) as completed_payment_amount,
  coalesce(r.completed_refund_amount, 0) as completed_refund_amount,
  cast(
    coalesce(p.completed_payment_amount, 0) - coalesce(r.completed_refund_amount, 0)
    as decimal(18, 2)
  ) as net_revenue,
  r.latest_refund_ingested_at
from {{ ref('stg_orders') }} o
left join completed_payments p using (order_id)
left join completed_refunds r using (order_id)
```

Two design choices here matter more than they look:

- **Filtering to `payment_status = 'completed'` and `refund_status = 'completed'` before summing.** A requested or cancelled payment is not money that moved, so it's excluded before the aggregation happens — not filtered out afterward, which would be easy to get subtly wrong.
- **`left join` from `stg_orders`, plus `coalesce(..., 0)`.** Every order gets a row here even if it has zero completed payments or zero completed refunds, and the missing amount becomes 0 instead of `NULL`. That's what makes `net_revenue = completed_payment_amount - completed_refund_amount` a subtraction that always resolves to a number instead of silently producing `NULL` the moment either side is empty.

## Why these stay two separate models instead of one

It would be possible to write a single model that joins orders, items, payments, and refunds all at once. This project deliberately doesn't. "What was ordered" and "what was paid" are different business questions with different failure modes — an order can have complete order items but no payment yet, or a completed payment with a refund that hasn't settled. Keeping them as two models means `fct_orders` (the next layer, not covered today) can bring them together explicitly and expose both components side by side, so a reviewer looking at an unexpected net-revenue number can immediately tell whether the anomaly came from the order side or the cash side.

## Evidence, not a claim

Both models build successfully as part of the project's full 71-item dbt run, and the schema tests that apply to them (`not_null`, `unique`, `relationships`, plus the singular test that reconciles daily KPI totals) pass. The late-arriving refund scenario — refund `R102`, which arrives two days after its business event and restates order `O105`'s net revenue from 35,000 to 30,000 — is built and tested specifically against `int_payment_refund_reconciliation.sql`'s output, and that restatement was verified, not assumed.

**One thing I'm flagging rather than fixing today:** `int_order_amounts.sql` uses an inner `join` between orders and order items. That means an order with zero order items — because it arrived before its items, because item ingestion failed, or because the source genuinely sent an empty order — disappears from this model's output entirely rather than showing up with a zero or an error. This is a real, code-review-verified gap in the exact file above, not a hypothetical one, and it deserves its own post rather than a footnote.

## Coming up

The next post looks at that inner-join gap in detail: what it would take to reproduce it, why silently dropping a row is worse than a visible error, and the smallest fix that would close it.

---

*This post is a draft covering Week 1, Day 3 (1 of 2) of `docs/annual-content-roadmap.md`, based on the actual implementation in `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab`. It has not been published yet — actual publishing to Blogspot and any GitHub push happen only after human approval, per the project's standing rule to confirm the target repository at push time. Local copy: `docs/blogspot-en-data-engineer-posts/day03-1-intermediate-layer-order-payment-refund-reconciliation.md`*
