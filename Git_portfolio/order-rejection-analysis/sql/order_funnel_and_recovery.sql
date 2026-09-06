-- PostgreSQL-style SQL for the synthetic_order_events.csv schema.
-- event_timestamp should be TIMESTAMPTZ (or cast before time-based analysis).

-- 1) One row per original order intent. Attempt 1 is the initial submission;
-- attempt 2, when present, is the customer's retry of the same root_order_id.
WITH order_states AS (
  SELECT
    root_order_id,
    MAX(market) AS market,
    MAX(session_type) AS session_type,
    MAX(investor_experience) AS investor_experience,
    MAX(cash_status) AS cash_status,
    MAX(CASE WHEN event_name = 'order_entry' THEN 1 ELSE 0 END) AS entered,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_submit' THEN 1 ELSE 0 END) AS initially_submitted,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_accepted' THEN 1 ELSE 0 END) AS initially_accepted,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_rejected' THEN 1 ELSE 0 END) AS initially_rejected,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_rejected' THEN rejection_reason END) AS initial_rejection_reason,
    MAX(CASE WHEN attempt_no = 2 AND event_name = 'order_retry' THEN 1 ELSE 0 END) AS retried,
    MAX(CASE WHEN event_name = 'order_filled' THEN 1 ELSE 0 END) AS eventually_filled
  FROM analytics_order_events
  GROUP BY root_order_id
)
SELECT
  SUM(entered) AS order_entry_orders,
  SUM(initially_submitted) AS order_submit_orders,
  SUM(initially_accepted) AS initial_accept_orders,
  SUM(initially_rejected) AS initial_reject_orders,
  SUM(eventually_filled) AS eventual_fill_orders,
  ROUND(100.0 * SUM(initially_submitted) / NULLIF(SUM(entered), 0), 1) AS submit_after_entry_pct,
  ROUND(100.0 * SUM(initially_accepted) / NULLIF(SUM(initially_submitted), 0), 1) AS initial_accept_after_submit_pct,
  ROUND(100.0 * SUM(eventually_filled) / NULLIF(SUM(initially_submitted), 0), 1) AS eventual_fill_after_submit_pct
FROM order_states;

-- 2) For each initial rejection reason, measure retry and eventual recovery.
WITH order_states AS (
  SELECT
    root_order_id,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_rejected' THEN rejection_reason END) AS initial_rejection_reason,
    MAX(CASE WHEN attempt_no = 2 AND event_name = 'order_retry' THEN 1 ELSE 0 END) AS retried,
    MAX(CASE WHEN event_name = 'order_filled' THEN 1 ELSE 0 END) AS eventually_filled
  FROM analytics_order_events
  GROUP BY root_order_id
)
SELECT
  initial_rejection_reason AS rejection_reason,
  COUNT(*) AS rejected_orders,
  SUM(retried) AS retry_orders,
  ROUND(100.0 * SUM(retried) / NULLIF(COUNT(*), 0), 1) AS retry_rate_pct,
  SUM(eventually_filled) AS eventual_fill_orders,
  ROUND(100.0 * SUM(eventually_filled) / NULLIF(COUNT(*), 0), 1) AS recovery_rate_pct
FROM order_states
WHERE initial_rejection_reason IS NOT NULL
GROUP BY initial_rejection_reason
ORDER BY rejected_orders DESC, rejection_reason;

-- 3) Compare submission, initial rejection, and eventual fill by customer/order segment.
WITH order_states AS (
  SELECT
    root_order_id,
    MAX(market) AS market,
    MAX(session_type) AS session_type,
    MAX(investor_experience) AS investor_experience,
    MAX(cash_status) AS cash_status,
    MAX(CASE WHEN event_name = 'order_entry' THEN 1 ELSE 0 END) AS entered,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_submit' THEN 1 ELSE 0 END) AS initially_submitted,
    MAX(CASE WHEN attempt_no = 1 AND event_name = 'order_rejected' THEN 1 ELSE 0 END) AS initially_rejected,
    MAX(CASE WHEN event_name = 'order_filled' THEN 1 ELSE 0 END) AS eventually_filled
  FROM analytics_order_events
  GROUP BY root_order_id
), segment_rows AS (
  SELECT 'market' AS segment, market AS segment_value, * FROM order_states
  UNION ALL SELECT 'session_type', session_type, * FROM order_states
  UNION ALL SELECT 'investor_experience', investor_experience, * FROM order_states
  UNION ALL SELECT 'cash_status', cash_status, * FROM order_states
)
SELECT
  segment,
  segment_value,
  SUM(entered) AS order_entries,
  ROUND(100.0 * SUM(initially_submitted) / NULLIF(SUM(entered), 0), 1) AS submit_rate_pct,
  ROUND(100.0 * SUM(initially_rejected) / NULLIF(SUM(initially_submitted), 0), 1) AS initial_rejection_rate_pct,
  ROUND(100.0 * SUM(eventually_filled) / NULLIF(SUM(initially_submitted), 0), 1) AS eventual_fill_rate_pct
FROM segment_rows
GROUP BY segment, segment_value
ORDER BY segment, segment_value;
