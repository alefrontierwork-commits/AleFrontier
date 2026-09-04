## 1. 서론 / Introduction

혹시 주문 데이터를 집계했는데 매출이 두 배로 보이거나, 조건을 잘못 걸어 필요한 카테고리까지 사라진 적 있으세요? `GROUP BY`, `HAVING`은 주문·매출 데이터를 신뢰할 수 있는 지표로 바꾸는 핵심 SQL 문법이에요. 파이썬 카테고리에서 SQL을 다루는 이유는 `pandas.read_sql()`이나 SQLAlchemy로 데이터를 가져오기 전에, 데이터베이스에서 비용 효율적으로 필요한 집계 결과를 만드는 일이 많기 때문이에요.

2026년 기준으로 분석 업무에서는 “어떻게 묶을까”와 “어떤 그룹을 제외할까”가 결과 품질을 좌우해요. 원본 수백만 건을 파이썬으로 모두 옮겨 계산하는 대신, 데이터베이스에서 먼저 집계하면 전송량과 메모리 사용량도 줄일 수 있거든요. 복잡해 보이지만, 필터 위치만 분명히 잡으면 재사용 가능한 분석 쿼리를 만들 수 있어요.

> **이 글에서 배울 내용:**  
> 주문·카테고리·고객 단위로 묶는 15개 SQL 패턴, `WHERE`와 `HAVING`의 구분법, 그리고 월별 성장 후보 카테고리를 찾는 검증 가능한 실무 쿼리예요.

---

## 2. 본론1: 개념 설명 / Main Part 1: Concept explanation

### GROUP BY와 집계 함수 완전 정복: “행”을 “판단 가능한 그룹”으로 바꾸는 법

집계가 필요한 이유는 주문 한 건씩 보는 방식으로는 월별 성과를 판단하기 어렵기 때문이에요. `GROUP BY`는 같은 기준을 가진 행을 하나의 묶음으로 만들어요. 쉽게 말하면 영수증 더미를 월별, 카테고리별 바구니에 나눠 담는 작업이에요. 그다음 `COUNT`, `SUM`, `AVG` 같은 집계 함수로 바구니별 숫자를 계산해요. `COUNT(*)`는 행 수를 세고, `SUM(amount)`는 금액을 더하며, `AVG(amount)`는 평균을 구해요.

```sql
-- 쿼리 1: 전체 주문 수
SELECT COUNT(*) AS order_rows
FROM orders;

-- 쿼리 2: 전체 매출
SELECT SUM(order_amount) AS total_revenue
FROM orders;

-- 쿼리 3: 카테고리별 주문 건수와 매출
SELECT
  category,
  COUNT(*) AS order_count,
  SUM(order_amount) AS revenue
FROM orders
GROUP BY category;

-- 쿼리 4: 카테고리별 평균 주문금액
SELECT
  category,
  AVG(order_amount) AS avg_order_amount
FROM orders
GROUP BY category;
```

SQL 실행은 사용하는 도구의 쿼리 편집기에서 하면 돼요. 예를 들어 DBeaver라면 화면 왼쪽 데이터베이스 탐색기 → 대상 데이터베이스 우클릭 → [SQL 편집기] → [새 SQL 스크립트]를 선택해요. 화면 가운데 편집기에 쿼리를 붙여 넣은 뒤, 상단 도구 모음 → [SQL 실행] 버튼(재생 삼각형 모양)을 클릭하면 돼요.

### WHERE와 HAVING 차이: 필터를 놓는 위치가 비용과 결과를 바꿔요

이 구분이 필요한 이유는 필터 위치 하나로 결과가 틀어지거나 쿼리 비용이 커질 수 있기 때문이에요. `WHERE`는 그룹을 만들기 전 원본 행을 거르는 조건이에요. `HAVING`은 그룹을 만든 후 집계 결과를 거르는 조건이에요. 비유하면 `WHERE`는 불량 영수증을 바구니에 담기 전에 치우는 일이고, `HAVING`은 바구니별 합계를 본 뒤 기준 미달 바구니를 제외하는 일이에요.

```sql
-- 쿼리 5: 취소 주문을 제외한 카테고리별 매출
SELECT
  category,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY category;

-- 쿼리 6: 매출 1,000,000원 이상 카테고리만 조회
SELECT
  category,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY category
HAVING SUM(order_amount) >= 1000000;

-- 쿼리 7: 잘못된 예시
-- SUM(order_amount)는 집계 전 WHERE에서 사용할 수 없어요.
SELECT category, SUM(order_amount)
FROM orders
WHERE SUM(order_amount) >= 1000000
GROUP BY category;
```

`order_status = 'paid'`처럼 행마다 바로 판단 가능한 조건은 `WHERE`에 둬야 해요. `SUM(order_amount) >= 1000000`처럼 그룹 전체를 계산해야 알 수 있는 조건은 `HAVING`에 둬야 해요. 이 원칙은 인덱스 활용에도 유리해요. 데이터베이스가 먼저 읽을 행 수를 줄일 수 있기 때문이에요.

### 날짜·다중 컬럼 GROUP BY 하는 법: 분석 단위를 먼저 정해요

집계 전에 필요한 것은 SQL 문법보다 분석 단위예요. “월별 매출”인지, “월별 카테고리 매출”인지에 따라 `GROUP BY` 컬럼이 달라져요. 월만 묶으면 전체 흐름을 보고, 월과 카테고리를 함께 묶으면 어떤 제품군이 성과를 냈는지 볼 수 있어요. 같은 월이라도 카테고리가 다르면 별도 그룹이 되어야 해요. 이 기준이 모호하면 결과는 정확해도 의사결정에는 쓸 수 없어요.

```sql
-- 쿼리 8: 일별 매출
SELECT
  CAST(ordered_at AS DATE) AS order_date,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY CAST(ordered_at AS DATE);

-- 쿼리 9: 월별 매출
SELECT
  DATE_TRUNC('month', ordered_at) AS order_month,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY DATE_TRUNC('month', ordered_at);

-- 쿼리 10: 월별·카테고리별 매출
SELECT
  DATE_TRUNC('month', ordered_at) AS order_month,
  category,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY DATE_TRUNC('month', ordered_at), category;

-- 쿼리 11: 월별·카테고리별 고유 고객 수
SELECT
  DATE_TRUNC('month', ordered_at) AS order_month,
  category,
  COUNT(DISTINCT customer_id) AS unique_customers
FROM orders
WHERE order_status = 'paid'
GROUP BY DATE_TRUNC('month', ordered_at), category;
```

위 문법은 PostgreSQL 기준이에요. MySQL이라면 `DATE_FORMAT(ordered_at, '%Y-%m-01')` 같은 월 추출 함수를 사용해요. 실무에서는 사용 중인 데이터베이스 공식 문서에서 날짜 함수만 확인하면 나머지 구조는 같아요.

### NULL과 CASE 처리 방법: 빠진 값도 분석 규칙으로 관리해요

`NULL`은 값이 없다는 뜻이에요. 단순히 빈 문자열과 같다고 보면 안 돼요. 카테고리가 비어 있는 주문을 그룹에서 숨기면 전체 매출과 카테고리 합계가 맞지 않는 문제가 생겨요. 그래서 분석용 이름을 부여하거나, 품질 점검 대상으로 따로 분리하는 편이 안전해요. `CASE`는 조건에 따라 값을 바꾸는 SQL 표현식이에요.

```sql
-- 쿼리 12: NULL 카테고리를 '미분류'로 표시
SELECT
  COALESCE(category, '미분류') AS category_group,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY COALESCE(category, '미분류');

-- 쿼리 13: 평균 주문금액 기준으로 등급 만들기
SELECT
  category,
  AVG(order_amount) AS avg_order_amount,
  CASE
    WHEN AVG(order_amount) >= 100000 THEN '고객가치 높음'
    WHEN AVG(order_amount) >= 50000 THEN '관찰'
    ELSE '개선 대상'
  END AS value_segment
FROM orders
WHERE order_status = 'paid'
GROUP BY category;
```

`COALESCE(category, '미분류')`는 `category`가 `NULL`일 때만 `미분류`를 보여줘요. 이 방식은 결측치를 몰래 제거하지 않아요. 대신 데이터 품질 문제를 눈에 보이게 만들어 줘요.

### 성능을 고려한 GROUP BY 패턴: 집계 전에 읽는 행을 줄여요

대용량 테이블에서 집계가 느린 이유는 보통 너무 많은 행을 읽고, 너무 넓은 범위를 그룹화하기 때문이에요. 먼저 날짜와 상태를 `WHERE`에서 제한해요. 필요한 컬럼만 선택해요. 자주 쓰는 조건이라면 `ordered_at`, `order_status` 같은 컬럼의 인덱스와 실행 계획을 확인해요. 인덱스는 책의 색인처럼 필요한 범위를 빨리 찾도록 돕는 구조예요.

```sql
-- 쿼리 14: 분석 기간을 먼저 제한하는 패턴
SELECT
  category,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
  AND ordered_at >= DATE '2026-01-01'
  AND ordered_at < DATE '2026-04-01'
GROUP BY category;

-- 쿼리 15: 주문 수가 일정 기준 이상인 그룹만 남기기
SELECT
  category,
  COUNT(*) AS order_count,
  SUM(order_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
  AND ordered_at >= DATE '2026-01-01'
  AND ordered_at < DATE '2026-04-01'
GROUP BY category
HAVING COUNT(*) >= 10;
```

날짜 조건은 `BETWEEN`보다 반열린 구간을 권장해요. `>= 시작일`과 `< 다음 기간 시작일`을 쓰면 시·분·초가 있는 `timestamp` 컬럼에서도 마지막 날 데이터가 빠지지 않아요. 단, 실제 인덱스 설계는 데이터베이스 종류와 실행 계획을 보고 결정해야 해요.

---

## 3. 본론2: 실제 연습 1개 / Main Part 2: exactly ONE practical exercise

### 실무 문제: 월별 카테고리 매출에서 성장 후보 찾는 방법

여기서 결과가 이상하게 나오는 분들이 분명히 계실 거예요. 저도 처음에는 `HAVING`에 취소 주문 조건을 넣어서 매출이 뒤섞였고, 주문 상세 테이블을 조인한 뒤 매출이 부풀어 오른 적이 있어요. 이번 문제는 “유료 주문만 기준으로, 주문이 10건 이상이며 평균 주문금액이 기준 이상인 월별 카테고리”를 찾는 일이에요. 이 결과는 프로모션 후보 선정이나 카테고리별 상품 확장 우선순위에 바로 쓸 수 있어요.

입력 테이블은 아래처럼 가정해요.

| 컬럼 | 의미 | 예시 |
|---|---|---|
| `order_id` | 주문 식별자 | `O-1001` |
| `customer_id` | 고객 식별자 | `C-203` |
| `ordered_at` | 주문 시각 | `2026-03-12 14:10:00` |
| `category` | 상품 카테고리 | `생활용품` |
| `order_amount` | 주문 총액 | `78000` |
| `order_status` | 주문 상태 | `paid`, `cancelled` |

기대 출력은 이런 형태예요.

| order_month | category | order_count | unique_customers | revenue | avg_order_amount | candidate_status |
|---|---:|---:|---:|---:|---:|---|
| 2026-03-01 | 생활용품 | 18 | 16 | 1,620,000 | 90,000 | 성장 후보 |
| 2026-03-01 | 미분류 | 11 | 10 | 715,000 | 65,000 | 성장 후보 |

### 오류 재현: HAVING에 취소 주문 조건을 넣으면 생기는 문제

아래 쿼리는 얼핏 보기에 맞아 보여요. 하지만 `order_status`는 개별 주문의 상태예요. 그룹이 만들어진 뒤에 판단할 이유가 없어요.

```sql
SELECT
  category,
  SUM(order_amount) AS revenue
FROM orders
GROUP BY category
HAVING order_status = 'paid';
```

이 쿼리는 대부분의 데이터베이스에서 오류가 나거나, 의도하지 않은 결과를 만들어요. 원인은 `order_status`가 `GROUP BY`에 없고 집계 함수로 감싸져 있지도 않기 때문이에요. 해결은 취소 주문을 `WHERE`에서 먼저 제거하는 거예요.

### 재사용 SQL 구현 방법

① 화면 왼쪽 데이터베이스 탐색기 → 대상 연결 우클릭 → [SQL 편집기] 클릭 → [새 SQL 스크립트] 선택해요.  
② 화면 가운데 SQL 편집기 → 아래 쿼리 붙여 넣기 → `DATE '2026-03-01'`, 평균 기준 금액 `60000`을 업무 기준에 맞게 수정해요.  
③ 화면 상단 도구 모음 → [SQL 실행] 버튼(오른쪽을 향한 삼각형 모양) 클릭 → 결과 표가 화면 하단 결과 영역에 나타나는지 확인해요.  
④ 화면 하단 결과 영역 → `revenue` 열 제목 클릭 → 내림차순 정렬 아이콘을 선택해 우선 검토할 카테고리를 정해요.  
⑤ 화면 상단 메뉴 → [파일] → [다른 이름으로 저장] 클릭 → `monthly_category_growth_candidates.sql` 이름으로 저장해요.  
⑥ 파이썬에서 사용할 때는 프로젝트의 분석 노트북 또는 스크립트 상단 → `pandas.read_sql()` 호출 위치에 같은 쿼리를 넣고, 파라미터만 월별로 바꿔 실행해요.

```sql
-- PostgreSQL 기준
-- 목적: 월별 카테고리별 성장 후보를 찾는다.
-- 조건: paid 주문만 포함, 주문 10건 이상, 평균 주문금액 60,000원 이상

SELECT
  DATE_TRUNC('month', ordered_at)::date AS order_month,
  COALESCE(NULLIF(TRIM(category), ''), '미분류') AS category,
  COUNT(DISTINCT order_id) AS order_count,
  COUNT(DISTINCT customer_id) AS unique_customers,
  SUM(order_amount) AS revenue,
  ROUND(AVG(order_amount), 0) AS avg_order_amount,
  CASE
    WHEN COUNT(DISTINCT order_id) >= 10
      AND AVG(order_amount) >= 60000
    THEN '성장 후보'
    ELSE '관찰'
  END AS candidate_status
FROM orders
WHERE order_status = 'paid'
  AND ordered_at >= TIMESTAMP '2026-03-01 00:00:00'
  AND ordered_at < TIMESTAMP '2026-04-01 00:00:00'
  AND order_amount > 0
GROUP BY
  DATE_TRUNC('month', ordered_at)::date,
  COALESCE(NULLIF(TRIM(category), ''), '미분류')
HAVING COUNT(DISTINCT order_id) >= 10
   AND AVG(order_amount) >= 60000
ORDER BY revenue DESC, order_count DESC;
```

이 방식이 실무에서 쓸 만한 이유는 단순히 매출이 큰 카테고리를 찾는 데서 끝나지 않기 때문이에요. 주문 건수 조건으로 우연히 큰 주문 한 건이 들어온 카테고리를 걸러요. 평균 주문금액 조건으로 매출만 크고 객단가가 낮은 카테고리도 분리해요. `COUNT(DISTINCT order_id)`를 쓰면 한 주문이 여러 행으로 나뉘는 구조에서도 주문 수 중복 위험을 줄일 수 있어요.

### 결과 검증 기준과 실패했을 때 수정법

검증은 결과를 믿기 전에 반드시 해야 해요. 아래 기준을 통과하면 적어도 집계 구조가 크게 틀렸을 가능성은 낮아요.

- 전체 유료 주문 매출과 카테고리별 매출 합계가 같아야 해요.
- 취소 주문이 결과에 포함되지 않아야 해요.
- `NULL` 또는 공백 카테고리가 `미분류` 하나로 모여야 해요.
- 모든 결과 행의 `order_count`는 10 이상이어야 해요.
- 모든 결과 행의 `avg_order_amount`는 60,000 이상이어야 해요.

```sql
-- 검증 1: 원본 유료 매출
SELECT SUM(order_amount) AS source_revenue
FROM orders
WHERE order_status = 'paid'
  AND ordered_at >= TIMESTAMP '2026-03-01 00:00:00'
  AND ordered_at < TIMESTAMP '2026-04-01 00:00:00'
  AND order_amount > 0;

-- 검증 2: 카테고리 집계 매출의 합계
SELECT SUM(revenue) AS grouped_revenue
FROM (
  SELECT
    COALESCE(NULLIF(TRIM(category), ''), '미분류') AS category,
    SUM(order_amount) AS revenue
  FROM orders
  WHERE order_status = 'paid'
    AND ordered_at >= TIMESTAMP '2026-03-01 00:00:00'
    AND ordered_at < TIMESTAMP '2026-04-01 00:00:00'
    AND order_amount > 0
  GROUP BY COALESCE(NULLIF(TRIM(category), ''), '미분류')
) grouped;
```

매출이 비정상적으로 커졌다면 주문 테이블과 주문 상세 테이블을 조인했는지 먼저 확인해요. 주문 금액이 `orders`에 이미 있다면 `order_items`와 조인할 때 주문 한 건이 상품 수만큼 복제될 수 있어요. 이 경우 주문 단위로 먼저 집계한 CTE를 만든 뒤 조인하거나, 상세 금액을 합산하는 구조로 바꿔야 해요. 날짜가 빠졌다면 `2026-03-31`만 넣는 방식 대신 `2026-04-01` 미만 조건으로 수정해요.

---

## 4. FAQ: exactly 3 questions and answers

### Q1. WHERE와 HAVING은 어떤 기준으로 나누어 사용해야 하나요?

`WHERE`는 개별 행에서 바로 판단할 수 있는 조건에 써요.  
예를 들어 `order_status = 'paid'`나 분석 기간 조건은 `WHERE`에 두는 게 맞아요.  
`HAVING`은 `SUM`, `COUNT`, `AVG`처럼 그룹을 만든 뒤에야 계산되는 조건에 써요.  
화면 왼쪽 데이터베이스 탐색기 → 대상 연결 우클릭 → [SQL 편집기] → [새 SQL 스크립트]에서 쿼리를 열고 실행 계획도 함께 확인해 보세요.  
필터를 먼저 거르는 `WHERE`는 읽는 행 수를 줄이므로, 대용량 데이터에서 비용과 실행 시간 측면에서도 보통 유리해요.  

### Q2. GROUP BY 결과가 중복되거나 매출 합계가 비정상적으로 커질 때 어떻게 디버깅하나요?

먼저 조인 전 주문 수와 조인 후 주문 수를 각각 세어 보세요.  
`COUNT(*)`와 `COUNT(DISTINCT order_id)`의 차이가 크면 조인으로 주문 행이 복제됐을 가능성이 높아요.  
화면 가운데 SQL 편집기에서 조인 부분을 잠시 제거하고, 주문 테이블만 집계한 결과와 비교하면 원인을 빨리 찾을 수 있어요.  
상단 도구 모음 → [SQL 실행] 버튼(재생 삼각형 모양)을 클릭한 뒤 화면 하단 결과 영역에서 `order_id`별 행 수를 확인해 보세요.  
해결할 때는 주문 단위 CTE를 먼저 만들거나, 주문 금액이 아니라 상세 행 금액을 `SUM`하는 구조로 집계 기준을 하나로 통일해야 해요.  

### Q3. 대용량 테이블에서 GROUP BY 쿼리 성능을 개선하는 방법은 무엇인가요?

가장 먼저 날짜 범위와 상태 조건을 `WHERE`에 넣어 집계 대상 행을 줄여야 해요.  
`SELECT *`는 피하고, 그룹화와 결과 출력에 필요한 컬럼만 선택하는 편이 좋아요.  
화면 왼쪽 데이터베이스 탐색기 → 대상 테이블 우클릭 → [인덱스] 항목에서 날짜와 상태 컬럼 관련 인덱스를 확인할 수 있어요.  
화면 가운데 SQL 편집기 상단 → [실행 계획] 버튼을 눌러 전체 테이블 스캔이 발생하는지 확인해 보세요.  
월별 집계를 자주 반복한다면 데이터베이스 환경에 따라 집계 테이블이나 머티리얼라이즈드 뷰를 검토할 수 있지만, 원본과의 동기화 비용도 함께 관리해야 해요.  

---

## 5. 결론 / Conclusion

실무 집계 쿼리에서 가장 중요한 원칙은 세 가지예요.

- 원본 행 조건은 가능한 한 `WHERE`에서 먼저 걸러요.
- 그룹별 성과 기준은 `HAVING`으로 판단해요.
- 원본 합계와 집계 합계를 대조해 결과를 검증해요.

이번 글의 산출물은 월별 카테고리 성장 후보를 찾는 재사용 SQL 쿼리와 검증 체크리스트예요. 이 쿼리를 저장해 두면 월만 바꿔서 프로모션 후보, 카테고리 확장 우선순위, 포트폴리오 분석 과제로 활용할 수 있어요.

이 글이 도움이 됐다면 북마크해두세요! 다음 글에서는 윈도우 함수로 월별 순위와 전월 대비 매출 변화를 분석하는 방법을 다룰 예정이에요. 막히는 부분이나 여러분의 집계 오류 사례가 있으면 댓글로 남겨주시면 같이 해결해봐요!