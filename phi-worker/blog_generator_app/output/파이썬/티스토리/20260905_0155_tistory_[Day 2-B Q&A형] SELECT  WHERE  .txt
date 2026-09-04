## 1. 서론 / Introduction

급한 고객 문의가 들어왔는데, 어떤 주문부터 확인해야 할지 막막했던 적 있으세요? `SELECT / WHERE / ORDER BY / LIMIT`는 주문 데이터를 무작정 많이 보는 대신, 우선 검토할 20건을 안전하게 추출하는 SQL 조합이에요. 2026년 기준으로 파이썬 카테고리에서 SQL을 함께 다루는 이유는 Python의 `sqlite3`, SQLAlchemy, pandas가 모두 데이터베이스 쿼리 결과를 업무 자동화에 연결하기 때문이에요.

이 글에서는 고객 지원팀이 먼저 처리해야 할 주문 20건을 고르는 실무형 SQL 쿼리 20개를 완성해요. 기본 문법을 이미 아는 분도 바로 포트폴리오에 넣을 수 있게 검증 기준과 수정법까지 담았어요.

> 이 글에서 배울 내용:
>
> - 필요한 주문 컬럼만 선택하는 기준
> - 취소·테스트 주문을 제외하는 조건 설계
> - 재현 가능한 우선순위 정렬 방법
> - 대용량 테이블에서 `LIMIT 20`을 안전하게 쓰는 법
> - 결과가 비거나 느릴 때 점검하는 방법

## 2. 본론1: 개념 설명 / Main Part 1: Concept explanation

### 필요한 컬럼만 SELECT하는 법

왜 필요할까요? 고객 지원 담당자에게 주문 전체 정보는 판단 속도를 떨어뜨릴 수 있거든요. `SELECT *`는 모든 서랍을 열어 보는 방식이에요. 반면 `order_id`, `customer_id`, `status`, `created_at`처럼 필요한 컬럼만 선택하면 화면과 네트워크 전송량을 줄일 수 있어요. 특히 이메일, 전화번호, 주소처럼 민감정보는 우선순위 판정에 필요하지 않다면 조회하지 않는 편이 안전해요. 이는 최소 권한 원칙, 쉽게 말해 “업무에 필요한 정보만 꺼내는 규칙”이에요.

SQL은 별도 메뉴가 있는 기능이 아니에요. 예를 들어 DBeaver에서는 화면 왼쪽 데이터베이스 탐색기 → 연결한 데이터베이스 우클릭 → [SQL 편집기] → [새 SQL 스크립트]에서 실행 창을 열 수 있어요. Python에서는 프로젝트 파일 상단의 `import sqlite3` 또는 SQLAlchemy 연결 코드 뒤에서 같은 쿼리를 실행할 수 있어요.

### WHERE 조건을 업무 규칙으로 바꾸는 방법

왜 필요할까요? “지연 주문”이라는 말은 사람마다 기준이 달라질 수 있어요. `WHERE`는 이 모호한 업무 요청을 측정 가능한 조건으로 바꾸는 장치예요. 예를 들어 `status = 'PAID'`는 결제 완료 주문만 남겨요. `is_test_order = FALSE`는 테스트 데이터를 제외해요. `cancelled_at IS NULL`은 취소되지 않은 주문만 남겨요.

`NULL`은 빈 문자열과 달라요. `NULL`은 값이 없다는 뜻이에요. 그래서 `cancelled_at = NULL`이 아니라 `cancelled_at IS NULL`을 써야 해요. 날짜 조건도 서버 시간대가 다르면 결과가 달라질 수 있어요. 운영 기준 시간대를 먼저 정하고 `CURRENT_TIMESTAMP` 사용 방식을 팀에서 통일해두는 편이 좋아요.

### ORDER BY를 재현 가능한 우선순위로 만드는 방법

왜 필요할까요? 지원팀이 오전과 오후에 같은 목록을 봤는데 순서가 달라지면 업무 인수인계가 어려워져요. `ORDER BY`는 데이터 정렬 기능이에요. 쉽게 말하면 고객 문의 티켓을 긴급도 순서로 쌓는 작업이에요. `priority_score DESC`로 높은 점수를 먼저 두면 우선순위를 반영할 수 있어요. 여기에 `created_at ASC`를 추가하면 오래된 주문이 먼저 나와요.

동점이 생길 수 있다는 점이 중요해요. 점수와 생성 시각이 같을 때는 `order_id ASC` 같은 보조 정렬키를 넣어야 해요. 이를 안정적인 정렬 기준이라고 해요. 같은 데이터에서는 같은 결과 순서가 나와야 검증과 재실행이 가능해요.

### LIMIT와 인덱스의 비용을 판단하는 방법

왜 필요할까요? 주문 테이블이 커지면 “20건만 가져오니 빠르겠지”라는 예상이 틀릴 수 있어요. 데이터베이스는 `LIMIT 20`을 적용하기 전에 조건에 맞는 후보를 찾고 정렬할 수 있어요. 후보가 수백만 건이면 20건만 반환해도 검색 비용은 클 수 있어요. `WHERE`와 `ORDER BY`에 자주 쓰는 컬럼을 중심으로 인덱스를 검토해야 해요.

인덱스는 책의 색인과 같아요. 찾는 속도는 높아지지만 주문 생성과 수정 비용은 조금 늘어요. 따라서 모든 컬럼에 인덱스를 만드는 방식은 피해야 해요. 실제 실행 계획에서 느린 쿼리가 확인된 뒤, 자주 쓰는 조건과 정렬 조합에 맞춰 설계하는 편이 실무적이에요.

## 3. 본론2: 실제 연습 1개 / Main Part 2: exactly ONE practical exercise

### 실무 문제: 고객 지원팀의 우선 처리 주문 20건 추출하기

여기서 결과가 20건인데도 중요한 주문이 빠지는 분들이 많아요. 저도 처음에는 `LIMIT 20`을 먼저 붙였다가 최근 주문만 가져오는 실수를 했거든요. 원인은 필터링과 정렬이 끝난 뒤에 제한을 적용해야 한다는 점이에요. 이번 실습은 취소 주문과 테스트 주문을 제외한 뒤, 지연 일수와 결제 금액을 기준으로 우선순위를 계산해요.

입력 테이블은 `orders`라고 가정할게요.

| 컬럼 | 예시 | 용도 |
|---|---:|---|
| `order_id` | 10482 | 주문 식별자 |
| `customer_id` | C-204 | 고객 상태 연결 |
| `status` | PAID | 주문 상태 |
| `is_test_order` | FALSE | 테스트 주문 제외 |
| `cancelled_at` | NULL | 취소 주문 제외 |
| `created_at` | 2026-09-01 09:30:00 | 주문 생성 시각 |
| `expected_ship_at` | 2026-09-03 18:00:00 | 출고 예정 시각 |
| `paid_amount` | 185000 | 결제 금액 |
| `customer_tier` | VIP | 고객 우선순위 |

실습 환경은 DBeaver와 PostgreSQL 기준으로 적었어요. Python에서는 아래 SQL 문자열을 `cursor.execute()` 또는 SQLAlchemy의 `text()`에 그대로 넣으면 돼요.

① 화면 왼쪽 데이터베이스 탐색기 → 주문 데이터베이스 우클릭 → [SQL 편집기] → [새 SQL 스크립트] 클릭  
② 화면 가운데 SQL 편집기에 쿼리 붙여넣기 → 상단 도구 모음의 [SQL 실행] 버튼(재생 삼각형 모양 ▶) 클릭  
③ 화면 아래 결과 탭 → [결과] 탭 클릭 → `order_id`와 `priority_score`를 확인  
④ 화면 아래 결과 탭 → [결과 내보내기] 버튼(표와 화살표 모양) 클릭 → [CSV] 선택 → 저장 경로 확인  
⑤ 화면 왼쪽 탐색기 → `orders` 테이블 우클릭 → [데이터 보기] → [모든 행] 클릭 → 원본 주문과 결과를 대조  

### 단계별 구현 쿼리 20개

아래 20개는 한 문제를 점진적으로 해결하는 쿼리예요. 20번 쿼리가 실제 운영용 완성본이에요.

```sql
-- 1. 주문 수를 먼저 확인합니다.
SELECT COUNT(*) AS total_orders
FROM orders;

-- 2. 필요한 핵심 컬럼만 확인합니다.
SELECT order_id, customer_id, status, created_at, paid_amount
FROM orders;

-- 3. 결제 완료 주문만 남깁니다.
SELECT order_id, customer_id, created_at, paid_amount
FROM orders
WHERE status = 'PAID';

-- 4. 테스트 주문을 제외합니다.
SELECT order_id, customer_id, created_at, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE;

-- 5. 취소 주문을 제외합니다.
SELECT order_id, customer_id, created_at, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL;

-- 6. 출고 예정 시각이 있는 주문만 남깁니다.
SELECT order_id, customer_id, expected_ship_at, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at IS NOT NULL;

-- 7. 현재 시각보다 출고 예정 시각이 지난 주문을 찾습니다.
SELECT order_id, customer_id, expected_ship_at, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP;

-- 8. 지연 시간을 시간 단위로 계산합니다.
SELECT
  order_id,
  EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 3600 AS delayed_hours
FROM orders
WHERE expected_ship_at < CURRENT_TIMESTAMP;

-- 9. 지연 시간을 일 단위로 계산합니다.
SELECT
  order_id,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) AS delayed_days
FROM orders
WHERE expected_ship_at < CURRENT_TIMESTAMP;

-- 10. 하루 이상 지연된 주문만 추출합니다.
SELECT order_id, customer_id, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP - INTERVAL '1 day';

-- 11. 고액 주문 기준을 추가합니다.
SELECT order_id, customer_id, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP - INTERVAL '1 day'
  AND paid_amount >= 100000;

-- 12. VIP 고객을 별도 조건으로 포함합니다.
SELECT order_id, customer_id, customer_tier, paid_amount
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP - INTERVAL '1 day'
  AND (paid_amount >= 100000 OR customer_tier = 'VIP');

-- 13. 우선순위 점수의 기준값을 만듭니다.
SELECT
  order_id,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) AS delayed_days,
  paid_amount,
  customer_tier
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL;

-- 14. 지연 일수 점수를 더합니다.
SELECT
  order_id,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) * 10 AS delay_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP;

-- 15. 금액 점수를 더합니다.
SELECT
  order_id,
  CASE WHEN paid_amount >= 100000 THEN 20 ELSE 0 END AS amount_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL;

-- 16. 고객 등급 점수를 더합니다.
SELECT
  order_id,
  CASE WHEN customer_tier = 'VIP' THEN 30 ELSE 0 END AS tier_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL;

-- 17. 세 점수를 합칩니다.
SELECT
  order_id,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) * 10
  + CASE WHEN paid_amount >= 100000 THEN 20 ELSE 0 END
  + CASE WHEN customer_tier = 'VIP' THEN 30 ELSE 0 END AS priority_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP;

-- 18. 점수가 높은 주문부터 정렬합니다.
SELECT
  order_id,
  customer_id,
  paid_amount,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) * 10
  + CASE WHEN paid_amount >= 100000 THEN 20 ELSE 0 END
  + CASE WHEN customer_tier = 'VIP' THEN 30 ELSE 0 END AS priority_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP
ORDER BY priority_score DESC;

-- 19. 오래된 주문을 동점 처리 기준으로 추가합니다.
SELECT
  order_id,
  customer_id,
  created_at,
  paid_amount,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) * 10
  + CASE WHEN paid_amount >= 100000 THEN 20 ELSE 0 END
  + CASE WHEN customer_tier = 'VIP' THEN 30 ELSE 0 END AS priority_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP
ORDER BY priority_score DESC, created_at ASC, order_id ASC;

-- 20. 고객 지원팀용 최종 20건입니다.
SELECT
  order_id,
  customer_id,
  customer_tier,
  created_at,
  expected_ship_at,
  paid_amount,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) AS delayed_days,
  FLOOR(EXTRACT(EPOCH FROM (CURRENT_TIMESTAMP - expected_ship_at)) / 86400) * 10
  + CASE WHEN paid_amount >= 100000 THEN 20 ELSE 0 END
  + CASE WHEN customer_tier = 'VIP' THEN 30 ELSE 0 END AS priority_score
FROM orders
WHERE status = 'PAID'
  AND is_test_order = FALSE
  AND cancelled_at IS NULL
  AND expected_ship_at < CURRENT_TIMESTAMP
ORDER BY priority_score DESC, created_at ASC, order_id ASC
LIMIT 20;
```

### 기대 결과와 검증 기준

완성 쿼리의 결과는 최대 20건이에요. `priority_score`가 큰 주문이 위에 있어야 해요. 같은 점수라면 `created_at`이 이른 주문이 먼저여야 해요. 취소 주문과 테스트 주문은 한 건도 포함되면 안 돼요.

| order_id | customer_tier | delayed_days | paid_amount | priority_score |
|---:|---|---:|---:|---:|
| 10482 | VIP | 4 | 185000 | 90 |
| 10931 | STANDARD | 5 | 120000 | 70 |
| 10770 | VIP | 3 | 62000 | 60 |

검증은 결과 화면에서 끝내면 아쉬워요. 아래 쿼리로 결과 조건을 수치로 확인해보세요.

```sql
WITH priority_orders AS (
  -- 위 20번 쿼리에서 LIMIT 20 앞부분을 넣습니다.
  SELECT
    order_id,
    status,
    is_test_order,
    cancelled_at
  FROM orders
  WHERE status = 'PAID'
    AND is_test_order = FALSE
    AND cancelled_at IS NULL
    AND expected_ship_at < CURRENT_TIMESTAMP
  ORDER BY created_at ASC, order_id ASC
  LIMIT 20
)
SELECT
  COUNT(*) AS result_count,
  COUNT(*) FILTER (WHERE status <> 'PAID') AS invalid_status_count,
  COUNT(*) FILTER (WHERE is_test_order = TRUE) AS test_order_count,
  COUNT(*) FILTER (WHERE cancelled_at IS NOT NULL) AS cancelled_order_count
FROM priority_orders;
```

`result_count`는 20 이하가 정상이에요. 나머지 세 값은 모두 0이어야 해요. 운영 환경에서는 쿼리 결과에 이메일이나 배송지 주소를 추가하지 마세요. 지원 담당자가 정말 필요할 때만 별도 권한을 가진 화면에서 확인하는 방식이 좋아요.

### 실패했을 때 수정하는 법

결과가 0건이면 먼저 날짜 기준을 확인하세요. `expected_ship_at`이 미래 시각이거나 시간대가 다르면 지연 주문이 없을 수 있어요. 화면 가운데 SQL 편집기 → 7번 쿼리 실행 → `expected_ship_at` 값과 `CURRENT_TIMESTAMP` 값을 함께 출력해 비교하면 원인을 찾을 수 있어요.

중복 주문이 나오면 주문 테이블이 아니라 주문 항목 테이블을 함께 조인했는지 확인하세요. 주문 하나에 상품 항목이 여러 개면 주문 번호가 반복돼요. 이때는 `SELECT DISTINCT order_id`를 임시로 쓰기보다 조인 목적을 다시 점검하거나 주문 단위 서브쿼리를 먼저 만드는 편이 안전해요.

쿼리가 느리면 화면 가운데 SQL 편집기 → 쿼리 첫 줄에 `EXPLAIN ANALYZE` 추가 → 상단 [SQL 실행] 버튼(재생 삼각형 모양 ▶) 클릭으로 실행 계획을 확인하세요. 전체 테이블을 읽는 `Seq Scan`이 큰 비용을 차지한다면 DBA와 함께 `status`, `is_test_order`, `cancelled_at`, `expected_ship_at` 조건을 고려한 인덱스를 검토해야 해요. 인덱스 추가는 쓰기 성능에도 영향을 주므로 운영 데이터베이스에 바로 적용하면 안 돼요.

결론 전에 다시 정리하면, 이 실습의 핵심은 세 가지예요.

- `WHERE`로 업무 규칙을 명시해서 불필요한 주문을 먼저 제거해요.
- `ORDER BY`에 점수와 보조 정렬키를 넣어서 결과를 재현 가능하게 만들어요.
- `LIMIT 20` 뒤에는 건수와 제외 조건을 수치로 검증해요.

## 4. FAQ: exactly 3 questions and answers

### Q1. `WHERE`와 `LIMIT`를 함께 쓸 때 원하는 20건이 아닌 결과가 나오는 이유는 무엇인가요?

`LIMIT`는 조건을 만족한 결과 중 일부만 반환해요.  
하지만 `ORDER BY`가 없으면 그 일부가 어떤 20건인지 보장되지 않아요.  
데이터베이스의 내부 저장 순서는 업무 우선순위가 아니거든요.  
화면 가운데 SQL 편집기에서 쿼리 끝에 `ORDER BY priority_score DESC, created_at ASC, order_id ASC`를 넣어보세요.  
그 다음 마지막 줄에 `LIMIT 20`을 둬야 점수가 높은 주문 20건을 안정적으로 받을 수 있어요.  
지원팀 목록이라면 순서가 결과의 일부라는 점을 꼭 기억해두세요.

### Q2. `ORDER BY` 없이 `LIMIT 20`을 사용하면 실무에서 어떤 문제가 생기나요?

가장 큰 문제는 같은 쿼리를 다시 실행했을 때 다른 주문이 나올 수 있다는 점이에요.  
데이터가 추가되거나 실행 계획이 바뀌면 반환 순서도 달라질 수 있어요.  
그러면 담당자마다 처리한 주문 목록이 달라져서 중복 대응이나 누락이 생길 수 있어요.  
화면 가운데 SQL 편집기 → 쿼리 하단에서 `ORDER BY` 절을 추가 → 상단 [SQL 실행] 버튼(재생 삼각형 모양 ▶) 클릭으로 순서를 확인하세요.  
점수만 정렬하지 말고 생성 시각과 주문 번호를 보조 키로 추가해야 동점도 안정적으로 처리돼요.  
이는 줄 서 있는 고객에게 명확한 번호표를 주는 것과 같아요.

### Q3. 대용량 주문 테이블에서 조건 조회가 느릴 때 무엇부터 점검해야 하나요?

먼저 `SELECT *`를 쓰고 있는지 확인하세요.  
필요한 컬럼만 가져와도 전송량과 처리량을 줄일 수 있어요.  
그 다음 화면 가운데 SQL 편집기 → 쿼리 맨 앞에 `EXPLAIN ANALYZE` 입력 → 상단 [SQL 실행] 버튼(재생 삼각형 모양 ▶) 클릭으로 실행 계획을 봐야 해요.  
필터링 전 대량 정렬이 일어나거나 전체 테이블 스캔이 크다면 인덱스 후보를 검토할 시점이에요.  
`LIMIT 20`만 추가하는 방식은 후보 데이터를 모두 찾은 뒤 잘라낼 수 있어서 근본 해결이 아닐 수 있어요.  
운영 환경에서는 쿼리 부하가 큰 시간대를 피하고, 인덱스 변경은 담당자 승인과 테스트를 거쳐야 해요.

## 5. 결론 / Conclusion

`SELECT / WHERE / ORDER BY / LIMIT`는 문법 네 개를 외우는 문제가 아니에요. 필요한 컬럼을 고르고, 업무 조건으로 걸러내고, 같은 결과가 나오도록 정렬한 뒤, 제한된 목록을 검증하는 작업이에요. 이 순서만 지켜도 주문 데이터뿐 아니라 로그, 회원, 재고, 장애 티켓 데이터에 그대로 적용할 수 있어요.

아래 템플릿에서 테이블명과 조건만 바꿔 재사용해보세요.

```sql
SELECT 필요한_컬럼
FROM 테이블명
WHERE 업무_조건
ORDER BY 우선순위_점수 DESC, 생성시각 ASC, 고유번호 ASC
LIMIT 20;
```

이 글이 도움이 됐다면 북마크해두세요! 다음 글에서는 `JOIN`을 사용해 주문 데이터와 고객 데이터를 안전하게 결합하는 기준을 다룰 예정이에요. 막히는 부분이나 여러분의 우선순위 규칙이 있다면 댓글로 남겨주시면 같이 해결해봐요.