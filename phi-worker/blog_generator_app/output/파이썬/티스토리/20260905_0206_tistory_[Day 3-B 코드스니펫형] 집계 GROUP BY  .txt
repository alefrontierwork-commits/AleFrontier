## 1. 서론 / Introduction

`GROUP BY`, `HAVING` 쿼리는 주문·매출 데이터를 “월별, 카테고리별로 묶은 뒤 이상한 결과만 찾는” 실무 분석의 출발점이에요. 2026년 기준으로 파이썬은 SQL 결과를 자동 검증하고 리포트로 만드는 데이터 업무 생태계의 핵심 도구예요.

혹시 매출 합계는 늘었는데 특정 카테고리의 취소율이 급증한 상황을 놓친 적 있으세요? 행 단위 데이터만 보면 보이지 않던 문제도 그룹별 기준을 만들면 바로 드러나요. 이 글에서는 월별·카테고리별 매출 이상 징후를 찾는 재사용 가능한 SQL 쿼리 15개를 남겨둘게요. 복잡해 보여도 기준을 분리하면 충분히 관리할 수 있어요.

> 이 글에서 배울 내용:
> - `WHERE`와 `HAVING`을 분리하는 판단 기준
> - 취소·NULL·중복 주문을 포함한 안전한 매출 집계
> - 월별·카테고리별 이상 징후를 찾는 실무 SQL 15개
> - 파이썬으로 결과를 검증하는 기준과 실패 수정법

---

## 2. 본론1: 개념 설명 / Main Part 1: Concept explanation

### GROUP BY와 HAVING이 필요한 이유

집계는 많은 주문을 하나의 의사결정 단위로 줄이는 작업이에요. 쉽게 말하면 영수증 수만 장을 부서별 월간 요약표로 바꾸는 일과 같아요. `GROUP BY`는 같은 월과 카테고리를 한 묶음으로 만들어요. `HAVING`은 묶음이 만들어진 뒤 기준 미달 그룹을 제외해요. 그래서 “주문이 30건 이상이면서 취소율이 10%를 넘는 카테고리”처럼 실무적인 조건을 표현할 수 있어요.

SQL 편집기는 VS Code에서 열 수 있어요. ① 화면 왼쪽 세로 사이드바 → [탐색기] 아이콘(문서 두 장 모양) 클릭 → ② `.sql` 파일 선택 → ③ 화면 가운데 편집기에 쿼리를 붙여 넣으면 돼요. 데이터베이스 확장 프로그램을 사용한다면 화면 왼쪽 사이드바 → 데이터베이스 아이콘 → 연결 이름 선택 → [New Query]를 눌러 실행 창을 열 수 있어요.

### WHERE와 HAVING의 실행 시점 차이

`WHERE`는 그룹을 만들기 전에 행을 줄여요. 반대로 `HAVING`은 집계 결과가 나온 뒤 그룹을 줄여요. 창고에서 불량 주문을 먼저 빼는 일이 `WHERE`라면, 월간 집계표에서 목표 미달 팀만 고르는 일이 `HAVING`이에요. 그래서 `WHERE SUM(amount) > 100000`처럼 집계 함수를 쓰면 대부분의 DB에서 오류가 나요. 아직 `SUM` 결과가 계산되지 않았기 때문이에요.

성능 관점에서도 먼저 `WHERE`로 기간과 유효 상태를 좁히는 편이 좋아요. 예를 들어 최근 90일만 분석한다면 `WHERE ordered_at >= DATE '2026-06-01'` 같은 조건을 먼저 적용해요. 그다음 `HAVING COUNT(*) >= 30`으로 분석 신뢰도가 낮은 소규모 그룹을 제외해요. 이 순서가 스캔 행 수와 집계 비용을 함께 줄여줘요.

### 집계 기준을 설계하는 법: COUNT, SUM, AVG, CASE WHEN

집계 함수는 숫자를 만들지만, 실무 기준은 `CASE WHEN`이 완성해요. `CASE WHEN`은 조건에 따라 값을 나누는 SQL 문법이에요. 쉽게 말하면 주문마다 “정상”, “취소”, “환불”, “의심” 스티커를 붙이는 방식이에요. `SUM(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END)`으로 취소 건수를 만들 수 있어요. 매출 분석에서는 `COUNT(*)` 하나만 보고 결론 내리지 않는 이유도 여기에 있어요.

`COUNT(*)`는 행 수를 세고, `COUNT(customer_id)`는 NULL이 아닌 고객 ID만 세요. `SUM(net_amount)`는 매출 합계를 구해요. `AVG(net_amount)`는 주문당 평균 매출을 보여줘요. 다만 평균은 고액 주문 한 건에 쉽게 흔들리므로 최소 주문 건수 조건과 함께 봐야 해요.

### NULL·중복·취소 데이터에서 생기는 오집계

주문 테이블에는 NULL, 중복 적재, 취소 주문이 흔히 섞여 있어요. NULL은 값이 비어 있는 상태예요. 예를 들어 `SUM(quantity * unit_price)`는 둘 중 하나가 NULL이면 결과가 NULL이 될 수 있어요. 그래서 금액 컬럼은 `COALESCE(net_amount, 0)`로 안전하게 처리하는 편이 좋아요.

중복 주문은 매출을 두 배로 부풀릴 수 있어요. `order_id`가 주문 단위로 유일한지 먼저 확인해야 해요. 주문 상세 행 테이블이라면 상품 행 수가 주문 건수가 아니므로 `COUNT(DISTINCT order_id)`를 써야 해요. 취소 주문도 매출에서 제외할지, 취소율 계산에는 포함할지 기준을 문서화해야 결과가 흔들리지 않아요.

### 인덱스와 집계 비용을 판단하는 방법

대용량 테이블에서 `GROUP BY`는 정렬 또는 해시 집계 비용을 만들어요. 해시 집계는 그룹을 메모리에 보관하는 방식이에요. 분석 범위를 줄이는 `ordered_at`, 상태를 거르는 `status`, 그룹 기준인 `category`를 함께 고려해야 해요. PostgreSQL이라면 예를 들어 `(ordered_at, status, category)` 복합 인덱스를 검토할 수 있어요.

하지만 인덱스는 무조건 많이 만들수록 좋지 않아요. 주문 입력과 수정 비용이 늘어나기 때문이에요. 먼저 실행 계획을 확인해 보세요. ① SQL 편집기 화면 가운데 쿼리 앞에 `EXPLAIN ANALYZE` 입력 → ② 상단 실행 버튼 [Run] 클릭 → ③ 전체 테이블 스캔과 실제 처리 행 수를 확인하면 돼요. 기간 필터를 적용했는데도 지나치게 많은 행을 읽는다면 인덱스나 파티셔닝을 검토할 시점이에요.

---

## 3. 본론2: 실제 연습 1개 / Main Part 2: exactly ONE practical exercise

### 실무 문제: 월별·카테고리별 매출 이상 징후 탐지 방법

여기서 결과가 이상하게 크게 나오거나 취소율이 0%로만 나오는 분들이 분명히 계실 거예요. 저도 주문 상세 테이블을 주문 테이블처럼 세어서 주문 건수가 부풀었던 적이 있어요. 원인은 집계 단위와 데이터 품질 기준을 정하지 않은 채 `GROUP BY`부터 쓴 것이었어요. 해결은 분석 대상 행을 먼저 정리하고, 주문 수·매출·취소율·전월 비교를 같은 기준으로 계산하는 거예요.

입력 테이블은 `orders`라고 가정할게요.

| 컬럼 | 예시 | 용도 |
|---|---|---|
| `order_id` | ORD-10001 | 주문 식별자 |
| `ordered_at` | 2026-08-03 10:20:00 | 주문 일시 |
| `category` | Office | 상품 카테고리 |
| `status` | paid, cancelled, refunded | 주문 상태 |
| `net_amount` | 48000 | 할인 후 매출 |
| `customer_id` | C-2001 | 고객 식별자 |

기대 결과는 “주문 30건 이상인 월·카테고리 중 매출 급감, 취소율 급증, 평균 주문금액 이상을 보이는 그룹”이에요. 아래 15개 쿼리는 PostgreSQL 문법 기준이에요. 다른 DB를 쓴다면 날짜 함수만 환경에 맞게 바꾸면 돼요.

### 오류 재현: WHERE에 SUM을 넣었을 때

아래 쿼리는 오류가 나요.

```sql
SELECT category, SUM(net_amount) AS revenue
FROM orders
WHERE SUM(net_amount) > 100000
GROUP BY category;
```

`WHERE`는 주문 행을 거를 때 실행돼요. `SUM(net_amount)`는 그룹을 만든 뒤에 계산돼요. 그래서 이 조건은 `HAVING`으로 옮겨야 해요.

```sql
SELECT category, SUM(net_amount) AS revenue
FROM orders
GROUP BY category
HAVING SUM(net_amount) > 100000;
```

### 실습 단계: 분석용 쿼리 파일 만들기

① VS Code 화면 왼쪽 사이드바 → [탐색기] 아이콘(문서 두 장 모양) 클릭 → ② 프로젝트 폴더에서 마우스 오른쪽 버튼 클릭 → [새 파일] 선택 → ③ `monthly_category_anomaly.sql` 입력 후 [Enter]를 누르세요.

④ 화면 가운데 편집기에 아래 쿼리 1번부터 15번까지 붙여 넣으세요.  
⑤ 화면 왼쪽 사이드바 → 데이터베이스 아이콘 선택 → 연결할 데이터베이스 클릭 → ⑥ 화면 가운데 SQL 파일에서 실행할 쿼리를 선택한 뒤 상단 오른쪽 [Run] 버튼(재생 삼각형 모양)을 클릭하세요.  
⑦ 결과 표에서 `month_start`, `category`, `revenue`, `cancel_rate_pct`를 확인하세요.  
⑧ 마지막으로 파이썬 검증 코드를 실행해 SQL 결과와 원본 합계가 맞는지 확인하세요.

### 재사용 가능한 GROUP BY / HAVING 쿼리 15개

#### 1. 분석 기간의 원본 행 수 확인

```sql
SELECT COUNT(*) AS total_rows
FROM orders
WHERE ordered_at >= DATE '2026-06-01'
  AND ordered_at < DATE '2026-09-01';
```

#### 2. 주문 ID 중복 확인

```sql
SELECT order_id, COUNT(*) AS duplicate_count
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1;
```

#### 3. 상태별 행 수와 매출 확인

```sql
SELECT
  status,
  COUNT(*) AS row_count,
  SUM(COALESCE(net_amount, 0)) AS revenue
FROM orders
GROUP BY status
ORDER BY row_count DESC;
```

#### 4. NULL 금액 데이터 확인

```sql
SELECT COUNT(*) AS null_amount_rows
FROM orders
WHERE net_amount IS NULL;
```

#### 5. 월별 전체 매출 집계

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  SUM(COALESCE(net_amount, 0)) AS revenue
FROM orders
WHERE status = 'paid'
GROUP BY 1
ORDER BY 1;
```

#### 6. 월별·카테고리별 정상 주문 수

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  COUNT(DISTINCT order_id) AS paid_orders
FROM orders
WHERE status = 'paid'
GROUP BY 1, 2
ORDER BY 1, 2;
```

#### 7. 월별·카테고리별 정상 매출

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  SUM(COALESCE(net_amount, 0)) AS revenue
FROM orders
WHERE status = 'paid'
GROUP BY 1, 2
ORDER BY 1, 2;
```

#### 8. 조건부 집계로 취소 건수 계산

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  COUNT(DISTINCT order_id) AS total_orders,
  COUNT(DISTINCT order_id) FILTER (WHERE status = 'cancelled') AS cancelled_orders
FROM orders
GROUP BY 1, 2;
```

#### 9. 취소율 계산

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  ROUND(
    100.0 * COUNT(DISTINCT order_id) FILTER (WHERE status = 'cancelled')
    / NULLIF(COUNT(DISTINCT order_id), 0),
    2
  ) AS cancel_rate_pct
FROM orders
GROUP BY 1, 2;
```

#### 10. 최소 주문 30건 이상 그룹만 남기기

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  COUNT(DISTINCT order_id) AS total_orders
FROM orders
GROUP BY 1, 2
HAVING COUNT(DISTINCT order_id) >= 30;
```

#### 11. 평균 주문금액 계산

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  ROUND(AVG(net_amount) FILTER (WHERE status = 'paid'), 2) AS avg_paid_order_amount
FROM orders
GROUP BY 1, 2;
```

#### 12. 고액 주문 비중 계산

```sql
SELECT
  DATE_TRUNC('month', ordered_at)::date AS month_start,
  category,
  ROUND(
    100.0 * COUNT(DISTINCT order_id) FILTER (
      WHERE status = 'paid' AND net_amount >= 100000
    ) / NULLIF(COUNT(DISTINCT order_id) FILTER (WHERE status = 'paid'), 0),
    2
  ) AS high_value_order_pct
FROM orders
GROUP BY 1, 2;
```

#### 13. 전월 매출 비교용 집계

```sql
WITH monthly_revenue AS (
  SELECT
    DATE_TRUNC('month', ordered_at)::date AS month_start,
    category,
    SUM(net_amount) FILTER (WHERE status = 'paid') AS revenue
  FROM orders
  GROUP BY 1, 2
)
SELECT
  month_start,
  category,
  revenue,
  LAG(revenue) OVER (
    PARTITION BY category
    ORDER BY month_start
  ) AS previous_month_revenue
FROM monthly_revenue;
```

#### 14. 전월 대비 매출 증감률 계산

```sql
WITH monthly_revenue AS (
  SELECT
    DATE_TRUNC('month', ordered_at)::date AS month_start,
    category,
    SUM(net_amount) FILTER (WHERE status = 'paid') AS revenue
  FROM orders
  GROUP BY 1, 2
),
comparison AS (
  SELECT
    month_start,
    category,
    revenue,
    LAG(revenue) OVER (
      PARTITION BY category ORDER BY month_start
    ) AS previous_month_revenue
  FROM monthly_revenue
)
SELECT
  month_start,
  category,
  revenue,
  previous_month_revenue,
  ROUND(
    100.0 * (revenue - previous_month_revenue)
    / NULLIF(previous_month_revenue, 0),
    2
  ) AS revenue_change_pct
FROM comparison;
```

#### 15. 최종 이상 징후 탐지 쿼리

```sql
WITH monthly_category AS (
  SELECT
    DATE_TRUNC('month', ordered_at)::date AS month_start,
    category,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT order_id) FILTER (WHERE status = 'cancelled') AS cancelled_orders,
    SUM(COALESCE(net_amount, 0)) FILTER (WHERE status = 'paid') AS revenue,
    AVG(net_amount) FILTER (WHERE status = 'paid') AS avg_paid_order_amount
  FROM orders
  WHERE ordered_at >= DATE '2026-06-01'
    AND ordered_at < DATE '2026-09-01'
  GROUP BY 1, 2
),
comparison AS (
  SELECT
    *,
    LAG(revenue) OVER (
      PARTITION BY category ORDER BY month_start
    ) AS previous_month_revenue
  FROM monthly_category
)
SELECT
  month_start,
  category,
  total_orders,
  revenue,
  ROUND(
    100.0 * cancelled_orders / NULLIF(total_orders, 0),
    2
  ) AS cancel_rate_pct,
  ROUND(avg_paid_order_amount, 2) AS avg_paid_order_amount,
  ROUND(
    100.0 * (revenue - previous_month_revenue)
    / NULLIF(previous_month_revenue, 0),
    2
  ) AS revenue_change_pct
FROM comparison
WHERE total_orders >= 30
  AND (
    100.0 * cancelled_orders / NULLIF(total_orders, 0) >= 10
    OR 100.0 * (revenue - previous_month_revenue)
       / NULLIF(previous_month_revenue, 0) <= -20
  )
ORDER BY month_start DESC, cancel_rate_pct DESC;
```

### 결과 예시와 해석

| month_start | category | total_orders | revenue | cancel_rate_pct | revenue_change_pct |
|---|---:|---:|---:|---:|---:|
| 2026-08-01 | Office | 84 | 3,120,000 | 13.10 | -24.80 |
| 2026-08-01 | Home | 46 | 1,980,000 | 4.35 | -22.40 |

`Office`는 취소율과 매출 하락을 동시에 만족해 우선 조사 대상이에요. `Home`은 취소율은 낮지만 매출이 크게 줄었어요. 이런 경우 재고 부족, 광고 중단, 가격 변경 같은 운영 이벤트를 함께 확인해야 해요. 쿼리는 이상을 발견할 뿐이고, 원인을 단정하지는 않아요.

### 파이썬으로 검증하는 방법

아래 코드는 SQL에서 계산한 정상 결제 매출이 원본 데이터 기준 합계와 같은지 확인해요. `result_df`에는 쿼리 7번 결과를 넣고, `orders_df`에는 원본 주문 데이터를 넣는다고 가정할게요.

```python
import pandas as pd

orders_df["ordered_at"] = pd.to_datetime(orders_df["ordered_at"])
orders_df["month_start"] = orders_df["ordered_at"].dt.to_period("M").dt.to_timestamp()

expected = (
    orders_df.loc[orders_df["status"].eq("paid")]
    .groupby(["month_start", "category"], dropna=False)["net_amount"]
    .sum()
    .reset_index(name="expected_revenue")
)

checked = result_df.merge(
    expected,
    on=["month_start", "category"],
    how="outer"
).fillna(0)

checked["difference"] = checked["revenue"] - checked["expected_revenue"]

assert checked["difference"].abs().max() < 0.01, checked
print("검증 통과: SQL 집계와 원본 집계가 일치합니다.")
```

검증 기준은 세 가지예요.

- SQL 정상 매출 합계와 파이썬 원본 집계 차이가 `0.01` 미만이어야 해요.
- `total_orders`는 주문 상세 행 수가 아니라 고유 `order_id` 기준이어야 해요.
- 이상 징후 그룹은 최소 30건 이상 주문이라는 신뢰도 기준을 통과해야 해요.

결과가 맞지 않으면 먼저 `status` 값의 실제 종류를 확인하세요. `cancelled`, `Canceled`, `취소`처럼 값이 섞여 있으면 조건부 집계가 누락돼요. 그다음 `order_id`가 주문 단위인지 주문상품 단위인지 확인하세요. 마지막으로 시간대 때문에 월 경계가 바뀌지 않았는지 `ordered_at`의 타임존을 점검하면 돼요.

### 핵심 내용 총정리

- `WHERE`는 집계 전 행을 줄이고, `HAVING`은 집계 후 그룹을 평가해요.
- 취소율은 `CASE WHEN` 또는 `FILTER` 기반 조건부 집계로 계산해요.
- 매출 이상은 최소 주문 수, 전월 대비 변화율, 취소율을 함께 봐야 해요.
- SQL 결과는 파이썬 원본 집계로 교차 검증해야 신뢰할 수 있어요.

---

## 4. FAQ: exactly 3 questions and answers

### Q1. WHERE에서 집계 함수 조건을 쓰면 왜 오류가 나며, 언제 HAVING으로 옮겨야 하나요?

`WHERE`는 데이터베이스가 개별 주문 행을 읽을 때 적용하는 조건이에요.  
이 시점에는 아직 카테고리별 `SUM`, `COUNT`, `AVG`가 계산되지 않았어요.  
그래서 `WHERE SUM(net_amount) > 100000`은 사용할 수 없어요.  
`GROUP BY`로 그룹을 만든 뒤 평가해야 하는 조건은 `HAVING SUM(net_amount) > 100000`처럼 작성하세요.  
VS Code에서는 화면 가운데 SQL 편집기에서 조건을 수정한 뒤 상단 오른쪽 [Run] 버튼(재생 삼각형 모양)을 다시 눌러 결과를 비교하면 돼요.  
기간, 상태, 테스트 주문 제외처럼 행 자체를 거르는 기준은 계속 `WHERE`에 두는 편이 성능에도 유리해요.  

### Q2. GROUP BY 결과의 건수나 매출 합계가 원본 데이터와 다를 때 무엇부터 검증해야 하나요?

가장 먼저 집계 단위를 확인해야 해요.  
주문 상세 테이블이라면 한 주문에 상품 행이 여러 개 있을 수 있어요.  
이 경우 `COUNT(*)`는 주문 수가 아니라 상세 행 수예요.  
주문 수가 필요하다면 `COUNT(DISTINCT order_id)`를 써야 해요.  
화면 왼쪽 사이드바 → 데이터베이스 아이콘 → 연결 선택 → [New Query]에서 쿼리 2번을 실행해 중복 `order_id`도 함께 확인하세요.  
그다음 NULL 금액, 취소 상태 표기, 환불 처리 방식이 SQL과 파이썬 검증 코드에서 동일한지 맞추면 돼요.  

### Q3. 대용량 주문 테이블에서 GROUP BY와 HAVING 쿼리 속도를 개선하려면 어떤 인덱스와 필터 전략이 효과적인가요?

먼저 최근 3개월처럼 분석 기간을 `WHERE`에서 제한하세요.  
필터가 없는 `GROUP BY`는 필요하지 않은 과거 데이터까지 읽게 만들어요.  
자주 쓰는 조건이 `ordered_at`, `status`, `category`라면 데이터 분포를 확인한 뒤 복합 인덱스 후보를 검토할 수 있어요.  
다만 인덱스는 주문 생성과 수정 비용을 높일 수 있으므로 무작정 추가하면 안 돼요.  
화면 가운데 SQL 편집기에서 쿼리 앞에 `EXPLAIN ANALYZE`를 붙이고, 상단 오른쪽 [Run] 버튼을 눌러 실제 읽은 행 수와 실행 시간을 확인하세요.  
대량 분석이 반복된다면 월별 집계 테이블이나 머티리얼라이즈드 뷰처럼 미리 계산한 결과를 운영 환경에 두는 방법도 효과적이에요.  

---

## 5. 결론 / Conclusion

실무에서 `GROUP BY`와 `HAVING`은 단순히 합계를 구하는 문법이 아니에요. 데이터 품질 기준을 정하고, 분석 신뢰도를 확보하고, 이상 징후를 운영 행동으로 연결하는 도구예요. 특히 취소·중복·NULL 데이터를 먼저 의심하고, SQL 결과를 파이썬으로 교차 검증하는 습관이 중요해요.

이 글의 쿼리 15개는 주문·매출 데이터에 맞춰 복사한 뒤 기간, 상태, 임계값만 바꿔 바로 재사용할 수 있어요. 이 글이 도움이 됐다면 북마크해두세요! 다음 글에서는 파이썬 `pandas`로 SQL 집계 결과를 자동 검증하고 이상 카테고리 리포트를 만드는 방법을 다룰 예정이에요. 막히는 부분이 있으면 댓글로 남겨주시면 같이 해결해봐요!