const fs = require('fs');
const path = require('path');

const inputIndex = process.argv.indexOf('--input');
if (inputIndex < 0 || !process.argv[inputIndex + 1]) {
  throw new Error('Usage: node src/analyze_clickstream.js --input "path/to/e-shop clothing 2008.csv"');
}
const input = path.resolve(process.argv[inputIndex + 1]);
const root = path.resolve(__dirname, '..');
const outputDir = path.join(root, 'outputs');
fs.mkdirSync(outputDir, { recursive: true });

const lines = fs.readFileSync(input, 'utf8').trim().split(/\r?\n/);
const headers = lines.shift().split(';');
const index = Object.fromEntries(headers.map((name, position) => [name, position]));
const sessions = new Map();
for (const line of lines) {
  const row = line.split(';');
  const id = row[index['session ID']];
  const clickOrder = Number(row[index.order]);
  const category = row[index['page 1 (main category)']];
  const location = row[index.location];
  if (!sessions.has(id)) sessions.set(id, { clicks: 0, maxOrder: 0, firstCategory: category, firstLocation: location });
  const session = sessions.get(id);
  session.clicks += 1;
  session.maxOrder = Math.max(session.maxOrder, clickOrder);
}
const rows = [...sessions.values()];
const buckets = [
  { label: '1 click', test: (value) => value === 1 },
  { label: '2–3 clicks', test: (value) => value >= 2 && value <= 3 },
  { label: '4–6 clicks', test: (value) => value >= 4 && value <= 6 },
  { label: '7+ clicks', test: (value) => value >= 7 },
].map((bucket) => ({ label: bucket.label, sessions: rows.filter((row) => bucket.test(row.clicks)).length }));
const categoryNames = { 1: 'Trousers', 2: 'Skirts', 3: 'Blouses', 4: 'Sale' };
const categories = [1, 2, 3, 4].map((category) => {
  const group = rows.filter((row) => Number(row.firstCategory) === category);
  return { category: categoryNames[category], sessions: group.length, avg_clicks: Number((group.reduce((sum, row) => sum + row.clicks, 0) / group.length).toFixed(2)) };
}).sort((a, b) => b.avg_clicks - a.avg_clicks);
const meanClicks = Number((rows.reduce((sum, row) => sum + row.clicks, 0) / rows.length).toFixed(2));
const summary = { source: 'UCI Clickstream Data for Online Shopping (CC BY 4.0)', scope_notice: 'Actual public clickstream data. No purchase, revenue, authentication, experiment, or long-term user identifier is available.', events: lines.length, sessions: rows.length, mean_clicks_per_session: meanClicks, exploration_depth_distribution: buckets, category_comparison: categories };
fs.writeFileSync(path.join(outputDir, 'summary.json'), JSON.stringify(summary, null, 2));
const text = (x,y,value,size=15,color='14213D',weight=400) => `<text x="${x}" y="${y}" font-family="Arial" font-size="${size}" font-weight="${weight}" fill="#${color}">${value}</text>`;
const bars = buckets.map((bucket, i) => { const width = Math.round(610 * bucket.sessions / rows.length); const y = 120 + i * 65; return `${text(42,y+24,bucket.label,16,'14213D',600)}<rect x="210" y="${y}" width="${width}" height="32" rx="6" fill="#0F9D94"/>${text(220+width,y+22,`${bucket.sessions.toLocaleString()} · ${(100*bucket.sessions/rows.length).toFixed(1)}%`,14,'4B5D73',600)}`; }).join('');
fs.writeFileSync(path.join(outputDir, 'exploration_depth.svg'), `<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430"><rect width="1000" height="430" fill="#F8FAFC"/>${text(42,48,'Session exploration depth',28,'14213D',700)}${text(42,76,'Actual public clickstream · no purchase outcome in source data',14,'64748B')}${bars}${text(42,398,`Mean clicks per session: ${meanClicks}`,14,'64748B')}</svg>`);
const categoryBars = categories.map((row, i) => { const width = Math.round(180 * row.avg_clicks); const y = 120 + i*65; return `${text(42,y+24,row.category,16,'14213D',600)}<rect x="220" y="${y}" width="${width}" height="32" rx="6" fill="#E58B35"/>${text(230+width,y+22,`${row.avg_clicks} clicks · ${row.sessions.toLocaleString()} sessions`,14,'4B5D73',600)}`; }).join('');
fs.writeFileSync(path.join(outputDir, 'category_comparison.svg'), `<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430"><rect width="1000" height="430" fill="#F8FAFC"/>${text(42,48,'Exploration depth by first product category',28,'14213D',700)}${text(42,76,'Average clicks per session; descriptive comparison only',14,'64748B')}${categoryBars}</svg>`);
const highest = categories[0];
fs.writeFileSync(path.join(outputDir, 'portfolio-summary.md'), `# 결과 요약\n\n- 분석 단위: 공개 클릭 ${lines.length.toLocaleString()}건, 세션 ${rows.length.toLocaleString()}개\n- 세션당 평균 클릭: **${meanClicks}회**\n- 첫 카테고리 기준 가장 높은 평균 탐색 깊이: **${highest.category} ${highest.avg_clicks}회**\n\n## 해석 범위\n\n이 결과는 상품 탐색 행동의 기술 통계입니다. 구매 여부나 만족도, 매출 효과, 인과관계를 뜻하지 않습니다. 실제 제품 분석에서는 이벤트 정의를 검증하고, 구매·가입·오류·장기 사용자 식별 정보와 함께 분석해야 합니다.\n`);
console.log(JSON.stringify({ events: lines.length, sessions: rows.length, meanClicks, highestCategory: highest }, null, 2));
