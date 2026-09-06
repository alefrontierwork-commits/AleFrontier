const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const dataDir = path.join(root, 'data');
const outputDir = path.join(root, 'outputs');
fs.mkdirSync(dataDir, { recursive: true });
fs.mkdirSync(outputDir, { recursive: true });

// A fixed seed makes this portfolio simulation reproducible on every run.
let state = 20260902;
const random = () => {
  state = (state * 1664525 + 1013904223) >>> 0;
  return state / 4294967296;
};
const sigmoid = (value) => 1 / (1 + Math.exp(-Math.max(-30, Math.min(30, value))));
const isoDay = (offset) => new Date(Date.UTC(2026, 0, 1 + offset)).toISOString().slice(0, 10);

function createTransaction(index) {
  const day = Math.floor(index / 200);
  const amount = Math.round(10 + Math.pow(random(), 3) * 9000);
  const velocity1h = Math.floor(random() * 8);
  const newDevice = random() < 0.18 ? 1 : 0;
  const crossBorder = random() < 0.08 ? 1 : 0;
  const night = random() < 0.22 ? 1 : 0;
  const accountAgeDays = Math.floor(1 + random() * 730);
  // The label is generated from only transaction-time attributes. It is not production data.
  const fraudProbability = sigmoid(
    -5.0 + 0.00020 * amount + 0.34 * velocity1h + 1.10 * newDevice +
    1.35 * crossBorder + 0.48 * night - 0.0018 * accountAgeDays,
  );
  return {
    transaction_id: `tx_${String(index + 1).padStart(6, '0')}`,
    transaction_date: isoDay(day),
    transaction_day_index: day,
    amount,
    velocity_1h: velocity1h,
    new_device: newDevice,
    cross_border: crossBorder,
    night_transaction: night,
    account_age_days: accountAgeDays,
    is_anomalous: random() < fraudProbability ? 1 : 0,
  };
}

const transactions = Array.from({ length: 18000 }, (_, index) => createTransaction(index));
const featureNames = ['amount', 'velocity_1h', 'new_device', 'cross_border', 'night_transaction', 'account_age_days'];
const labelDelayDays = 7;
const trainEndDay = 55;
const testStartDay = trainEndDay + labelDelayDays;
const train = transactions.filter((row) => row.transaction_day_index < trainEndDay);
const test = transactions.filter((row) => row.transaction_day_index >= testStartDay);

const means = Object.fromEntries(featureNames.map((name) => [name, train.reduce((sum, row) => sum + row[name], 0) / train.length]));
const scales = Object.fromEntries(featureNames.map((name) => [name, Math.sqrt(train.reduce((sum, row) => sum + (row[name] - means[name]) ** 2, 0) / train.length) || 1]));
const vector = (row) => [1, ...featureNames.map((name) => (row[name] - means[name]) / scales[name])];

function fitLogistic(rows) {
  const weights = Array(featureNames.length + 1).fill(0);
  const learningRate = 0.12;
  for (let epoch = 0; epoch < 280; epoch += 1) {
    const gradient = Array(weights.length).fill(0);
    for (const row of rows) {
      const values = vector(row);
      const error = sigmoid(values.reduce((sum, value, index) => sum + value * weights[index], 0)) - row.is_anomalous;
      values.forEach((value, index) => { gradient[index] += error * value; });
    }
    weights.forEach((_, index) => { weights[index] -= learningRate * gradient[index] / rows.length; });
  }
  return weights;
}

const weights = fitLogistic(train);
const score = (row) => sigmoid(vector(row).reduce((sum, value, index) => sum + value * weights[index], 0));
const scoredTest = test.map((row) => ({ ...row, risk_score: score(row) })).sort((a, b) => b.risk_score - a.risk_score);

function averagePrecision(rows) {
  let found = 0;
  let sum = 0;
  const positives = rows.filter((row) => row.is_anomalous).length;
  rows.forEach((row, index) => {
    if (row.is_anomalous) { found += 1; sum += found / (index + 1); }
  });
  return positives ? sum / positives : 0;
}
const reviewCapacity = 100;
const reviewed = scoredTest.slice(0, reviewCapacity);
const positives = scoredTest.filter((row) => row.is_anomalous).length;
const caught = reviewed.filter((row) => row.is_anomalous).length;
const byAmountBand = ['0-49', '50-99', '100-499', '500+'].map((band) => {
  const [lower, upper] = band === '500+' ? [500, Infinity] : band.split('-').map(Number);
  const group = scoredTest.filter((row) => row.amount >= lower && row.amount <= upper);
  const groupPositives = group.filter((row) => row.is_anomalous).length;
  const groupCaught = reviewed.filter((row) => row.amount >= lower && row.amount <= upper && row.is_anomalous).length;
  return { amount_band: band, transactions: group.length, anomalies: groupPositives, anomalies_in_review_queue: groupCaught, recall_pct: groupPositives ? Number((100 * groupCaught / groupPositives).toFixed(1)) : 0 };
});

const summary = {
  scope_notice: 'Synthetic portfolio data only; this is not customer data, a production model, or evidence of financial-service performance.',
  validation: { train_transactions: train.length, label_delay_days: labelDelayDays, test_transactions: test.length, test_anomalies: positives },
  model: { type: 'Logistic regression implemented with batch gradient descent', features: featureNames, coefficients: Object.fromEntries(['intercept', ...featureNames].map((name, index) => [name, Number(weights[index].toFixed(4))])) },
  review_queue: { capacity: reviewCapacity, pr_auc: Number(averagePrecision(scoredTest).toFixed(4)), precision_at_100_pct: Number((100 * caught / reviewCapacity).toFixed(1)), recall_at_100_pct: positives ? Number((100 * caught / positives).toFixed(1)) : 0 },
  amount_band_review: byAmountBand,
  next_step: 'Before any real deployment, validate labels and feature availability, define review operations and false-positive guardrails, and complete privacy, fairness, and regulatory review.',
};

const csv = (rows, fields) => [fields.join(','), ...rows.map((row) => fields.map((field) => row[field]).join(','))].join('\n');
const storedFields = Object.keys(transactions[0]).filter((field) => field !== 'transaction_day_index');
fs.writeFileSync(path.join(dataDir, 'synthetic_transactions.csv'), csv(transactions, storedFields));
fs.writeFileSync(path.join(outputDir, 'analysis_summary.json'), JSON.stringify(summary, null, 2));
fs.writeFileSync(path.join(outputDir, 'review_queue.csv'), csv(reviewed, [...storedFields, 'risk_score']));
fs.writeFileSync(path.join(outputDir, 'portfolio-summary.md'), `# 이상거래 리스크 스코어링 결과\n\n> 모든 수치는 재현 가능한 시뮬레이션 데이터의 오프라인 결과입니다.\n\n- 테스트 거래: ${test.length.toLocaleString()}건\n- PR-AUC: ${summary.review_queue.pr_auc}\n- 상위 ${reviewCapacity}건 Precision: ${summary.review_queue.precision_at_100_pct}%\n- 상위 ${reviewCapacity}건 Recall: ${summary.review_queue.recall_at_100_pct}%\n\n실제 적용 전에는 레이블 품질, 특징 시점, 오탐에 따른 고객 영향, 검토 운영과 규제 요건을 별도로 검증해야 합니다.\n`);
console.log(JSON.stringify({ train: train.length, test: test.length, anomalies: positives, queue: summary.review_queue }, null, 2));
