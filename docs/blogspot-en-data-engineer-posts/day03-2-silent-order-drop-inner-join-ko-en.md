# 주문상품 없는 주문이 조용히 사라지는 문제 — Inner Join 하나의 대가
# The Order That Silently Disappeared — What One Inner Join Costs You

시리즈: 1년 데이터 엔지니어 로드맵 — 1주차(commerce-analytics-engineering-lab), Day 3 (2편 중 2편)
Series: 1-Year Data Engineer Roadmap — Week 1 (commerce-analytics-engineering-lab), Day 3 (2 of 2)
플랫폼/Platform: Blogspot (한글+English 병렬) | 상태/Status: 초안, 발행 전 승인 필요 / Draft, pending approval before publishing

---

어제 글 끝에서 `int_order_amounts.sql`에 코드 리뷰로 검증된 결함이 하나 있다고 짚었어요 — 주문상품이 하나도 없는 주문은 에러나 0으로 표시되는 대신 결과에서 완전히 사라진다는 거예요. 오늘은 이걸 그냥 주장으로 남겨두지 않고, 실제로 재현해서 눈으로 확인해볼게요.

At the end of yesterday's post, I flagged a code-review-verified gap in `int_order_amounts.sql` — an order with zero order items disappears from the output entirely instead of showing up as zero or an error. Today I'm not leaving that as a claim. I reproduced it and watched it happen.

## 실제로 재현해보기
## Reproducing it for real

`int_order_amounts.sql`의 핵심 로직만 떼어내서, 아주 작은 DuckDB 데이터베이스에 그대로 옮겨봤어요. 주문은 2건, 주문상품은 1건만 넣었어요 — `O2`에는 일부러 주문상품을 하나도 안 붙였어요. 소스가 실제로 빈 주문을 보냈거나, 주문상품 적재가 실패했거나, 주문상품이 주문보다 늦게 도착한 상황을 흉내 낸 거예요.

I pulled the core logic of `int_order_amounts.sql` out into a minimal DuckDB database. Two orders, one order item — `O2` deliberately has no order item attached, simulating a source that genuinely sent an empty order, a failed item ingestion, or items arriving after the order itself.

```sql
create table stg_orders as
select * from (values
    ('O1', 'C1', 'completed', TIMESTAMP '2026-08-01', TIMESTAMP '2026-08-01'),
    ('O2', 'C2', 'completed', TIMESTAMP '2026-08-02', TIMESTAMP '2026-08-02')
) as t(order_id, customer_id, order_status, ordered_at, updated_at);

-- O2 has no matching row here
create table stg_order_items as
select * from (values
    ('OI1', 'O1', 2, 10.00, 0.00, 20.00)
) as t(order_item_id, order_id, quantity, list_price, discount_amount, item_net_amount);

select
  o.order_id, o.customer_id, o.order_status, o.ordered_at, o.updated_at,
  sum(i.quantity * i.list_price) as gross_product_amount
from stg_orders o
join stg_order_items i using (order_id)
group by 1, 2, 3, 4, 5;
```

이걸 실제로 실행한 결과예요.

Here's what actually happened when I ran it:

```text
Rows in stg_orders: 2
Rows out of int_order_amounts-equivalent query: 1
Order IDs in output: ['O1']
```

`stg_orders`에는 분명히 주문 2건이 있는데, 결과에는 `O1` 딱 하나만 남았어요. `O2`는 에러도 안 뜨고, 경고도 없이, 그냥 조용히 사라졌어요. 이게 코드 리뷰가 말한 "silently disappear"가 정확히 뜻하는 거예요 — 로그를 아무리 봐도 뭔가 빠졌다는 신호 자체가 없어요.

`stg_orders` clearly has two orders, but only `O1` survives into the output. `O2` didn't error, didn't warn — it just quietly vanished. This is exactly what "silently disappear" means in the code review: there's no signal anywhere in the logs that something went missing.

## 왜 이게 "그냥 버그"보다 더 나쁜가
## Why this is worse than an ordinary bug

일반적인 버그는 대체로 뭔가 잘못됐다는 신호를 남겨요 — 에러 메시지, 실패한 테스트, 이상한 숫자 같은 것들이요. 그런데 이 문제는 신호를 전혀 안 남겨요. `mart_daily_commerce_kpi`를 보는 사람 입장에서는, 그 주문이 원래부터 존재하지 않았던 것과 지금 조용히 빠진 것 사이에 아무런 차이가 없어요. 매출이 실제보다 적게 잡혀도, 숫자 자체는 여전히 "그럴듯하게" 보여요 — 어색하게 튀지 않으니까 누구도 의심하지 않아요.

An ordinary bug usually leaves a signal — an error message, a failing test, a number that looks off. This one leaves nothing. From the point of view of someone reading `mart_daily_commerce_kpi`, there's no difference between "this order never existed" and "this order just silently dropped out." Revenue comes in lower than it should, but the number still looks plausible — it doesn't spike or dip in a way that would make anyone suspicious.

이 프로젝트의 47개 데이터 테스트 중 어떤 것도 이 문제를 잡아내지 못해요. 왜냐하면 테스트들은 대부분 "존재하는 행이 올바른 값을 갖는가"를 확인하는데, 이 문제는 애초에 행 자체가 존재하지 않게 만들거든요. 존재하지 않는 행을 검사하는 테스트를 쓰기는 훨씬 더 어려워요.

None of the project's 47 data tests catch this, because most of them check "does the row that exists have the correct value?" — and this problem prevents the row from existing in the first place. Testing for a row that isn't there is a fundamentally harder thing to write a test for.

## 가장 작은 수정
## The smallest fix

수정 자체는 크지 않아요. inner join을 left join으로 바꾸고, `coalesce`로 없는 금액을 0으로 채우고, 몇 개의 주문상품이 실제로 합산됐는지 보여주는 카운트 컬럼을 하나 추가하면 돼요.

The fix itself is small. Change the inner join to a left join, `coalesce` the missing amounts to 0, and add a count column that shows how many order items were actually summed.

```sql
select
  o.order_id, o.customer_id, o.order_status, o.ordered_at, o.updated_at,
  cast(coalesce(sum(i.quantity * i.list_price), 0) as decimal(18,2)) as gross_product_amount,
  cast(coalesce(sum(i.discount_amount), 0) as decimal(18,2)) as discount_amount,
  cast(coalesce(sum(i.item_net_amount), 0) as decimal(18,2)) as ordered_net_amount,
  count(i.order_item_id) as item_count
from stg_orders o
left join stg_order_items i using (order_id)
group by 1, 2, 3, 4, 5
```

같은 데이터로 이 버전을 실행한 결과는 이래요.

Running this version against the same data:

```text
Rows out with left join fix: 2
('O2', 'C2', 'completed', 2026-08-02, 2026-08-02, 0.00, 0.00, 0.00, 0)
('O1', 'C1', 'completed', 2026-08-01, 2026-08-01, 20.00, 0.00, 20.00, 1)
```

이제 `O2`가 결과에 남아요 — 0원짜리 금액과 `item_count = 0`이라는, 눈에 보이는 신호와 함께요. 이 카운트 컬럼이 핵심이에요. 이게 있으면 "이 주문은 정말로 상품이 없는 주문이다"와 "이 주문은 상품 데이터가 아직 안 왔거나 누락됐다"를 구분할 수 있는 테스트(예를 들어 `item_count = 0`인 행이 너무 많으면 실패하는 싱귤러 테스트)를 만들 수 있어요. 코드 리뷰가 제안한 방향 그대로예요 — 조용히 0으로 마무리하는 게 아니라, 누락을 명시적인 에러 상태로 드러내는 거예요.

Now `O2` survives — with a visible signal: zero amounts and `item_count = 0`. That count column is the important part. With it, you can write a test that distinguishes "this order genuinely has no items" from "this order's item data is missing or delayed" (for example, a singular test that fails if too many rows show `item_count = 0`). This is exactly the direction the code review recommended — not silently finalizing to zero, but exposing the gap as an explicit, testable error state.

## 이게 증명하는 것과 증명하지 않는 것
## What this proves, and what it doesn't

이 재현은 두 가지를 실제로 확인해줘요. 첫째, 문제가 실재한다는 것 — 추측이나 코드를 읽고 추론한 게 아니라, 실제로 두 개의 주문을 넣고 하나가 사라지는 걸 봤어요. 둘째, 제안된 수정이 실제로 작동한다는 것 — 똑같은 데이터로 두 번째 쿼리를 실행해서 두 주문이 모두 살아남는 걸 확인했어요.

This reproduction actually confirms two things. First, that the problem is real — not a guess or an inference from reading the code, but an actual run with two orders where one vanished. Second, that the proposed fix actually works — the same data, run through the second query, produces both orders intact.

이게 증명하지 않는 건, 실제 운영 환경에서 이런 상황이 얼마나 자주 일어나는가예요. 이 프로젝트는 합성 데이터를 쓰기 때문에, 진짜 소스 시스템에서 주문상품 없는 주문이 얼마나 자주 발생하는지는 알 수 없어요. 그건 이 코드가 아니라 실제로 연결될 소스 시스템의 특성에 달린 문제예요.

What it doesn't prove is how often this actually happens in a real production source. This project uses synthetic data, so how frequently a real source system produces an order with no items is unknown — that depends on the source system this would eventually connect to, not on this code.

## 정리
## Summary

- 실제로 재현: 주문상품이 없는 주문 하나가 `int_order_amounts.sql`의 inner join에서 조용히 사라진다 (2건 중 1건만 결과에 남음).
- Reproduced for real: an order with no order items silently disappears from `int_order_amounts.sql`'s inner join (only 1 of 2 orders survives).
- 이 문제가 위험한 이유: 에러도, 경고도, 테스트 실패도 없이 매출이 조용히 낮게 잡힌다.
- Why it matters: no error, no warning, no failing test — revenue is silently understated.
- 검증된 수정: left join + coalesce + item_count 컬럼으로, 누락을 눈에 보이는 상태로 바꾼다.
- Verified fix: a left join plus `coalesce` plus an `item_count` column turns the gap into a visible, testable state.

---

*이 글은 `docs/annual-content-roadmap.md`의 1주차 Day3(2편 중 2편)를 다루는 초안이며, `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab/docs/CODE_REVIEW.md`의 Medium 이슈를 실제로 재현한 결과를 근거로 작성했습니다. 본문의 모든 수치는 이 세션에서 DuckDB로 직접 실행해 확인한 값입니다. 아직 발행되지 않았고, Blogspot 게시와 GitHub push는 매번 사람 승인 후 진행합니다.*

*This post is a draft covering Week 1, Day 3 (2 of 2) of `docs/annual-content-roadmap.md`, based on an actual reproduction of the Medium-severity finding in `Git_portfolio/data-portfolio/projects/commerce-analytics-engineering-lab/docs/CODE_REVIEW.md`. Every number in this post was verified by running the queries directly against DuckDB in this session. It has not been published yet — actual publishing to Blogspot and any GitHub push happen only after human approval. Local copy: `docs/blogspot-en-data-engineer-posts/day03-2-silent-order-drop-inner-join-ko-en.md`, reproduction script: `docs/blogspot-en-data-engineer-posts/repro_inner_join_gap.py`*
