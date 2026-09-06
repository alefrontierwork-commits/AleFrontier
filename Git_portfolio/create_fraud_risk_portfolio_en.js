const pptxgen = require('pptxgenjs');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'Portfolio';
pptx.subject = 'Public simulated data based offline fraud-risk scoring prototype';
pptx.title = 'Fraud Risk Scoring';
pptx.company = 'Portfolio';
pptx.lang = 'ko-KR';
pptx.theme = {
  headFontFace: 'Arial',
  bodyFontFace: 'Arial',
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
const FONT = 'Arial';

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
  text(slide, 'Public simulated data · Offline prototype', 0.62, 7.06, 5.4, 0.2, { fontSize: 8.5, color });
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
  text(s, 'Fraud Risk\nScoring', 0.72, 1.65, 7.2, 1.55, { fontSize: 38, color: C.white, bold: true, valign: 'top', breakLine: false });
  text(s, 'Ranking transactions for\nlimited review capacity', 0.76, 3.48, 6.55, 0.72, { fontSize: 18, color: 'DDE8F1', valign: 'top' });
  text(s, 'DATA / VALIDATION', 9.16, 1.48, 2.8, 0.26, { fontSize: 10, color: 'B9FFF5', bold: true, charSpacing: 1.1 });
  text(s, 'Simulated transaction data', 9.16, 1.93, 3.45, 0.3, { fontSize: 16, color: C.white, bold: true });
  text(s, 'Time split · 7-day label delay', 9.16, 2.55, 3.45, 0.28, { fontSize: 14, color: 'D2FFF9' });
  text(s, 'Final test: 66,741 transactions\n614 simulated anomalies', 9.16, 3.55, 3.45, 0.72, { fontSize: 20, color: C.white, bold: true, valign: 'top' });
  text(s, 'Not production performance or\nreal customer behavior.', 9.16, 5.59, 3.45, 0.48, { fontSize: 11.5, color: 'D2FFF9', valign: 'top' });
  text(s, 'PORTFOLIO CASE STUDY', 0.74, 6.72, 3.4, 0.22, { fontSize: 9, color: 'AAB7C8', bold: true, charSpacing: 1.3 });
  text(s, '01', 12.08, 6.72, 0.55, 0.22, { fontSize: 9, color: 'AAB7C8', bold: true, align: 'right' });
}

// 2 — Problem / queue
{
  const s = pptx.addSlide(); s.background = { color: C.pale };
  title(s, '01 · PROBLEM', 'With capacity for 100 reviews a day, which transactions come first?', 'The goal is not to automatically decide every transaction, but to prioritize review.');
  const xs = [0.78, 4.57, 8.36];
  const labels = ['Transactions arrive', 'Risk scoring', 'Review top 100'];
  const bodies = ['Prepare available\ntransaction features', 'Rank transactions by\nanomaly likelihood', 'Reviewers investigate\nthe highest-priority cases'];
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
  text(s, 'Decision unit = top 100 reviews  ·  Evaluate PR-AUC, Precision@100, and Recall@100 together', 1.06, 5.9, 11.2, 0.2, { fontSize: 13, color: C.ink, bold: true, align: 'center' });
  footer(s, 2);
}

// 3 — Validation
{
  const s = pptx.addSlide(); s.background = { color: C.white };
  title(s, '02 · VALIDATION', 'Validated in chronological order to avoid using future information', 'A 7-day label-delay gap separates training from final evaluation to reduce leakage risk.');
  const y = 3.54;
  s.addShape(pptx.ShapeType.line, { x: 1.12, y, w: 11.08, h: 0, line: { color: C.line, width: 2 } });
  const nodes = [
    { x: 1.12, w: 3.25, c: C.navy, top: 'Training data', bottom: 'Train on past transactions', tag: 'TRAIN' },
    { x: 5.02, w: 2.05, c: C.amber, top: '7-day label delay', bottom: 'Separate train and test periods', tag: 'GAP' },
    { x: 8.02, w: 4.2, c: C.teal, top: 'Final test', bottom: '66,741 transactions · 614 simulated anomalies', tag: 'TEST' }
  ];
  nodes.forEach(n => {
    rect(s, n.x, y - 0.17, 0.34, 0.34, n.c, true);
    pill(s, n.tag, n.x, 2.41, n.w > 3 ? 0.7 : 0.58, n.c, C.white);
    text(s, n.top, n.x, 2.89, n.w, 0.3, { fontSize: 17, bold: true });
    text(s, n.bottom, n.x, 4.01, n.w, 0.31, { fontSize: 13.5, color: C.grey });
  });
  rect(s, 0.98, 5.36, 11.65, 0.78, C.pale, true);
  text(s, 'Validation checks', 1.28, 5.59, 1.3, 0.2, { fontSize: 11, color: C.teal, bold: true });
  text(s, 'Time split  ·  7-day gap  ·  Leakage control  ·  Review-capacity metrics', 2.82, 5.54, 8.9, 0.3, { fontSize: 15, color: C.ink, bold: true, align: 'center' });
  footer(s, 3);
}

// 4 — model comparison
{
  const s = pptx.addSlide(); s.background = { color: C.navy };
  text(s, '03 · MODEL SELECTION', 0.66, 0.58, 3.5, 0.22, { fontSize: 10, color: '79E1D7', bold: true, charSpacing: 1.2 });
  text(s, 'HGB captures more simulated anomalies at the same review capacity', 0.66, 0.95, 12, 0.54, { fontSize: 29, color: C.white, bold: true });
  text(s, 'Compared HistGradientBoosting (HGB) against a Logistic Regression baseline.', 0.66, 1.66, 10.4, 0.25, { fontSize: 12.5, color: 'B9C8D8' });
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
  text(s, 'Top-100 review queue', 6.75, 2.87, 3.6, 0.25, { fontSize: 12, color: '8DE9DE', bold: true });
  text(s, 'Precision@100', 6.75, 3.44, 2.5, 0.23, { fontSize: 13, color: 'C7D4E0', bold: true });
  text(s, '63.7%', 9.84, 3.29, 1.7, 0.42, { fontSize: 27, color: C.white, bold: true, align: 'right' });
  text(s, 'Share of anomalies in the 100 reviewed cases', 6.75, 3.81, 4.72, 0.2, { fontSize: 11.5, color: 'AAB7C8' });
  text(s, 'Recall@100', 6.75, 4.5, 2.5, 0.23, { fontSize: 13, color: 'C7D4E0', bold: true });
  text(s, '72.6%', 9.84, 4.35, 1.7, 0.42, { fontSize: 27, color: C.white, bold: true, align: 'right' });
  text(s, 'Share of all anomalies included in the top 100', 6.75, 4.87, 4.72, 0.2, { fontSize: 11.5, color: 'AAB7C8' });
  footer(s, 4, true);
}

// 5 — segment error
{
  const s = pptx.addSlide(); s.background = { color: C.pale };
  title(s, '04 · ERROR ANALYSIS', 'The 50–99 amount range is a priority segment for review', 'Segment analysis for the 100-review simulation; not generalizable to real customer behavior.');
  rect(s, 0.78, 2.39, 4.04, 3.4, C.white, true);
  text(s, 'Amount range: 50–99', 1.1, 2.75, 2.7, 0.25, { fontSize: 14, color: C.grey, bold: true });
  text(s, '58.8%', 1.08, 3.23, 2.6, 0.68, { fontSize: 42, color: C.ink, bold: true });
  text(s, 'Recall', 1.13, 4.03, 1.2, 0.21, { fontSize: 12, color: C.teal, bold: true });
  // captured vs missed bar
  rect(s, 1.1, 4.62, 2.95, 0.34, 'E7EDF3', true);
  rect(s, 1.1, 4.62, 1.73, 0.34, C.teal, true);
  text(s, 'Captured: 94', 1.1, 5.11, 1.2, 0.2, { fontSize: 11.5, color: C.teal, bold: true });
  text(s, 'Missed: 66', 2.75, 5.11, 1.3, 0.2, { fontSize: 11.5, color: C.red, bold: true, align: 'right' });
  card(s, 5.25, 2.39, 3.22, 3.4, 'What was missed', 'Simulated anomalies\nthat remained outside\nthe top-100 review queue', C.red);
  card(s, 8.83, 2.39, 3.72, 3.4, 'How to interpret it', 'Not a deployment decision.\nPriority segment for feature\nand threshold review', C.amber);
  footer(s, 5);
}

// 6 — scope / limitation
{
  const s = pptx.addSlide(); s.background = { color: C.navy };
  text(s, '05 · SCOPE & NEXT STEP', 0.66, 0.58, 4.4, 0.22, { fontSize: 10, color: '79E1D7', bold: true, charSpacing: 1.2 });
  text(s, 'Separate what was validated from what remains before real deployment', 0.66, 0.95, 12, 0.54, { fontSize: 29, color: C.white, bold: true });
  text(s, 'These are offline prototype results on public simulated data.', 0.66, 1.67, 11.8, 0.24, { fontSize: 12.5, color: 'B9C8D8' });
  rect(s, 0.78, 2.48, 5.58, 3.42, '1A2A3B', true);
  rect(s, 6.98, 2.48, 5.58, 3.42, '1A2A3B', true);
  text(s, 'Validated in this project', 1.12, 2.9, 3.7, 0.27, { fontSize: 15, color: '86E8DD', bold: true });
  text(s, 'Time split and 7-day label delay\nLeakage control\nPerformance vs. baseline\nSegment differences at 100 reviews/day', 1.12, 3.46, 4.6, 1.55, { fontSize: 15, color: C.white, valign: 'top', breakLine: false });
  text(s, 'Still needed before real deployment', 7.32, 2.9, 3.7, 0.27, { fontSize: 15, color: 'FFD985', bold: true });
  text(s, 'Representativeness of real customers/transactions\nLoss reduction and customer experience\nFairness and regulatory suitability\nOnline serving and monitoring performance', 7.32, 3.46, 4.6, 1.55, { fontSize: 15, color: C.white, valign: 'top', breakLine: false });
  rect(s, 0.78, 6.27, 11.78, 0.43, C.teal, true);
  text(s, 'Next: enrich weak-segment features → revalidate → review operations and fairness', 1.1, 6.37, 11.15, 0.17, { fontSize: 12.5, color: C.navy, bold: true, align: 'center' });
  footer(s, 6, true);
}

pptx.writeFile({ fileName: 'C:\\Git_portfolio\\Fraud_Risk_Scoring_Portfolio_6p_EN.pptx' });
