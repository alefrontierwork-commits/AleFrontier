const pptxgen = require('pptxgenjs');

const pptx = new pptxgen();
pptx.layout = 'LAYOUT_WIDE';
pptx.author = 'Ahn Seongchan';
pptx.subject = 'Fraud risk scoring portfolio cover';
pptx.title = 'Fraud Risk Scoring';
pptx.company = 'Ahn Seongchan';
pptx.lang = 'ko-KR';

const slide = pptx.addSlide();
slide.background = { color: 'FAFAF8' };

// Quiet structural motif: a restrained right-hand information field.
slide.addShape(pptx.ShapeType.rect, {
  x: 7.78, y: 1.85, w: 0.035, h: 3.35,
  fill: { color: 'C56A00' }, line: { color: 'C56A00', transparency: 100 },
});

slide.addText('안성찬  /  데이터 사이언스 포트폴리오  /  2026', {
  x: 0.72, y: 0.62, w: 6.3, h: 0.26,
  fontFace: 'Malgun Gothic', fontSize: 10.5, bold: true,
  color: 'B66300', charSpacing: 1.15, margin: 0,
});

slide.addText('이상거래 리스크\n스코어링', {
  x: 0.70, y: 2.05, w: 6.55, h: 2.05,
  fontFace: 'Malgun Gothic', fontSize: 35, bold: true, color: '17202A',
  breakLine: false, margin: 0, breakLine: false,
  valign: 'mid', paraSpaceAfterPt: 0,
});

slide.addText('공개 시뮬레이션 데이터 기반 포트폴리오', {
  x: 0.72, y: 4.58, w: 4.1, h: 0.28,
  fontFace: 'Malgun Gothic', fontSize: 12.5, color: '56616D', margin: 0,
});

const labels = [
  ['데이터', '공개 시뮬레이션 데이터'],
  ['검증', '시간 기준 분할'],
  ['레이블', '7일 레이블 지연'],
  ['운영 기준', '상위 100건 검토 대기열'],
];

let y = 2.02;
for (const [label, detail] of labels) {
  slide.addText(label, {
    x: 8.17, y, w: 2.55, h: 0.18,
    fontFace: 'Malgun Gothic', fontSize: 10, bold: true,
    color: 'B66300', charSpacing: 0.8, margin: 0,
  });
  slide.addText(detail, {
    x: 8.17, y: y + 0.24, w: 3.85, h: 0.27,
    fontFace: 'Malgun Gothic', fontSize: 14.5, color: '263442', margin: 0,
  });
  y += 0.78;
}

slide.addText('오프라인 프로토타입  ·  실제 운영 성과가 아님', {
  x: 8.17, y: 5.55, w: 4.35, h: 0.25,
  fontFace: 'Malgun Gothic', fontSize: 10.5, color: '5D6A77', charSpacing: 0.15, margin: 0,
});

pptx.writeFile({ fileName: 'C:/Git_portfolio/Fraud_Risk_Scoring_Cover_KO.pptx' });
