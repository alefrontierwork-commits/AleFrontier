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
const start = new Date('2026-01-05T00:00:00Z');
const addDays = (date, days) => new Date(date.getTime() + days * 86400000);
const isoDay = (date) => date.toISOString().slice(0, 10);

const scenario = {
  population: 6000,
  search_rate: 0.70,
  watchlist_add_rate: 0.66,
  alert_set_rate: 0.48,
  alert_sent_rate: 0.81,
  alert_click_rate: 0.54,
  direct_detail_view_rate: 0.45,
  buy_after_alert_click_rate: 0.38,
  buy_after_direct_detail_rate: 0.24,
};
const users = [];
const events = [];

function addEvent(user, eventName, eventDate) {
  events.push({
    user_id: user.id,
    signup_week: user.signupWeek,
    market: user.market,
    volatility_band: user.volatilityBand,
    investor_experience: user.experience,
    event_name: eventName,
    event_date: isoDay(eventDate),
  });
  user.events.add(eventName);
  if (eventName === 'first_buy') user.firstBuyDate = eventDate;
}

for (let index = 0; index < scenario.population; index += 1) {
  const signupDate = addDays(start, Math.floor(random() * 70));
  const user = {
    id: `u${String(index + 1).padStart(4, '0')}`,
    signupWeek: isoDay(addDays(signupDate, -((signupDate.getUTCDay() + 6) % 7))),
    market: pick(0.56) ? 'domestic' : 'overseas',
    volatilityBand: pick(0.42) ? 'high_volatility' : 'low_volatility',
    experience: pick(0.57) ? 'new_investor' : 'experienced_investor',
    events: new Set(),
    firstBuyDate: null,
  };
  users.push(user);
  addEvent(user, 'sign_up', signupDate);

  if (!pick(scenario.search_rate)) continue;
  addEvent(user, 'stock_search', signupDate);
  if (!pick(scenario.watchlist_add_rate + (user.experience === 'new_investor' ? 0.04 : 0))) continue;
  addEvent(user, 'watchlist_add', addDays(signupDate, 1));

  const alertSet = pick(scenario.alert_set_rate + (user.volatilityBand === 'high_volatility' ? 0.10 : 0));
  if (alertSet) {
    addEvent(user, 'price_alert_set', addDays(signupDate, 1));
    if (pick(scenario.alert_sent_rate)) {
      addEvent(user, 'price_alert_sent', addDays(signupDate, 3));
      if (pick(scenario.alert_click_rate + (user.market === 'overseas' ? 0.05 : 0))) {
        addEvent(user, 'price_alert_click', addDays(signupDate, 3));
        addEvent(user, 'stock_detail_view', addDays(signupDate, 3));
        if (pick(scenario.buy_after_alert_click_rate + (user.experience === 'experienced_investor' ? 0.05 : 0))) {
          addEvent(user, 'first_buy', addDays(signupDate, 4));
        }
      }
    }
  } else if (pick(scenario.direct_detail_view_rate)) {
    // Non-setters can still buy; they follow a direct discovery path instead of the alert path.
    addEvent(user, 'stock_detail_view', addDays(signupDate, 2));
    if (pick(scenario.buy_after_direct_detail_rate + (user.experience === 'experienced_investor' ? 0.05 : 0))) {
      addEvent(user, 'first_buy', addDays(signupDate, 3));
    }
  }
  if (user.firstBuyDate && pick(0.44 + (user.experience === 'experienced_investor' ? 0.05 : 0))) {
    addEvent(user, 'day7_return_after_buy', addDays(user.firstBuyDate, 7));
  }
}

const count = (group, eventName) => group.filter((user) => user.events.has(eventName)).length;
const engagementStages = [
  ['sign_up', '가입'],
  ['stock_search', '종목 검색'],
  ['watchlist_add', '관심 종목 등록'],
];
const funnel = engagementStages.map(([stage, label], index) => {
  const usersAtStage = count(users, stage);
  const previous = index ? count(users, engagementStages[index - 1][0]) : users.length;
  return { stage, label, users: usersAtStage, rate_from_previous_pct: Number((100 * usersAtStage / previous).toFixed(1)), rate_from_signup_pct: Number((100 * usersAtStage / users.length).toFixed(1)) };
});

const alertCohorts = ['alert_set', 'alert_not_set'].map((cohort) => {
  const group = users.filter((user) => cohort === 'alert_set' ? user.events.has('price_alert_set') : user.events.has('watchlist_add') && !user.events.has('price_alert_set'));
  const buyers = count(group, 'first_buy');
  return {
    cohort,
    watchlist_users: group.length,
    alert_sent_users: count(group, 'price_alert_sent'),
    alert_click_users: count(group, 'price_alert_click'),
    detail_view_users: count(group, 'stock_detail_view'),
    first_buy_users: buyers,
    first_buy_conversion_pct: group.length ? Number((100 * buyers / group.length).toFixed(1)) : null,
  };
});

function segmentComparison(field) {
  return [...new Set(users.map((user) => user[field]))].sort().map((value) => {
    const group = users.filter((user) => user[field] === value && user.events.has('watchlist_add'));
    const setters = group.filter((user) => user.events.has('price_alert_set'));
    const nonSetters = group.filter((user) => !user.events.has('price_alert_set'));
    return {
      segment: field,
      value,
      watchlist_users: group.length,
      alert_set_rate_pct: group.length ? Number((100 * setters.length / group.length).toFixed(1)) : null,
      setter_first_buy_pct: setters.length ? Number((100 * count(setters, 'first_buy') / setters.length).toFixed(1)) : null,
      non_setter_first_buy_pct: nonSetters.length ? Number((100 * count(nonSetters, 'first_buy') / nonSetters.length).toFixed(1)) : null,
    };
  });
}

const cohorts = [...new Set(users.map((user) => user.signupWeek))].sort().map((week) => {
  const buyers = users.filter((user) => user.signupWeek === week && user.events.has('first_buy'));
  const returns = count(buyers, 'day7_return_after_buy');
  return { signup_week: week, first_buy_users: buyers.length, day7_return_after_buy_pct: buyers.length ? Number((100 * returns / buyers.length).toFixed(1)) : null };
});

const setter = alertCohorts.find((row) => row.cohort === 'alert_set');
const nonSetter = alertCohorts.find((row) => row.cohort === 'alert_not_set');
const summary = {
  scope_notice: 'Synthetic portfolio scenario only. Alert setters are self-selected in this scenario; the observed conversion difference is not causal evidence.',
  scenario_parameters: scenario,
  engagement_funnel: funnel,
  alert_cohort_conversion: alertCohorts,
  segment_comparison: ['market', 'volatilityBand', 'experience'].flatMap(segmentComparison),
  cohorts,
  interpretation: {
    alert_setter_conversion_gap_pp: Number((setter.first_buy_conversion_pct - nonSetter.first_buy_conversion_pct).toFixed(1)),
    recommendation: 'Use a randomized notification or alert-setup experiment before attributing any conversion difference to the alert feature. Monitor notification opt-out, complaint, and order-error guardrails.',
  },
};

const escapeCsv = (value) => String(value).includes(',') ? `"${String(value).replaceAll('"', '""')}"` : value;
const headers = Object.keys(events[0]);
fs.writeFileSync(path.join(dataDir, 'synthetic_watchlist_alert_events.csv'), [headers.join(','), ...events.map((row) => headers.map((header) => escapeCsv(row[header])).join(',')).join('\n')].join('\n'));
fs.writeFileSync(path.join(outputDir, 'analysis_summary.json'), JSON.stringify(summary, null, 2));
fs.writeFileSync(path.join(outputDir, 'portfolio-summary.md'), `# 관심 종목·가격 알림의 첫 매수 전환 분석\n\n> 결과는 가상 시나리오의 관찰값이며 인과 효과를 뜻하지 않습니다.\n\n- 관심 종목 등록: ${funnel.at(-1).users.toLocaleString()}명\n- 알림 설정군 첫 매수 전환: ${setter.first_buy_conversion_pct}%\n- 알림 미설정군 첫 매수 전환: ${nonSetter.first_buy_conversion_pct}%\n- 차이: ${summary.interpretation.alert_setter_conversion_gap_pp}%p\n\n실제 적용 전에는 무작위 실험과 알림 해제·민원·주문 오류 같은 고객 영향 지표를 함께 검증해야 합니다.\n`);
console.log(JSON.stringify({ users: users.length, events: events.length, alertSetterGapPp: summary.interpretation.alert_setter_conversion_gap_pp }, null, 2));
