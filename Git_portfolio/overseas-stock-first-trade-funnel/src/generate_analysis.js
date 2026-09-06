const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const dataDir = path.join(root, 'data');
const outputDir = path.join(root, 'outputs');
fs.mkdirSync(dataDir, { recursive: true });
fs.mkdirSync(outputDir, { recursive: true });

// Fixed seed: the same scenario always produces the same portfolio outputs.
let state = 20260902;
const random = () => {
  state = (state * 1664525 + 1013904223) >>> 0;
  return state / 4294967296;
};
const start = new Date('2026-01-05T00:00:00Z');
const addDays = (date, days) => new Date(date.getTime() + days * 86400000);
const isoDay = (date) => date.toISOString().slice(0, 10);
const pick = (yesProbability) => random() < yesProbability;

const scenario = {
  population: 6000,
  overseas_home_visit_rate: 0.72,
  exchange_info_view_rate: 0.76,
  exchange_complete_rate: 0.64,
  order_submit_rate: 0.78,
  order_fill_rate: 0.86,
  new_investor_exchange_lift: 0.08,
  market_hours_fill_lift: 0.07,
};
const events = [];
const users = [];
const stageNames = [
  ['sign_up', '가입'],
  ['overseas_home_view', '해외주식 화면 진입'],
  ['exchange_info_view', '환전 안내 확인'],
  ['exchange_complete', '환전 완료'],
  ['order_submit', '주문 제출'],
  ['order_filled', '첫 해외주식 체결'],
];

function addEvent(user, eventName, eventDate) {
  events.push({
    user_id: user.id,
    signup_week: user.signupWeek,
    investor_experience: user.experience,
    cash_status: user.cashStatus,
    session_type: user.sessionType,
    event_name: eventName,
    event_date: isoDay(eventDate),
  });
  user.stages.add(eventName);
  if (eventName === 'order_filled') user.firstFillDate = eventDate;
}

for (let index = 0; index < scenario.population; index += 1) {
  const signupDate = addDays(start, Math.floor(random() * 70));
  const user = {
    id: `u${String(index + 1).padStart(4, '0')}`,
    signupWeek: isoDay(addDays(signupDate, -((signupDate.getUTCDay() + 6) % 7))),
    experience: pick(0.58) ? 'new_investor' : 'experienced_investor',
    cashStatus: pick(0.62) ? 'cash_available' : 'exchange_required',
    sessionType: pick(0.67) ? 'market_hours' : 'after_hours',
    stages: new Set(),
    firstFillDate: null,
  };
  users.push(user);
  addEvent(user, 'sign_up', signupDate);

  if (pick(scenario.overseas_home_visit_rate)) {
    addEvent(user, 'overseas_home_view', signupDate);
    if (pick(scenario.exchange_info_view_rate + (user.cashStatus === 'exchange_required' ? 0.07 : 0))) {
      addEvent(user, 'exchange_info_view', addDays(signupDate, 1));
      const exchangeRate = scenario.exchange_complete_rate +
        (user.experience === 'new_investor' ? scenario.new_investor_exchange_lift : 0) +
        (user.cashStatus === 'cash_available' ? 0.13 : 0);
      if (pick(exchangeRate)) {
        addEvent(user, 'exchange_complete', addDays(signupDate, 1));
        if (pick(scenario.order_submit_rate + (user.experience === 'experienced_investor' ? 0.05 : 0))) {
          addEvent(user, 'order_submit', addDays(signupDate, 2));
          if (pick(scenario.order_fill_rate + (user.sessionType === 'market_hours' ? scenario.market_hours_fill_lift : -0.10))) {
            addEvent(user, 'order_filled', addDays(signupDate, 3));
            if (pick(0.46 + (user.experience === 'experienced_investor' ? 0.05 : 0))) {
              // Retention is explicitly seven days after the first fill, not after sign-up.
              addEvent(user, 'day7_return_after_fill', addDays(user.firstFillDate, 7));
            }
          }
        }
      }
    }
  }
}

const countAtStage = (group, stage) => group.filter((user) => user.stages.has(stage)).length;
const funnel = stageNames.map(([stage, label], index) => {
  const usersAtStage = countAtStage(users, stage);
  const previousStage = index ? stageNames[index - 1][0] : null;
  const previousUsers = previousStage ? countAtStage(users, previousStage) : users.length;
  return {
    stage,
    label,
    users: usersAtStage,
    rate_from_previous_pct: Number((100 * usersAtStage / previousUsers).toFixed(1)),
    rate_from_signup_pct: Number((100 * usersAtStage / users.length).toFixed(1)),
  };
});

function conversionBySegment(field) {
  return [...new Set(users.map((user) => user[field]))].sort().map((value) => {
    const group = users.filter((user) => user[field] === value);
    const submitted = countAtStage(group, 'order_submit');
    const filled = countAtStage(group, 'order_filled');
    return {
      segment: field,
      value,
      users: group.length,
      exchange_complete_pct: Number((100 * countAtStage(group, 'exchange_complete') / group.length).toFixed(1)),
      order_submit_pct: Number((100 * submitted / group.length).toFixed(1)),
      order_fill_after_submit_pct: submitted ? Number((100 * filled / submitted).toFixed(1)) : null,
      first_fill_pct: Number((100 * filled / group.length).toFixed(1)),
    };
  });
}

const cohorts = [...new Set(users.map((user) => user.signupWeek))].sort().map((week) => {
  const filled = users.filter((user) => user.signupWeek === week && user.stages.has('order_filled'));
  const returned = filled.filter((user) => user.stages.has('day7_return_after_fill')).length;
  return {
    signup_week: week,
    first_fill_users: filled.length,
    day7_return_after_fill_pct: filled.length ? Number((100 * returned / filled.length).toFixed(1)) : null,
  };
});

const largestDrop = funnel.slice(1).reduce((lowest, row) => row.rate_from_previous_pct < lowest.rate_from_previous_pct ? row : lowest);
const summary = {
  scope_notice: 'Synthetic portfolio scenario only. It is not customer data, production trading behavior, investment advice, or business performance.',
  scenario_parameters: scenario,
  funnel,
  segment_conversion: ['experience', 'cashStatus', 'sessionType'].flatMap(conversionBySegment),
  cohorts,
  interpretation: {
    largest_drop: `${largestDrop.label}: ${largestDrop.rate_from_previous_pct}% from the preceding stage`,
    next_step: 'In production, validate exchange eligibility, price/FX availability, order rejection reasons, market session, and customer-impact guardrails before changing the flow.',
  },
};

const escapeCsv = (value) => String(value).includes(',') ? `"${String(value).replaceAll('"', '""')}"` : value;
const headers = Object.keys(events[0]);
fs.writeFileSync(path.join(dataDir, 'synthetic_overseas_trade_events.csv'), [headers.join(','), ...events.map((event) => headers.map((header) => escapeCsv(event[header])).join(',')).join('\n')].join('\n'));
fs.writeFileSync(path.join(outputDir, 'analysis_summary.json'), JSON.stringify(summary, null, 2));
fs.writeFileSync(path.join(outputDir, 'portfolio-summary.md'), `# 해외주식 첫 거래 퍼널 분석\n\n> 모든 결과는 가상 시나리오에서만 유효합니다.\n\n- 가입자: ${users.length.toLocaleString()}명\n- 첫 해외주식 체결: ${funnel.at(-1).users.toLocaleString()}명 (${funnel.at(-1).rate_from_signup_pct}%)\n- 가장 큰 이탈: ${summary.interpretation.largest_drop}\n\n실제 도입 전에는 환전 가능 여부, 주문 거절 사유, 시장 운영 시간, 고객 불편 지표를 포함해 검증해야 합니다.\n`);
console.log(JSON.stringify({ users: users.length, events: events.length, largestDrop: summary.interpretation.largest_drop }, null, 2));
