const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const dataDir = path.join(root, 'data');
const outputDir = path.join(root, 'outputs');
fs.mkdirSync(dataDir, { recursive: true });
fs.mkdirSync(outputDir, { recursive: true });

let state = 20260902;
const random = () => {
  state = (state * 1664525 + 1013904223) >>> 0;
  return state / 4294967296;
};
const pick = (probability) => random() < probability;
const start = new Date('2026-02-02T00:00:00Z');
const addMinutes = (date, minutes) => new Date(date.getTime() + minutes * 60000);
const isoTime = (date) => date.toISOString();

const scenario = {
  order_intents: 5000,
  submit_rate: 0.86,
  retry_rates: { insufficient_balance: 0.54, market_closed: 0.43, price_limit: 0.49, instrument_unavailable: 0.28 },
  fill_rate_after_acceptance: 0.91,
};
const orderIntents = [];
const events = [];

function addEvent(intent, attemptNo, eventName, eventTime, rejectionReason = null) {
  events.push({
    root_order_id: intent.id,
    order_id: `${intent.id}_a${attemptNo}`,
    attempt_no: attemptNo,
    market: intent.market,
    session_type: intent.sessionType,
    investor_experience: intent.experience,
    cash_status: intent.cashStatus,
    event_name: eventName,
    event_timestamp: isoTime(eventTime),
    rejection_reason: rejectionReason || '',
  });
}

function rejectionReason(intent) {
  if (intent.cashStatus === 'insufficient_balance' && pick(0.34)) return 'insufficient_balance';
  if (intent.sessionType === 'after_hours' && pick(0.24)) return 'market_closed';
  if (intent.volatilityBand === 'high_volatility' && pick(0.13)) return 'price_limit';
  if (intent.market === 'overseas' && pick(0.07)) return 'instrument_unavailable';
  return null;
}

function resolveAttempt(intent, attemptNo, submittedAt, allowRejection) {
  const reason = allowRejection ? rejectionReason(intent) : null;
  if (reason) {
    addEvent(intent, attemptNo, 'order_rejected', addMinutes(submittedAt, 1), reason);
    return { status: 'rejected', reason };
  }
  addEvent(intent, attemptNo, 'order_accepted', addMinutes(submittedAt, 1));
  if (pick(scenario.fill_rate_after_acceptance + (intent.sessionType === 'market_hours' ? 0.03 : -0.08))) {
    addEvent(intent, attemptNo, 'order_filled', addMinutes(submittedAt, 3));
    return { status: 'filled', reason: null };
  }
  return { status: 'accepted_unfilled', reason: null };
}

for (let index = 0; index < scenario.order_intents; index += 1) {
  const entryTime = addMinutes(start, Math.floor(random() * 21 * 24 * 60));
  const intent = {
    id: `ord_${String(index + 1).padStart(5, '0')}`,
    market: pick(0.57) ? 'domestic' : 'overseas',
    sessionType: pick(0.68) ? 'market_hours' : 'after_hours',
    experience: pick(0.55) ? 'new_investor' : 'experienced_investor',
    cashStatus: pick(0.78) ? 'available' : 'insufficient_balance',
    volatilityBand: pick(0.40) ? 'high_volatility' : 'low_volatility',
    submitted: false,
    initial: null,
    retried: false,
    retry: null,
  };
  orderIntents.push(intent);
  addEvent(intent, 1, 'order_entry', entryTime);
  if (!pick(scenario.submit_rate)) continue;

  intent.submitted = true;
  const submittedAt = addMinutes(entryTime, 2);
  addEvent(intent, 1, 'order_submit', submittedAt);
  intent.initial = resolveAttempt(intent, 1, submittedAt, true);

  if (intent.initial.status === 'rejected' && pick(scenario.retry_rates[intent.initial.reason])) {
    intent.retried = true;
    const retryAt = addMinutes(submittedAt, 15);
    addEvent(intent, 2, 'order_retry', retryAt);
    addEvent(intent, 2, 'order_submit', retryAt);
    // A retry represents a corrected order. It can still remain unfilled, but is not rejected for the same simulated issue.
    intent.retry = resolveAttempt(intent, 2, retryAt, false);
  }
}

const submitted = orderIntents.filter((row) => row.submitted);
const rejected = submitted.filter((row) => row.initial.status === 'rejected');
const eventualFilled = (intent) => intent.initial.status === 'filled' || intent.retry?.status === 'filled';
const filled = submitted.filter(eventualFilled);
const funnel = [
  { stage: 'order_entry', label: '주문 진입', orders: orderIntents.length },
  { stage: 'order_submit', label: '주문 제출', orders: submitted.length, rate_after_entry_pct: Number((100 * submitted.length / orderIntents.length).toFixed(1)) },
  { stage: 'initial_accept', label: '최초 주문 접수', orders: submitted.length - rejected.length, rate_after_submit_pct: Number((100 * (submitted.length - rejected.length) / submitted.length).toFixed(1)) },
  // This includes fills after a corrected retry, so its denominator remains all submitted orders.
  { stage: 'eventual_fill', label: '최종 체결', orders: filled.length, rate_after_submit_pct: Number((100 * filled.length / submitted.length).toFixed(1)) },
];

const rejectionAnalysis = Object.keys(scenario.retry_rates).map((reason) => {
  const group = rejected.filter((row) => row.initial.reason === reason);
  const retried = group.filter((row) => row.retried);
  const recovered = group.filter(eventualFilled);
  return {
    rejection_reason: reason,
    rejected_orders: group.length,
    retry_orders: retried.length,
    retry_rate_pct: group.length ? Number((100 * retried.length / group.length).toFixed(1)) : null,
    eventual_fill_orders: recovered.length,
    recovery_rate_pct: group.length ? Number((100 * recovered.length / group.length).toFixed(1)) : null,
  };
});

function segmentAnalysis(field) {
  return [...new Set(orderIntents.map((row) => row[field]))].sort().map((value) => {
    const group = orderIntents.filter((row) => row[field] === value);
    const groupSubmitted = group.filter((row) => row.submitted);
    const groupRejected = groupSubmitted.filter((row) => row.initial.status === 'rejected');
    return {
      segment: field,
      value,
      order_entries: group.length,
      submit_rate_pct: Number((100 * groupSubmitted.length / group.length).toFixed(1)),
      initial_rejection_rate_pct: groupSubmitted.length ? Number((100 * groupRejected.length / groupSubmitted.length).toFixed(1)) : null,
      eventual_fill_rate_pct: groupSubmitted.length ? Number((100 * groupSubmitted.filter(eventualFilled).length / groupSubmitted.length).toFixed(1)) : null,
    };
  });
}

const summary = {
  scope_notice: 'Synthetic portfolio scenario only. Rejection rates and recovery outcomes are not production performance or evidence of a product defect.',
  scenario_parameters: scenario,
  funnel,
  rejection_analysis: rejectionAnalysis,
  segment_analysis: ['market', 'sessionType', 'experience', 'cashStatus'].flatMap(segmentAnalysis),
  interpretation: {
    largest_rejection_reason: rejectionAnalysis.reduce((largest, row) => row.rejected_orders > largest.rejected_orders ? row : largest).rejection_reason,
    recommendation: 'Validate event definitions and order-state transitions first; then test reason-specific guidance, pre-submit balance checks, market-session messaging, and retry UX with customer-protection guardrails.',
  },
};

const csv = (rows, fields) => [fields.join(','), ...rows.map((row) => fields.map((field) => row[field]).join(',')).join('\n')].join('\n');
const headers = Object.keys(events[0]);
fs.writeFileSync(path.join(dataDir, 'synthetic_order_events.csv'), csv(events, headers));
fs.writeFileSync(path.join(outputDir, 'analysis_summary.json'), JSON.stringify(summary, null, 2));
fs.writeFileSync(path.join(outputDir, 'portfolio-summary.md'), `# 주문 실패·거절 원인 분석\n\n> 결과는 가상 시나리오에서만 유효합니다.\n\n- 주문 진입: ${orderIntents.length.toLocaleString()}건\n- 최초 거절: ${rejected.length.toLocaleString()}건 (${(100 * rejected.length / submitted.length).toFixed(1)}%)\n- 최다 거절 사유: ${summary.interpretation.largest_rejection_reason}\n- 최종 체결: ${filled.length.toLocaleString()}건\n\n실제 개선 전에는 주문 상태 전이·오류 코드·고객 영향 지표를 검증해야 합니다.\n`);
console.log(JSON.stringify({ orderIntents: orderIntents.length, submitted: submitted.length, rejected: rejected.length, filled: filled.length, largestReason: summary.interpretation.largest_rejection_reason }, null, 2));
