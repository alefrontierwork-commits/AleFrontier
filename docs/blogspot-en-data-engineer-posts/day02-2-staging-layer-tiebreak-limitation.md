# SQL ROW_NUMBER Timestamp Ties: Why Deduplication Needs a Tie-Breaker

Series: 1-Year Data Engineer Roadmap — Week 1, Day 2 (2 of 2)

Two updates arrive with the same order ID and timestamp, but different statuses. Which one should your staging model keep? **Ordering by a timestamp alone cannot guarantee which conflicting row wins.** You need a rule that identifies the intended version, or a check that stops ambiguous records from flowing downstream.

The earlier staging-layer discussion introduced cast → normalize → deduplicate. This follow-up examines the assumption behind that final step in the commerce analytics project. You'll build one small SQL exercise that exposes a timestamp collision and verifies an explicit version rule.

## Why SQL deduplication needs an ordering contract

A reliable staging model must explain both how it selects a row and why that row represents the intended state.

### 1. ROW_NUMBER assigns a winner, even when the order is ambiguous

`ROW_NUMBER()` numbers rows within each business ID according to its window's ordering expression. When two different records share every ordering value, the query leaves their relative order unspecified. Think of two tickets with the same queue number: the number alone cannot tell you which goes first. Getting the same result on repeated runs does not establish a guarantee, as the [PostgreSQL window-function documentation](https://www.postgresql.org/docs/18/tutorial-window.html) explains. The problem matters when tied rows contain different business values; identical copies do not change the selected business state.

### 2. The project's models use different timestamps

In the reviewed SQL, orders and payments use `updated_at DESC`, while inventory events use `ingested_at DESC`. Refunds use `updated_at DESC, ingested_at DESC`, so ingestion time is a secondary key rather than a replacement for source update time. Checking the four corresponding seed files found no same-ID timestamp ties, which means those fixtures do not exercise the ambiguous case. That observation is narrower than proving the models are correct for every possible input. Refunds can still be ambiguous if both timestamps tie and the remaining values differ.

### 3. Deterministic selection and the latest business state are different goals

A deterministic rule selects the same record from the same input, but it can still select the wrong business version. An old update replayed later may have a newer ingestion timestamp than the current state. CDC, or change data capture, can supply ordering metadata, but the pipeline must preserve that metadata and use it under the source's documented guarantees. For example, a Kafka offset orders records within one partition and cannot be compared as a global sequence across partitions; see the [Kafka ordering documentation](https://kafka.apache.org/0100/documentation.html). If a source version is authoritative and timestamps can move backward, that version may need to be the primary ordering key rather than a timestamp tie-breaker.

### 4. Late-arriving refunds require a separate aggregation decision

Choosing a refund version does not decide which reporting date receives its financial effect. In this project, completed refunds join to payments and orders, and the order fact carries the original order date into the daily KPI aggregation. Recomputing the affected order and daily aggregate is what allows a later refund to change an earlier order-date total. An incremental pipeline would also need a way to revisit those affected records or dates. Sorting by `ingested_at` alone does not provide that behavior, and a different accounting policy could assign refunds to a different reporting date.

## One practical exercise: detect a tie and verify a version rule

This exercise uses an isolated synthetic order with two conflicting updates, then checks that an explicit ordering rule selects the expected version.

Run the SQL blocks below in order within one SQLite connection; Python's built-in `sqlite3` module is sufficient. The timestamps are fixed-width ISO text in one time zone, so their text ordering matches chronological ordering for this fixture. A production implementation should parse and validate timestamps according to its database and source contract.

The exercise uses a CTE, or named query result, followed by `WHERE rn = 1`, because SQLite does not support `QUALIFY`. It demonstrates the same window-selection pattern used by the project's DuckDB staging models. It does not modify those models.

### STEP 1: Create two conflicting versions

Here, `source_version` is a synthetic field with an explicit contract: for each order it is non-null, unique per distinct version, and increases with the authoritative source state. Version 11 follows version 10, even though their timestamps are equal. Real retries must preserve the original version; conflicting payloads carrying the same version should be rejected.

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

### STEP 2: Run the timestamp-only query

This query returns one row, but its ordering expression does not specify which status should win. Your engine may keep returning the same row. That is not evidence that ties are resolved according to the intended business rule.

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

### STEP 3: Detect the ambiguous input

Group by the business ID and timestamp, then look for multiple statuses. The expected result is one conflict: `O-100`, with two rows and two distinct statuses. This check is deliberately limited to the non-null status field in this exercise; production checks must compare all business fields whose differences matter.

```sql
SELECT order_id, updated_at,
       COUNT(*) AS row_count,
       COUNT(DISTINCT order_status) AS status_count
FROM demo_orders
GROUP BY order_id, updated_at
HAVING COUNT(DISTINCT order_status) > 1;
```

### STEP 4: Apply the explicit source-version rule

For this fixture, timestamp remains the primary key and source version resolves the tie. The expected winner is `O-100 / completed / 11`. Use this ordering in a real model only if timestamp ordering is consistent with the source's version semantics; otherwise use the authoritative version first.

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

### STEP 5: Verify the output and reverse the input order

The first query should return `PASS`. Delete only the exercise rows, reinsert the same versions in reverse order, and run the assertion again. Both assertions should pass, showing that the corrected query produces the expected business state for both insertion orders.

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

If the conflict check returns no rows, confirm that STEP 1 inserted both statuses with exactly the same timestamp and ID. If either assertion fails, inspect the source-version values and the two ordering expressions. A uniqueness error means the fixture contains a repeated order/version key and should be inspected before continuing.

Keep the conflict-detection query and the assertion as reusable checks. If the real source has no trustworthy ordering field, route conflicting groups to review or make the build fail instead of assigning an arbitrary business winner.

## FAQ

### Q1. Why does the timestamp-only query keep returning the same result?

Repeated results can reflect a stable input layout or execution plan.<br>
They do not add a missing ordering rule to the SQL.<br>
You do not need to observe a status flip to demonstrate that two records have equal ordering values.<br>
The conflict query identifies that condition directly.<br>
Test the corrected query against an expected version, rather than requiring the ambiguous query to change its answer.

### Q2. Can I use ingested_at as the tie-breaker?

You can use it when its meaning matches your intended selection policy.<br>
It usually records when a record reached your pipeline, which can differ from when the source state changed.<br>
A replayed old update can arrive after a newer business version.<br>
Two records can also share an ingestion timestamp, leaving another unresolved tie.<br>
Document whether you want the last received record or the latest source state, then validate the ordering fields against that choice.

### Q3. What should I do if the source has no reliable sequence?

First separate identical duplicate payloads from conflicting versions.<br>
Identical copies can often be collapsed without changing the business result.<br>
Conflicting versions require a documented business rule or investigation by the source owner.<br>
Until that rule exists, quarantine the conflicts or configure a test that blocks the build.<br>
A hash can impose a repeatable arbitrary order, but it cannot tell you which record represents the latest business state.

## Conclusion

A timestamp-only window can select a row without proving it selected the intended version. Define the source ordering contract, detect conflicting ties, and verify the expected output with a small fixture. Treat historical revenue restatement as a separate aggregation requirement.

The standalone exercise was executed with SQLite and passed both output assertions. It demonstrates the ordering rule for this synthetic input; it does not establish production guarantees or replace a full dbt build. The frequency of conflicting updates in a real source remains unknown.

The next topic is how late-arriving refunds affect historical daily totals. What ordering metadata does your source provide, and what happens when it is missing? Share the case you're working through in the comments.

Tags: SQL, DataEngineering, DataQuality

---

<details>
<summary>Blogger publishing fields — keep outside the article body</summary>
Meta description: Learn why SQL ROW_NUMBER timestamp ties make deduplication ambiguous, and test an explicit version rule with a reproducible SQL exercise.
Suggested slug: sql-row-number-timestamp-ties
Optional closing line, only when a subscription option is available: Subscribe to stay updated!
</details>
