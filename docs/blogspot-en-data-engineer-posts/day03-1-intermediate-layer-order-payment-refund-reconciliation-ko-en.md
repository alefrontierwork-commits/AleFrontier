# 주문·결제·환불 조정하기: 중간(Intermediate) 레이어
# Reconciling Orders, Payments, and Refunds: The Intermediate Layer

시리즈: 1년 데이터 엔지니어 로드맵 — 1주차(commerce-analytics-engineering-lab), Day 3 (2편 중 1편)
Series: 1-Year Data Engineer Roadmap — Week 1 (commerce-analytics-engineering-lab), Day 3 (1 of 2)
플랫폼/Platform: Blogspot (한글+English 병렬) | 상태/Status: 초안, 발행 전 승인 필요 / Draft, pending approval before publishing

---

이틀 전에 스테이징 레이어를 만들었어요. 7개 소스를 각각 타입 변환·정규화하고, 엔티티당 한 행만 남도록 중복을 제거했죠. 하지만 이것만으로는 이 프로젝트 전체가 답하려는 질문, "우리가 실제로 얼마를 팔았는가"에 답할 수 없어요. 이 질문에 답하려면 주문, 주문상품, 결제, 환불을 전부 합쳐야 하고, 이게 바로 오늘 다룰 중간(intermediate) 레이어가 하는 일이에요.

Two days ago I built the staging layer: seven sources, each typed, normalized, and deduplicated down to one row per entity. On its own, that layer doesn't answer the question this whole project exists to answer — "what did we actually sell?" That question needs orders, order items, payments, and refunds combined, which is exactly what today's intermediate layer does.

## 질문 두 개, 모델 두 개
## Two questions, two models

중간 레이어는 이 조정(reconciliation) 문제를 서로 다른 두 개의 질문으로 나눠서 풀어요. 두 질문이 완전히 다른 입력값에 의존하기 때문이에요.

The intermediate layer splits the reconciliation problem into two separate questions, because they depend on genuinely different inputs.

**질문 1: 무엇이 주문됐는가?** `int_order_amounts.sql`은 주문을 주문상품(line item)과 조인해서, 실제로 장바구니에 담긴 것들의 합계를 계산해서 이 질문에 답해요.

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

이 모델은 총상품금액, 할인액, 주문 순액을 산출해요 — 전부 "의도"를 나타내지, "실제로 오간 돈"을 나타내지는 않아요. 어떤 주문은 여기서 큰 주문 금액을 가진 것처럼 보여도, 아직 아무도 결제하지 않았다면 실제 매출로는 0원일 수 있어요.

This produces gross product amount, discount amount, and ordered net amount — all describing intent, not cash. An order can exist here with a large ordered amount and still turn out to be worth zero in actual revenue, because nobody has paid for it yet.

**질문 2: 실제로 어떤 돈이 오갔는가?** `int_payment_refund_reconciliation.sql`은 완전히 다른 질문에 답해요 — 뭐가 주문됐는지가 아니라, 실제로 얼마가 결제됐고 얼마가 환불됐는지예요.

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

여기서 겉보기보다 훨씬 중요한 설계 결정이 두 가지 있어요.

Two design choices here matter more than they look:

- **합산하기 전에 `payment_status = 'completed'`와 `refund_status = 'completed'`로 먼저 필터링한다.** 요청 중이거나 취소된 결제는 실제로 오간 돈이 아니므로, 집계가 끝난 뒤가 아니라 집계되기 전에 제외돼요 — 나중에 필터링하면 미묘하게 잘못될 여지가 있는데, 그걸 피한 거예요.

- **Filtering to `payment_status = 'completed'` and `refund_status = 'completed'` before summing.** A requested or cancelled payment is not money that moved, so it's excluded before the aggregation happens — not filtered out afterward, which would be easy to get subtly wrong.

- **`stg_orders`를 기준으로 `left join`하고, `coalesce(..., 0)`을 쓴다.** 완료된 결제나 환불이 0건이어도 모든 주문이 이 모델에 한 행씩 나오고, 없는 금액은 `NULL`이 아니라 0이 돼요. 이 덕분에 `net_revenue = completed_payment_amount - completed_refund_amount`라는 뺄셈이 어느 한쪽이 비어 있다고 조용히 `NULL`이 되는 대신, 항상 숫자로 계산돼요.

- **`left join` from `stg_orders`, plus `coalesce(..., 0)`.** Every order gets a row here even if it has zero completed payments or zero completed refunds, and the missing amount becomes 0 instead of `NULL`. That's what makes `net_revenue = completed_payment_amount - completed_refund_amount` a subtraction that always resolves to a number instead of silently producing `NULL` the moment either side is empty.

## 왜 하나로 합치지 않고 모델 두 개로 나눴을까
## Why these stay two separate models instead of one

주문·주문상품·결제·환불을 한 번에 조인하는 모델 하나로 만들 수도 있었을 거예요. 하지만 이 프로젝트는 의도적으로 그렇게 하지 않았어요. "뭐가 주문됐는가"와 "뭐가 결제됐는가"는 실패 양상이 서로 다른, 별개의 비즈니스 질문이에요 — 어떤 주문은 주문상품은 완전한데 아직 결제가 안 됐을 수 있고, 어떤 주문은 결제는 완료됐는데 환불이 아직 정산되지 않았을 수 있어요. 이 둘을 별도 모델로 유지하면, 다음 레이어인 `fct_orders`(오늘은 다루지 않아요)가 이 둘을 명시적으로 합쳐서 두 구성요소를 나란히 보여줄 수 있어요. 그러면 예상치 못한 순매출 숫자를 보는 리뷰어가 그 이상이 주문 쪽에서 왔는지 현금 쪽에서 왔는지 바로 알 수 있어요.

It would be possible to write a single model that joins orders, items, payments, and refunds all at once. This project deliberately doesn't. "What was ordered" and "what was paid" are different business questions with different failure modes — an order can have complete order items but no payment yet, or a completed payment with a refund that hasn't settled. Keeping them as two models means `fct_orders` (the next layer, not covered today) can bring them together explicitly and expose both components side by side, so a reviewer looking at an unexpected net-revenue number can immediately tell whether the anomaly came from the order side or the cash side.

## 주장이 아니라 근거
## Evidence, not a claim

두 모델 모두 이 프로젝트의 전체 71개 항목 dbt 실행에 포함돼서 정상적으로 빌드되고, 여기 적용되는 스키마 테스트(`not_null`, `unique`, `relationships`, 그리고 일별 KPI 합계를 맞춰보는 싱귤러 테스트)도 통과해요. 사업 이벤트가 발생한 지 이틀 뒤에 들어오는 환불 시나리오 — 환불 `R102`가 늦게 도착해 주문 `O105`의 순매출을 35,000에서 30,000으로 재계산하는 상황 — 은 `int_payment_refund_reconciliation.sql`의 결과물을 대상으로 특별히 만들어지고 테스트됐고, 이 재계산은 추측이 아니라 실제로 검증됐어요.

Both models build successfully as part of the project's full 71-item dbt run, and the schema tests that apply to them (`not_null`, `unique`, `relationships`, plus the singular test that reconciles daily KPI totals) pass. The late-arriving refund scenario — refund `R102`, which arrives two days after its business event and restates order `O105`'s net revenue from 35,000 to 30,000 — is built and tested specifically against `int_payment_refund_reconciliation.sql`'s output, and that restatement was verified, not assumed.

**오늘 고치지 않고 짚고만 넘어가는 부분이 하나 있어요.** `int_order_amounts.sql`은 주문과 주문상품 사이에 inner `join`을 써요. 즉 주문상품이 하나도 없는 주문 — 주문상품보다 먼저 도착했거나, 주문상품 적재가 실패했거나, 소스가 실제로 빈 주문을 보낸 경우 — 은 0이나 에러로 표시되는 대신 이 모델의 결과에서 완전히 사라져요. 이건 위에 있는 바로 그 파일에 존재하는, 코드 리뷰로 검증된 실제 결함이지 가정이 아니에요. 그래서 각주로 짧게 언급하고 넘어가기보다 별도 글로 다룰 만한 가치가 있어요.

**One thing I'm flagging rather than fixing today:** `int_order_amounts.sql` uses an inner `join` between orders and order items. That means an order with zero order items — because it arrived before its items, because item ingestion failed, or because the source genuinely sent an empty order — disappears from this model's output entirely rather than showing up with a zero or an error. This is a real, code-review-verified gap in the exact file above, not a hypothetical one, and it deserves its own post rather than a footnote.

## 다음 편 예고
## Coming up

다음 글에서는 이 inner join 문제를 자세히 들여다볼게요. 이 상황을 실제로 재현하려면 뭐가 필요한지, 왜 조용히 행이 사라지는 게 눈에 보이는 에러보다 더 나쁜지, 그리고 이 문제를 막을 수 있는 가장 작은 수정은 무엇인지 다뤄요.

The next post looks at that inner-join gap in detail: what it would take to reproduce it, why silently dropping a row is worse than a visible error, and the smallest fix that would close it.

---

*이 글은 `docs/annual-content-roadmap.md`의 1주차 Day3(2편 중 1편)를 다루는 초안이며, `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab`의 실제 구현을 근거로 작성했습니다. 아직 발행되지 않았고, Blogspot 게시와 GitHub push는 매번 사람 승인 후, push 시점마다 대상 저장소를 확인하는 프로젝트 원칙에 따라 진행합니다. 참고: 이 채널은 `docs/annual-content-roadmap.md`에 "Blogspot 영문 블로그 1곳으로 고정"이라고 명시돼 있어, 이 병렬 버전은 사용자 요청에 따른 이번 글의 예외 형식입니다 — 앞으로 계속 병렬로 갈지는 별도 확인이 필요합니다.*

*This post is a draft covering Week 1, Day 3 (1 of 2) of `docs/annual-content-roadmap.md`, based on the actual implementation in `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab`. It has not been published yet — actual publishing to Blogspot and any GitHub push happen only after human approval, per the project's standing rule to confirm the target repository at push time. Note: this channel's stated plan (`docs/annual-content-roadmap.md`) fixes it as English-only; this bilingual version is a one-off exception made at the user's request for this post — whether to keep using this format going forward needs separate confirmation. Local copy: `docs/blogspot-en-data-engineer-posts/day03-1-intermediate-layer-order-payment-refund-reconciliation-ko-en.md`*
