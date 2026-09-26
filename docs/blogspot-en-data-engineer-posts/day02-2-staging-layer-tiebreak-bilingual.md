# SQL ROW_NUMBER의 타임스탬프 동률: 중복 제거에 추가 정렬 기준이 필요한 이유<br>SQL ROW_NUMBER Timestamp Ties: Why Deduplication Needs a Tie-Breaker

연재: 데이터 엔지니어 1년 로드맵 · 1주 차, 2일 차 (2/2)

Series: 1-Year Data Engineer Roadmap — Week 1, Day 2 (2 of 2)

같은 주문 ID와 시각인데 상태가 다르면 어느 행을 남겨야 할까요? **시각만으로는 선택 결과를 보장할 수 없어요.** 형 변환 → 정규화 → 중복 제거 중 마지막 단계의 가정을 실습으로 확인해요.

Two updates share an order ID and timestamp but have different statuses. Which row should survive? **A timestamp alone cannot guarantee which conflicting row wins.** This exercise examines the assumption behind the final step of cast → normalize → deduplicate.

## 개념: 중복 제거의 정렬 규칙<br>Concepts: the ordering contract behind deduplication

어느 행을 고르는지와 그 행이 올바른 상태인지를 함께 설명해야 해요.

Explain both how a row is selected and why it represents the intended state.

### 1. 동률에서도 번호는 매겨져요<br>1. ROW_NUMBER assigns a winner even when rows tie

모든 정렬 값이 같으면 행 사이의 순서는 미지정이에요. 같은 번호표 두 장과 비슷해요. 반복 결과가 같아도 보장은 아니에요. 내용까지 같은 복제본보다 값이 다른 충돌이 문제예요.

When all ordering values tie, the relative order of those rows is unspecified. Think of two tickets bearing the same queue number. Repeatedly seeing the same result does not establish a guarantee. Conflicting business values matter here; identical copies do not change the selected state. See the [PostgreSQL window-function documentation](https://www.postgresql.org/docs/18/tutorial-window.html).

### 2. 모델마다 기준 시각이 달라요<br>2. The models use different timestamps

주문·결제는 갱신 시각, 재고는 수집 시각을 내림차순으로 써요. 환불은 갱신 시각 다음에 수집 시각을 써요. 확인한 seed 4개에는 동일 ID의 시각 동률이 없었어요. 환불도 두 시각이 모두 같으면 충돌할 수 있어요.

Orders and payments use `updated_at DESC`; inventory events use `ingested_at DESC`. Refunds use `updated_at DESC, ingested_at DESC`. No same-ID timestamp ties were found in the four checked seed files, so those fixtures do not exercise the ambiguous case. Refunds can still conflict when both timestamps tie and their business values differ.

### 3. 일정한 선택과 최신 상태는 달라요<br>3. Repeatable selection is not necessarily the latest state

오래된 변경이 늦게 재전송될 수 있어요. CDC도 순서 정보를 보존하고 사용해야 해요. Kafka offset의 순서 보장은 파티션 내부에 한정돼요. 시각이 역행한다면 신뢰할 수 있는 원본 버전을 먼저 정렬해야 할 수 있어요.

An old update can be replayed after a newer state. CDC, or change data capture, helps only when its ordering metadata is preserved and used according to the source contract. Kafka offsets order records within a partition, not globally across partitions; see the [Kafka ordering documentation](https://kafka.apache.org/0100/documentation.html). If timestamps can move backward, an authoritative source version may need to be the primary ordering key.

### 4. 늦은 환불의 재집계는 별도 문제예요<br>4. Late-refund restatement is a separate aggregation decision

환불 버전 선택과 매출 귀속일은 별개예요. 이 프로젝트는 환불을 결제·주문에 연결해 원래 주문일로 집계해요. 영향을 받은 주문과 날짜를 다시 계산해야 해요. 증분 처리도 해당 범위를 재방문해야 하며 수집 시각 정렬만으로 해결되지 않아요.

Selecting a refund version and assigning its reporting date are separate decisions. This project joins refunds to payments and orders, then aggregates by the original order date. Affected orders and daily totals must be recomputed. Incremental processing must revisit those records or dates too; ingestion-time sorting alone cannot do this.

## 실습 하나: 충돌 탐지와 버전 선택 검증<br>One exercise: detect a conflict and verify version selection

아래 SQL을 같은 SQLite 연결에서 순서대로 실행해요. Python의 sqlite3로도 가능해요. 예제 시각은 같은 시간대·고정 길이이며, 운영에서는 시각 검증이 필요해요.

Run the SQL blocks in order within one SQLite connection; Python's built-in `sqlite3` is sufficient. The fixture uses fixed-width timestamps in one time zone. Production inputs need timestamp parsing and validation.

SQLite에는 QUALIFY가 없어 CTE와 WHERE를 써요. 기존 DuckDB 모델은 변경하지 않아요.

SQLite has no `QUALIFY`, so the example uses a CTE, or named query result, followed by `WHERE rn = 1`. It leaves the existing DuckDB models unchanged.

### STEP 1: 충돌 데이터 만들기<br>STEP 1: Create conflicting versions

버전은 주문별로 비어 있지 않고 고유하며, 원본 상태의 순서대로 증가한다고 가정해요. 재전송은 기존 버전을 유지하고 같은 버전의 다른 내용은 거부해야 해요.

Assume each order's `source_version` is non-null, unique per distinct version, and increases with authoritative source state. Retries must retain their original version; conflicting payloads for the same version must be rejected.

```sql
CREATE TEMP TABLE demo_orders (
    order_id TEXT NOT NULL,
    order_status TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    source_version INTEGER NOT NULL,
    UNIQUE (order_id, source_version)
);

INSERT INTO demo_orders VALUES
('O-100', 'pending',   '2026-09-15 10:00:00', 10),
('O-100', 'completed', '2026-09-15 10:00:00', 11);
```

### STEP 2: 시각만으로 선택하기<br>STEP 2: Select by timestamp alone

한 행은 나오지만 어떤 상태가 선택될지는 보장되지 않아요. 결과가 반복해서 같아도 규칙이 보완되지는 않아요.

One row is returned, but the ordering expression does not guarantee which status wins. Repeatedly getting the same result does not supply the missing rule.

```sql
WITH ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY order_id
               ORDER BY updated_at DESC
           ) AS rn
    FROM demo_orders
)
SELECT order_id, order_status, source_version
FROM ranked
WHERE rn = 1;
```

### STEP 3: 충돌 탐지하기<br>STEP 3: Detect the conflict

예상 결과는 O-100의 충돌 1건이며 행과 상태는 각각 2개예요. 운영에서는 상태뿐 아니라 중요한 모든 필드를 비교해야 해요.

Expect one conflict for `O-100`, with two rows and two distinct statuses. This check covers the fixture's non-null status field; production checks must compare every business field whose differences matter.

```sql
SELECT order_id, updated_at,
       COUNT(*) AS row_count,
       COUNT(DISTINCT order_status) AS status_count
FROM demo_orders
GROUP BY order_id, updated_at
HAVING COUNT(DISTINCT order_status) > 1;
```

### STEP 4: 버전 기준 추가하기<br>STEP 4: Add the version rule

예상 선택은 completed, 버전 11이에요. 시각을 먼저 쓰려면 원본 버전 순서와 일치해야 해요. 그렇지 않으면 신뢰할 버전을 우선해요.

Expect `O-100 / completed / 11`. Timestamp is the first ordering key here; use this order only when it agrees with source-version semantics. Otherwise, prioritize the authoritative version.

```sql
CREATE TEMP VIEW resolved_orders AS
WITH ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY order_id
               ORDER BY updated_at DESC, source_version DESC
           ) AS rn
    FROM demo_orders
)
SELECT order_id, order_status, updated_at, source_version
FROM ranked
WHERE rn = 1;

SELECT order_id, order_status, source_version
FROM resolved_orders;
```

### STEP 5: 입력 순서를 뒤집어 검증하기<br>STEP 5: Reverse insertion order and verify

예제 행만 지우고 반대 순서로 넣어요. 두 검사 모두 PASS여야 해요.

Delete only the exercise rows, then reinsert the same versions in reverse order. Both assertions must return `PASS`.

```sql
SELECT CASE
    WHEN COUNT(*) = 1
     AND SUM(CASE WHEN order_id = 'O-100'
                       AND order_status = 'completed'
                       AND source_version = 11
                  THEN 1 ELSE 0 END) = 1
    THEN 'PASS' ELSE 'FAIL'
END AS verification
FROM resolved_orders;

DELETE FROM demo_orders;

INSERT INTO demo_orders VALUES
('O-100', 'completed', '2026-09-15 10:00:00', 11),
('O-100', 'pending',   '2026-09-15 10:00:00', 10);

SELECT CASE
    WHEN COUNT(*) = 1
     AND SUM(CASE WHEN order_id = 'O-100'
                       AND order_status = 'completed'
                       AND source_version = 11
                  THEN 1 ELSE 0 END) = 1
    THEN 'PASS' ELSE 'FAIL'
END AS verification
FROM resolved_orders;
```

충돌이 안 잡히면 ID·시각·두 상태를 확인해요. 검증 실패는 정렬식과 버전, 고유성 오류는 중복 버전을 확인해요. 탐지·검증 쿼리는 재사용하고, 신뢰할 순서가 없으면 충돌을 격리하거나 빌드를 중단해요.

If no conflict appears, check the ID, timestamps, and two statuses. For a failed assertion, inspect ordering and version values; for a uniqueness error, inspect duplicate version keys. Reuse the detection and assertion queries, and quarantine conflicts or block the build when no trustworthy ordering rule exists.

## Q&A: 자주 묻는 질문<br>FAQ

### Q1. 왜 실행할 때마다 같은 결과가 나오나요?<br>Why does the timestamp-only query keep returning the same result?

입력 배치나 실행 계획이 일정할 수 있어요.<br>빠진 정렬 규칙이 생긴 것은 아니에요.<br>문제 확인에 실제 상태 반전은 필요 없어요.<br>충돌 쿼리로 동률을 직접 찾으세요.<br>수정 쿼리가 기대 버전을 고르는지 검증하세요.

A stable input layout or execution plan can produce repeated results.<br>That does not add the missing ordering rule.<br>You do not need to observe a status flip to establish the ambiguity.<br>Use the conflict query to identify tied ordering values directly.<br>Verify that the corrected query selects the expected version.

### Q2. 수집 시각을 추가 기준으로 써도 되나요?<br>Can ingested_at be the tie-breaker?

선택 정책과 의미가 맞을 때 가능해요.<br>도착 시각과 원본 변경 시각은 달라요.<br>오래된 변경이 나중에 도착할 수 있어요.<br>수집 시각끼리도 동률이 생겨요.<br>마지막 도착과 최신 상태 중 목표부터 정하세요.

Use ingestion time when its meaning matches your selection policy.<br>Arrival time can differ from the time of a source change.<br>An old update can arrive after a newer version.<br>Ingestion timestamps can also tie.<br>Decide whether you need the last arrival or the latest source state before choosing the ordering fields.

### Q3. 신뢰할 순서 정보가 없으면 어떻게 하나요?<br>What if the source has no reliable sequence?

동일 복제본과 충돌 버전을 구분해요.<br>동일 내용은 합쳐도 결과가 같을 수 있어요.<br>충돌에는 업무 규칙이나 원본 조사가 필요해요.<br>규칙이 없으면 격리하거나 빌드를 막으세요.<br>해시 정렬은 최신 상태를 알려주지 않아요.

Separate identical copies from conflicting versions.<br>Identical copies can often be collapsed without changing the result.<br>Conflicts require a business rule or investigation by the source owner.<br>Quarantine conflicts or block the build until that rule exists.<br>A hash can impose a repeatable arbitrary order, but cannot identify the latest business state.

## 결론<br>Conclusion

원본의 순서 규칙을 정하고 충돌 탐지와 기대 결과를 검증하세요. 과거 매출 재집계는 별도로 설계해요.

Define the source ordering contract, detect conflicts, and verify expected results. Design historical revenue restatement separately.

SQLite 실습은 두 입력 순서에서 통과했어요. 운영 보장이나 전체 dbt 검증을 대신하지는 않아요. 실제 충돌 빈도는 알 수 없어요.

The SQLite exercise passed for both insertion orders. It does not establish production guarantees or replace a full dbt build. Production conflict frequency remains unknown.

다음 주제는 늦은 환불의 과거 집계 반영이에요. 여러분의 원본은 어떤 순서 정보를 제공하나요? 댓글로 나눠주세요.

The next topic is how late refunds affect historical totals. What ordering metadata does your source provide? Share your case in the comments.

태그: SQL, 데이터 엔지니어링, 데이터 품질

Tags: SQL, DataEngineering, DataQuality

---

<details>
<summary>게시 설정 — 본문에서 제외<br>Publishing fields — keep outside the article body</summary>
	메타 설명: SQL 시각 동률의 중복 제거 문제를 이해하고, 버전 기준과 검증 쿼리를 직접 실습해 보세요.
	Meta description: Learn why SQL timestamp ties make deduplication ambiguous, then test a source-version rule with a reproducible exercise.
	슬러그 / Slug: sql-row-number-timestamp-ties
	구독 기능이 있을 때만: 구독하고 새 글을 받아보세요.
	Only when a subscription option is available: Subscribe to stay updated!
</details>

