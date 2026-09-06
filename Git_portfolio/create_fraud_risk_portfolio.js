const pptxgen = require('pptxgenjs');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'Portfolio';
pptx.subject = 'Public simulated data based offline fraud-risk scoring prototype';
pptx.title = '이상거래 리스크 스코어링';
pptx.company = 'Portfolio';
pptx.lang = 'ko-KR';
pptx.theme = {
  headFontFace: 'Malgun Gothic',
  bodyFontFace: 'Malgun Gothic',
  lang: 'ko-KR'
};
pptx.defineLayout({ name: 'CUSTOM_WIDE', width: 13.333, height: 7.5 });
pptx.layout = 'CUSTOM_WIDE';

const C = {
  navy: '111B2A', ink: '172235', teal: '16A99A', mint: 'DFF6F2',
  pale: 'F5F8FB', white: 'FFFFFF', grey: '687587', line: 'D8E0E8',
  blue: '8092B3', red: 'D96C6C', amber: 'F0B94A'
};
const W = 13.333, H = 7.5;
const FONT = 'Malgun Gothic';

function rect(slide, x, y, w, h, color, radius = false, transparency = 0) {
  slide.addShape(radius ? pptx.ShapeType.roundRect : pptx.ShapeType.rect, {
    x, y, w, h, rectRadius: radius ? 0.08 : undefined,
    fill: { color, transparency }, line: { color, transparency: 100 }
  });
}
function text(slide, value, x, y, w, h, opts = {}) {
  slide.addText(value, {
    x, y, w, h, margin: opts.margin ?? 0,
    fontFace: FONT, fontSize: opts.fontSize ?? 16, color: opts.color ?? C.ink,
    bold: opts.bold ?? false, align: opts.align ?? 'left', valign: opts.valign ?? 'mid',
    breakLine: false, fit: 'shrink', paraSpaceAfterPt: 0,
    ...opts
  });
}
function footer(slide, n, dark = false) {
  const color = dark ? 'AAB7C8' : C.grey;
  text(slide, '공개 시뮬레이션 데이터 기반 · 오프라인 프로토타입', 0.62, 7.06, 5.4, 0.2, { fontSize: 8.5, color });
  text(slide, String(n).padStart(2, '0'), 12.08, 7.02, 0.6, 0.24, { fontSize: 9, color, align: 'right', bold: true });
}
function title(slide, kicker, heading, sub) {
  text(slide, kicker, 0.66, 0.56, 3.5, 0.22, { fontSize: 10, color: C.teal, bold: true, charSpacing: 1.2 });
  text(slide, heading, 0.66, 0.92, 11.8, 0.65, { fontSize: 31, bold: true, color: C.ink });
  if (sub) text(slide, sub, 0.66, 1.66, 11.8, 0.3, { fontSize: 12.5, color: C.grey });
}
function pill(slide, label, x, y, w, color = C.mint, ink = C.teal) {
  rect(slide, x, y, w, 0.34, color, true);
  text(slide, label, x, y + 0.02, w, 0.22, { fontSize: 10, color: ink, bold: true, align: 'center' });
}
function card(slide, x, y, w, h, label, body, accent = C.teal) {
  rect(slide, x, y, w, h, C.white, true);
  slide.addShape(pptx.ShapeType.line, { x: x + 0.26, y: y + 0.36, w: 0.34, h: 0, line: { color: accent, width: 3 } });
  text(slide, label, x + 0.26, y + 0.56, w - 0.52, 0.3, { fontSize: 12, color: C.grey, bold: true });
  text(slide, body, x + 0.26, y + 0.97, w - 0.52, h - 1.15, { fontSize: 18, color: C.ink, bold: true, valign: 'top', breakLine: false });
}

// 1 — Cover
{
  const s = pptx.addSlide(); s.background = { color: C.navy };
  rect(s, 8.66, 0, 4.673, H, C.teal, false, 88);
  pill(s, 'PUBLIC DATA · OFFLINE PROTOTYPE', 0.72, 0.78, 2.85, '1D3444', '9DE9E0');
  text(s, '이상거래 리스크\n스코어링', 0.72, 1.65, 7.2, 1.55, { fontSize: 38, color: C.white, bold: true, valign: 'top', breakLine: false });
  text(s, '제한된 검토 용량 안에서\n우선 확인할 거래를 정하는 모델링 실험', 0.76, 3.48, 6.55, 0.72, { fontSize: 18, color: 'DDE8F1', valign: 'top' });
  text(s, 'DATA / VALIDATION', 9.16, 1.48, 2.8, 0.26, { fontSize: 10, color: 'B9FFF5', bold: true, charSpacing: 1.1 });
  text(s, '시뮬레이션 거래 데이터', 9.16, 1.93, 3.45, 0.3, { fontSize: 16, color: C.white, bold: true });
  text(s, '시간 분할 · 7일 레이블 지연', 9.16, 2.55, 3.45, 0.28, { fontSize: 14, color: 'D2FFF9' });
  text(s, '최종 테스트 66,741건\n이상거래 614건', 9.16, 3.55, 3.45, 0.72, { fontSize: 20, color: C.white, bold: true, valign: 'top' });
  text(s, '실제 금융 운영 성과나 고객 행동을\n의미하지 않습니다.', 9.16, 5.59, 3.45, 0.48, { fontSize: 11.5, color: 'D2FFF9', valign: 'top' });
  text(s, 'PORTFOLIO CASE STUDY', 0.74, 6.72, 3.4, 0.22, { fontSize: 9, color: 'AAB7C8', bold: true, charSpacing: 1.3 });
  text(s, '01', 12.08, 6.72, 0.55, 0.22, { fontSize: 9, color: 'AAB7C8', bold: true, align: 'right' });
}

// 2 — Problem / queue
{
  const s = pptx.addSlide(); s.background = { color: C.pale };
  title(s, '01 · PROBLEM', '하루 100건만 검토한다면, 무엇을 먼저 볼 것인가?', '목표는 모든 거래를 자동 판정하는 것이 아니라 검토 우선순위를 정하는 것입니다.');
  const xs = [0.78, 4.57, 8.36];
  const labels = ['거래 발생', '리스크 점수화', '상위 100건 검토'];
  const bodies = ['거래별 이용 가능한\n특징을 정리', '모델이 이상 가능성을\n점수로 정렬', '검토 인력이\n우선 확인'];
  const nums = ['01', '02', '03'];
  xs.forEach((x, i) => {
    rect(s, x, 2.54, 3.22, 2.6, C.white, true);
    rect(s, x + 0.28, 2.84, 0.52, 0.52, i === 2 ? C.teal : C.navy, true);
    text(s, nums[i], x + 0.28, 2.94, 0.52, 0.18, { fontSize: 11, color: C.white, bold: true, align: 'center' });
    text(s, labels[i], x + 0.28, 3.64, 2.65, 0.3, { fontSize: 18, bold: true });
    text(s, bodies[i], x + 0.28, 4.16, 2.6, 0.55, { fontSize: 13.5, color: C.grey, valign: 'top' });
  });
  [4.09, 7.88].forEach(x => {
    s.addShape(pptx.ShapeType.chevron, { x, y: 3.49, w: 0.38, h: 0.42, fill: { color: 'A6B7C8' }, line: { color: 'A6B7C8' } });
  });
  rect(s, 0.78, 5.72, 11.8, 0.63, C.mint, true);
  text(s, '의사결정 단위  =  “상위 100건”   ·   따라서 PR-AUC와 Precision@100·Recall@100을 함께 확인', 1.06, 5.9, 11.2, 0.2, { fontSize: 13, color: C.ink, bold: true, align: 'center' });
  footer(s, 2);
}

// 3 — Validation
{
  const s = pptx.addSlide(); s.background = { color: C.white };
  title(s, '02 · VALIDATION', '미래 정보를 쓰지 않도록 시간 순서로 검증했습니다', '학습과 최종 평가 사이에 7일 레이블 지연 구간을 두어, 누수 가능성을 낮췄습니다.');
  const y = 3.54;
  s.addShape(pptx.ShapeType.line, { x: 1.12, y, w: 11.08, h: 0, line: { color: C.line, width: 2 } });
  const nodes = [
    { x: 1.12, w: 3.25, c: C.navy, top: '학습 데이터', bottom: '과거 거래로 모델 학습', tag: 'TRAIN' },
    { x: 5.02, w: 2.05, c: C.amber, top: '7일 레이블 지연', bottom: '학습·평가 구간 분리', tag: 'GAP' },
    { x: 8.02, w: 4.2, c: C.teal, top: '최종 테스트', bottom: '66,741건 · 이상거래 614건', tag: 'TEST' }
  ];
  nodes.forEach(n => {
    rect(s, n.x, y - 0.17, 0.34, 0.34, n.c, true);
    pill(s, n.tag, n.x, 2.41, n.w > 3 ? 0.7 : 0.58, n.c, C.white);
    text(s, n.top, n.x, 2.89, n.w, 0.3, { fontSize: 17, bold: true });
    text(s, n.bottom, n.x, 4.01, n.w, 0.31, { fontSize: 13.5, color: C.grey });
  });
  rect(s, 0.98, 5.36, 11.65, 0.78, C.pale, true);
  text(s, '검증 포인트', 1.28, 5.59, 1.3, 0.2, { fontSize: 11, color: C.teal, bold: true });
  text(s, '시간 분할  ·  7일 지연  ·  누수 통제  ·  검토 용량 기반 지표', 2.82, 5.54, 8.9, 0.3, { fontSize: 15, color: C.ink, bold: true, align: 'center' });
  footer(s, 3);
}

// 4 — model comparison
{
  const s = pptx.addSlide(); s.background = { color: C.navy };
  text(s, '03 · MODEL SELECTION', 0.66, 0.58, 3.5, 0.22, { fontSize: 10, color: '79E1D7', bold: true, charSpacing: 1.2 });
  text(s, '같은 검토 용량에서 HGB가 더 많은 이상거래를 포착했습니다', 0.66, 0.95, 12, 0.54, { fontSize: 29, color: C.white, bold: true });
  text(s, '로지스틱 회귀를 기준선으로 두고 HistGradientBoosting(HGB)을 비교했습니다.', 0.66, 1.66, 10.4, 0.25, { fontSize: 12.5, color: 'B9C8D8' });
  // comparison
  const baseX = 0.86, baseY = 4.97, maxH = 2.2;
  const vals = [{ name: 'Logistic', v: 0.555, color: C.blue }, { name: 'HGB', v: 0.732, color: C.teal }];
  vals.forEach((d, i) => {
    const x = baseX + i * 2.35, h = maxH * d.v;
    rect(s, x, baseY - h, 1.33, h, d.color, true);
    text(s, d.v.toFixed(3), x, baseY - h - 0.38, 1.33, 0.22, { fontSize: 16, color: C.white, bold: true, align: 'center' });
    text(s, d.name, x, baseY + 0.16, 1.33, 0.2, { fontSize: 11, color: 'C5D0DD', align: 'center', bold: true });
  });
  text(s, 'PR-AUC', 0.86, 5.68, 3.66, 0.22, { fontSize: 11, color: 'AAB7C8', bold: true, align: 'center' });
  rect(s, 6.37, 2.49, 5.96, 3.38, '1B2A3D', true);
  text(s, '상위 100건 검토 기준', 6.75, 2.87, 3.6, 0.25, { fontSize: 12, color: '8DE9DE', bold: true });
  text(s, 'Precision@100', 6.75, 3.44, 2.5, 0.23, { fontSize: 13, color: 'C7D4E0', bold: true });
  text(s, '63.7%', 9.84, 3.29, 1.7, 0.42, { fontSize: 27, color: C.white, bold: true, align: 'right' });
  text(s, '검토한 100건 중 이상거래 비율', 6.75, 3.81, 4.72, 0.2, { fontSize: 11.5, color: 'AAB7C8' });
  text(s, 'Recall@100', 6.75, 4.5, 2.5, 0.23, { fontSize: 13, color: 'C7D4E0', bold: true });
  text(s, '72.6%', 9.84, 4.35, 1.7, 0.42, { fontSize: 27, color: C.white, bold: true, align: 'right' });
  text(s, '전체 이상거래 중 상위 100건에 포함된 비율', 6.75, 4.87, 4.72, 0.2, { fontSize: 11.5, color: 'AAB7C8' });
  footer(s, 4, true);
}

// 5 — segment error
{
  const s = pptx.addSlide(); s.background = { color: C.pale };
  title(s, '04 · ERROR ANALYSIS', '50–99 금액대는 추가 점검이 필요한 취약 구간입니다', '일일 100건 검토 시뮬레이션의 세그먼트 분석 결과입니다. 실제 고객 행동으로 일반화하지 않습니다.');
  rect(s, 0.78, 2.39, 4.04, 3.4, C.white, true);
  text(s, '50–99 금액 구간', 1.1, 2.75, 2.7, 0.25, { fontSize: 14, color: C.grey, bold: true });
  text(s, '58.8%', 1.08, 3.23, 2.6, 0.68, { fontSize: 42, color: C.ink, bold: true });
  text(s, 'Recall', 1.13, 4.03, 1.2, 0.21, { fontSize: 12, color: C.teal, bold: true });
  // captured vs missed bar
  rect(s, 1.1, 4.62, 2.95, 0.34, 'E7EDF3', true);
  rect(s, 1.1, 4.62, 1.73, 0.34, C.teal, true);
  text(s, '포착 94건', 1.1, 5.11, 1.2, 0.2, { fontSize: 11.5, color: C.teal, bold: true });
  text(s, '미포착 66건', 2.75, 5.11, 1.3, 0.2, { fontSize: 11.5, color: C.red, bold: true, align: 'right' });
  card(s, 5.25, 2.39, 3.22, 3.4, '무엇을 놓쳤나', '상위 100건\n검토 목록 밖에 남은\n시뮬레이션 이상거래', C.red);
  card(s, 8.83, 2.39, 3.72, 3.4, '어떻게 해석할까', '모델 도입 판단이 아니라\n추가 특징·임계값 점검이\n필요한 우선 구간', C.amber);
  footer(s, 5);
}

// 6 — scope / limitation
{
  const s = pptx.addSlide(); s.background = { color: C.navy };
  text(s, '05 · SCOPE & NEXT STEP', 0.66, 0.58, 4.4, 0.22, { fontSize: 10, color: '79E1D7', bold: true, charSpacing: 1.2 });
  text(s, '검증한 범위와, 실제 적용 전 남은 검증을 구분했습니다', 0.66, 0.95, 12, 0.54, { fontSize: 29, color: C.white, bold: true });
  text(s, '이 결과는 공개 시뮬레이션 데이터의 오프라인 프로토타입 결과입니다.', 0.66, 1.67, 11.8, 0.24, { fontSize: 12.5, color: 'B9C8D8' });
  rect(s, 0.78, 2.48, 5.58, 3.42, '1A2A3B', true);
  rect(s, 6.98, 2.48, 5.58, 3.42, '1A2A3B', true);
  text(s, '이번 프로젝트에서 검증', 1.12, 2.9, 3.7, 0.27, { fontSize: 15, color: '86E8DD', bold: true });
  text(s, '시간 분할과 7일 레이블 지연\n누수 통제\n기준선 대비 모델 성능\n일 100건 검토 기준의 세그먼트 차이', 1.12, 3.46, 4.6, 1.55, { fontSize: 15, color: C.white, valign: 'top', breakLine: false });
  text(s, '실제 적용 전 추가 검증', 7.32, 2.9, 3.7, 0.27, { fontSize: 15, color: 'FFD985', bold: true });
  text(s, '실제 고객·거래 대표성\n손실 감소와 고객 경험\n공정성·규제 적합성\n온라인 서빙·모니터링 성능', 7.32, 3.46, 4.6, 1.55, { fontSize: 15, color: C.white, valign: 'top', breakLine: false });
  rect(s, 0.78, 6.27, 11.78, 0.43, C.teal, true);
  text(s, '다음 단계: 취약 구간의 특징 보강 → 재검증 → 운영 지표·공정성 검토', 1.1, 6.37, 11.15, 0.17, { fontSize: 12.5, color: C.navy, bold: true, align: 'center' });
  footer(s, 6, true);
}

pptx.writeFile({ fileName: 'C:\\Git_portfolio\\이상거래_리스크_스코어링_포트폴리오_6p.pptx' });
