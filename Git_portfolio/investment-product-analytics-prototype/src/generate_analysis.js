const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const dataDir = path.join(root, 'data');
const outputDir = path.join(root, 'outputs');
fs.mkdirSync(dataDir, { recursive: true });
fs.mkdirSync(outputDir, { recursive: true });

// A fixed pseudo-random generator makes every run reproducible.
let state = 20260901;
function random() {
  state = (state * 1664525 + 1013904223) >>> 0;
  return state / 4294967296;
}

const users = [];
const events = [];
const channels = ['organic', 'paid_search', 'referral', 'partner'];
const channelWeights = [0.34, 0.27, 0.22, 0.17];
const start = new Date('2026-01-05T00:00:00Z');
const isoDay = (date) => date.toISOString().slice(0, 10);
const addDays = (date, days) => new Date(date.getTime() + days * 86400000);
const sampleChannel = () => {
  const draw = random();
  let accumulated = 0;
  for (let index = 0; index < channels.length; index += 1) {
    accumulated += channelWeights[index];
    if (draw <= accumulated) return channels[index];
  }
  return channels[channels.length - 1];
};
const addEvent = (user, name, date) => events.push({
  user_id: user.id,
  signup_week: user.signupWeek,
  acquisition_channel: user.channel,
  variant: user.variant,
  event_name: name,
  event_date: isoDay(date),
});

for (let index = 0; index < 6000; index += 1) {
  const signupDate = addDays(start, Math.floor(random() * 84));
  const user = {
    id: `u${String(index + 1).padStart(4, '0')}`,
    channel: sampleChannel(),
    variant: random() < 0.5 ? 'control' : 'guided',
    signupDate,
    signupWeek: isoDay(addDays(signupDate, -((signupDate.getUTCDay() + 6) % 7))),
  };
  users.push(user);
  addEvent(user, 'sign_up', signupDate);

  const channelLift = user.channel === 'referral' ? 0.04 : user.channel === 'paid_search' ? -0.03 : 0;
  const guidedLift = user.variant === 'guided' ? 0.07 : 0;
  if (random() < 0.83 + channelLift) {
    addEvent(user, 'kyc_start', addDays(signupDate, 0));
    // The scenario models identity verification as the key onboarding friction.
    if (random() < 0.59 + guidedLift) {
      addEvent(user, 'kyc_complete', addDays(signupDate, 1));
      if (random() < 0.75 + (user.variant === 'guided' ? 0.03 : 0)) {
        addEvent(user, 'first_deposit', addDays(signupDate, 2));
        if (random() < 0.73 + (user.variant === 'guided' ? 0.04 : 0)) {
          addEvent(user, 'first_trade', addDays(signupDate, 3));
          if (random() < 0.43 + (user.channel === 'referral' ? 0.05 : 0)) {
            addEvent(user, 'day7_return', addDays(signupDate, 7));
          }
        }
      }
    }
  }
}

const hasEvent = (userId, name) => events.some((event) => event.user_id === userId && event.event_name === name);
const stageNames = [
  ['sign_up', '가입'],
  ['kyc_start', '본인확인 시작'],
  ['kyc_complete', '본인확인 완료'],
  ['first_deposit', '첫 입금'],
  ['first_trade', '첫 매수'],
];
const countUsers = (predicate) => users.filter(predicate).length;
const funnel = stageNames.map(([key, label], index) => {
  const usersAtStage = countUsers((user) => hasEvent(user.id, key));
  const previous = index === 0 ? users.length : countUsers((user) => hasEvent(user.id, stageNames[index - 1][0]));
  return { stage: key, label, users: usersAtStage, rate_from_previous_pct: Number((100 * usersAtStage / previous).toFixed(1)), rate_from_signup_pct: Number((100 * usersAtStage / users.length).toFixed(1)) };
});
const byVariant = ['control', 'guided'].map((variant) => {
  const group = users.filter((user) => user.variant === variant);
  const kycStarts = group.filter((user) => hasEvent(user.id, 'kyc_start')).length;
  const kycCompletes = group.filter((user) => hasEvent(user.id, 'kyc_complete')).length;
  const firstTrades = group.filter((user) => hasEvent(user.id, 'first_trade')).length;
  return {
    variant,
    users: group.length,
    kyc_completion_after_start_pct: Number((100 * kycCompletes / kycStarts).toFixed(1)),
    first_trade_conversion_pct: Number((100 * firstTrades / group.length).toFixed(1)),
  };
});
const cohorts = [...new Set(users.map((user) => user.signupWeek))].sort().map((week) => {
  const group = users.filter((user) => user.signupWeek === week && hasEvent(user.id, 'first_trade'));
  const returned = group.filter((user) => hasEvent(user.id, 'day7_return')).length;
  return { signup_week: week, first_trade_users: group.length, day7_return_rate_pct: group.length ? Number((100 * returned / group.length).toFixed(1)) : 0 };
});

const largestDrop = funnel.slice(1).reduce((largest, row) => row.rate_from_previous_pct < largest.rate_from_previous_pct ? row : largest);
const control = byVariant.find((row) => row.variant === 'control');
const guided = byVariant.find((row) => row.variant === 'guided');
const summary = {
  scope_notice: 'Synthetic portfolio data only. Not real customer, transaction, experiment, or business performance.',
  population: users.length,
  funnel,
  variant_comparison: byVariant,
  cohorts,
  interpretation: {
    largest_funnel_drop: `${largestDrop.label}: ${largestDrop.rate_from_previous_pct}% conversion from the preceding stage`,
    guided_first_trade_lift_pp: Number((guided.first_trade_conversion_pct - control.first_trade_conversion_pct).toFixed(1)),
    recommendation: 'In a real product, validate the identity-verification handoff with event-quality checks and a pre-registered experiment before rolling out any change.',
  },
};

const escapeCsv = (value) => String(value).includes(',') ? `"${String(value).replaceAll('"', '""')}"` : value;
const headers = Object.keys(events[0]);
fs.writeFileSync(path.join(dataDir, 'synthetic_events.csv'), [headers.join(','), ...events.map((event) => headers.map((header) => escapeCsv(event[header])).join(','))].join('\n'));
fs.writeFileSync(path.join(outputDir, 'analysis_summary.json'), JSON.stringify(summary, null, 2));

const svgText = (x, y, text, size = 16, weight = 400, fill = '#14213d') => `<text x="${x}" y="${y}" font-family="Arial, sans-serif" font-size="${size}" font-weight="${weight}" fill="${fill}">${text}</text>`;
const funnelSvg = (() => {
  const bars = funnel.map((row, index) => {
    const width = Math.round(740 * row.users / users.length);
    const y = 108 + index * 76;
    return `${svgText(30, y + 27, row.label, 16, 600)}<rect x="245" y="${y}" width="${width}" height="36" rx="7" fill="#13a89e"/>${svgText(255 + width, y + 25, `${row.users.toLocaleString()}명 · ${row.rate_from_signup_pct}%`, 14, 600, '#415166')}`;
  }).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="530" viewBox="0 0 1100 530"><rect width="1100" height="530" fill="#f7fafc"/>${svgText(30, 48, 'Synthetic investment-app onboarding funnel', 28, 700)}${svgText(30, 75, 'Portfolio simulation · 6,000 fictional users', 14, 400, '#62748a')}${bars}${svgText(30, 495, 'Interpretation: identify the lowest step-to-step conversion before proposing an experiment.', 14, 400, '#62748a')}</svg>`;
})();
const cohortSvg = (() => {
  const cells = cohorts.map((row, index) => {
    const value = row.day7_return_rate_pct;
    const shade = Math.round(235 - value * 2.2);
    const x = 32 + index * 86;
    return `<rect x="${x}" y="160" width="72" height="90" rx="6" fill="rgb(19, ${Math.max(110, shade)}, ${Math.max(120, shade + 10)})"/>${svgText(x + 7, 285, row.signup_week.slice(5), 12, 600, '#415166')}${svgText(x + 13, 213, `${value}%`, 16, 700, '#ffffff')}`;
  }).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="360" viewBox="0 0 1100 360"><rect width="1100" height="360" fill="#f7fafc"/>${svgText(30, 48, 'Day-7 return rate among first-trade users', 28, 700)}${svgText(30, 75, 'Synthetic cohort view · each cell is a signup-week cohort', 14, 400, '#62748a')}${svgText(32, 130, 'Signup week', 14, 600)}${cells}${svgText(30, 335, 'Use cohort movement to distinguish onboarding conversion from early engagement.', 14, 400, '#62748a')}</svg>`;
})();
fs.writeFileSync(path.join(outputDir, 'funnel.svg'), funnelSvg);
fs.writeFileSync(path.join(outputDir, 'cohort.svg'), cohortSvg);

const portfolioSummary = `# 분석 결과 요약\n\n> 결과는 시뮬레이션 데이터에서만 유효합니다.\n\n## 핵심 관찰\n\n- 가장 낮은 단계 전환: **${largestDrop.label} ${largestDrop.rate_from_previous_pct}%**\n- 안내형 온보딩의 첫 매수 전환율: **${guided.first_trade_conversion_pct}%** (대조군 대비 **+${summary.interpretation.guided_first_trade_lift_pp}%p**)\n- 다음 검증: 본인확인 구간 이벤트 품질, 시장 이벤트 영향, 세그먼트별 가드레일 지표를 포함한 실제 실험 설계\n\n## 액션 제안\n\n1. 본인확인 시작 후 이탈 원인을 화면·오류 코드·처리 시간별로 분해한다.\n2. 안내형 흐름은 실제 무작위 실험으로 검증하고, 첫 매수뿐 아니라 민원·재시도·완료 시간 등 가드레일을 함께 본다.\n3. 첫 매수 이후 7일 재방문이 낮은 코호트에는 교육 콘텐츠·관심 종목 설정 등 후속 경험을 별도로 가설화한다.\n`;
fs.writeFileSync(path.join(outputDir, 'portfolio-summary.md'), portfolioSummary);
console.log(JSON.stringify({ population: users.length, events: events.length, output: outputDir, largestDrop: summary.interpretation.largest_funnel_drop }, null, 2));
