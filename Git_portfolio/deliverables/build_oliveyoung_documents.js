const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  Header, Footer, AlignmentType, HeadingLevel, LevelFormat,
  ExternalHyperlink, BorderStyle, WidthType, ShadingType,
  PageNumber, PageBreak, TabStopType, TabStopPosition
} = require('docx');
const PptxGenJS = require('pptxgenjs');

const OUT = __dirname;
const DOCX_PATH = path.join(OUT, '안성찬_CJ올리브영_Data_Scientist_경력기술서.docx');
const PPTX_PATH = path.join(OUT, '안성찬_CJ올리브영_Data_Scientist_포트폴리오.pptx');

const C = {
  dark: '123524', green: '1F7A4D', lime: 'B7D333', mint: 'E8F3EB',
  pale: 'F4F8F5', ink: '1E2A24', gray: '5C6A62', line: 'D8E2DB',
  white: 'FFFFFF', amber: 'E69F2D', red: 'C7524A', softRed: 'F8ECEA'
};

function docRun(text, options = {}) {
  return new TextRun({ text, font: 'Malgun Gothic', size: 19, color: C.ink, ...options });
}

function docParagraph(text, options = {}) {
  return new Paragraph({
    spacing: { after: 85, line: 285 },
    children: [docRun(text, options.run || {})],
    ...options.paragraph
  });
}

function docBullet(text, level = 0) {
  return new Paragraph({
    numbering: { reference: 'doc-bullets', level },
    spacing: { after: 70, line: 275 },
    children: [docRun(text)]
  });
}

function docHeading(text, level = 1) {
  return new Paragraph({
    heading: level === 1 ? HeadingLevel.HEADING_1 : HeadingLevel.HEADING_2,
    children: [new TextRun({ text, font: 'Malgun Gothic', color: level === 1 ? C.dark : C.green, bold: true })]
  });
}

function docCell(text, width, { header = false, color = null } = {}) {
  const border = { style: BorderStyle.SINGLE, size: 4, color: C.line };
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    borders: { top: border, bottom: border, left: border, right: border },
    shading: { fill: color || (header ? C.dark : C.white), type: ShadingType.CLEAR },
    margins: { top: 100, bottom: 100, left: 140, right: 140 },
    children: [new Paragraph({
      spacing: { after: 0, line: 260 },
      children: [new TextRun({
        text, font: 'Malgun Gothic', size: 18,
        color: header ? C.white : C.ink, bold: header
      })]
    })]
  });
}

function pageBreak() {
  return new Paragraph({ children: [new PageBreak()] });
}

async function buildDocx() {
  const contentWidth = 9506;
  const children = [];

  children.push(new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 200, after: 80 },
    children: [new TextRun({ text: '안성찬', font: 'Malgun Gothic', size: 42, bold: true, color: C.dark })]
  }));
  children.push(new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: 130 },
    children: [new TextRun({ text: 'CJ올리브영 Data Scientist 경력기술서', font: 'Malgun Gothic', size: 25, bold: true, color: C.green })]
  }));
  children.push(new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { after: 260 },
    children: [
      docRun('010-6391-5699  |  as_j560@naver.com  |  ', { size: 17, color: C.gray }),
      new ExternalHyperlink({
        link: 'https://github.com/RaphaelAhn/data-portfolio',
        children: [new TextRun({ text: 'GitHub Portfolio', font: 'Malgun Gothic', size: 17, color: C.green, underline: {} })]
      })
    ]
  }));

  children.push(docHeading('지원 요약'));
  children.push(new Table({
    width: { size: contentWidth, type: WidthType.DXA },
    columnWidths: [contentWidth],
    rows: [new TableRow({ children: [docCell(
      '게임 기획 실무에서 사용자 흐름과 콘텐츠 구조를 설계하고 Excel 데이터·Unity 목업·퀘스트 노드·빌드 결과를 대조하며 구현 오류를 검증하였습니다. 컴퓨터과학과 통계·데이터과학 학습을 바탕으로 SQL·Python 기반의 커머스 데이터 모델링, 고객 재구매 예측, 클릭스트림 행동 분석 프로젝트를 수행하였습니다. 분석 결과뿐 아니라 데이터 범위, 누수 가능성, 재현 방법과 운영 한계를 함께 문서화합니다.',
      contentWidth, { color: C.mint }
    )] })]
  }));

  children.push(docHeading('핵심 역량'));
  [
    '문제 구조화: 사용자 흐름을 관찰 단위, 조건, 상태와 완료 기준으로 나누어 문서화하였음.',
    '데이터 모델링: 주문·결제·환불·상품·고객·재고 데이터를 staging–intermediate–mart 계층으로 설계하였음.',
    '분석 및 모델링: SQL 집계, Python 데이터 처리, 로지스틱 회귀, 시간 기준 검증과 Top-K 평가를 구현하였음.',
    '품질 검증: 기본 키·참조 무결성·상태 허용값·금액 대사·늦게 도착한 데이터·재실행 일관성을 테스트하였음.',
    '협업 문서화: 개발·아트·사운드가 같은 완료 조건을 이해하도록 요구사항과 검수 기준을 정리하였음.',
    '해석 통제: 오프라인 예측 성능과 실제 캠페인 효과를 구분하고 확인되지 않은 성과를 주장하지 않았음.'
  ].forEach(x => children.push(docBullet(x)));

  children.push(docHeading('경력 요약'));
  children.push(new Table({
    width: { size: contentWidth, type: WidthType.DXA },
    columnWidths: [2100, 2100, 2100, 3206],
    rows: [
      new TableRow({ children: ['회사', '기간', '직무', '핵심 범위'].map((x, i) => docCell(x, [2100,2100,2100,3206][i], { header: true })) }),
      new TableRow({ children: [docCell('KATKIT',2100),docCell('2021.03–2026.03',2100),docCell('레벨 디자이너',2100),docCell('구조 설계·데이터 연결·협업·빌드 검증',3206)] }),
      new TableRow({ children: [docCell('이포커스',2100),docCell('2020.09–2021.02',2100),docCell('산업부 기자',2100),docCell('인터뷰·교차 확인·정보 구조화',3206)] })
    ]
  }));

  children.push(docHeading('기술'));
  children.push(docParagraph('SQL(중) · Python(중) · Excel(상) · dbt · DuckDB · Git · Unity · Tableau / Power BI(하)', { run: { bold: true, color: C.green } }));

  children.push(pageBreak());
  children.push(docHeading('경력 상세'));
  children.push(new Paragraph({
    spacing: { before: 80, after: 40 },
    tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }],
    children: [docRun('KATKIT | 모바일 MMORPG 기획팀 · 레벨 디자이너', { bold: true, size: 23, color: C.dark }), docRun('\t2021.03–2026.03', { bold: true, size: 18, color: C.green })]
  }));
  children.push(docParagraph('개발·통합·테스트·폴리싱 단계에서 필드·던전·도시·배틀맵의 사용자 플레이 흐름과 콘텐츠 구조를 설계하였음.', { run: { color: C.gray } }));
  children.push(docHeading('개인 기여', 2));
  [
    '기후와 식생이 다른 5개 지역 필드의 이동 동선, 지형·식생 구획, 거점·랜드마크·포털·NPC·오브젝트 배치 기준을 설계하였음.',
    '층·구역·세부 맵 기준 약 40개 던전 레벨의 콘셉트, 동선, 공간 규모와 FBX 블록아웃을 제작하였음.',
    '필드 배틀맵 33개의 몬스터 스폰을 수정하고, 변경 후 위치와 전투 진입 상태를 다시 검증하였음.',
    '포털·스폰·퀘스트·월드·날씨·사운드 계열 Excel 데이터를 입력하고 에디터 값 및 빌드 결과와 대조하였음.',
    '선행 퀘스트, NPC, 목표, 대화 키, 보상과 종료 노드를 연결하고 수락부터 완료까지 정상 진행 여부를 확인하였음.',
    '개발·아트·사운드 요청을 재사용·수정·신규 항목으로 나누고 반영 여부와 후속 수정 항목을 관리하였음.',
    '이동 범위, 충돌, 포털, 스폰, 미니맵, 내비메시와 표시 상태를 실제 빌드에서 반복 검수하였음.'
  ].forEach(x => children.push(docBullet(x)));
  children.push(docHeading('데이터 직무와 연결되는 경험', 2));
  [
    '데이터–노드–공간 사이의 코드와 조건을 교차 확인해 진행 오류가 발생한 위치를 좁혔음.',
    '반복 제작 대상에 동일한 문서 템플릿과 완료 기준을 적용해 다수 콘텐츠의 일관성을 관리하였음.',
    '사용자 흐름을 상태 전이로 나누고 각 단계의 입력·조건·출력을 확인하는 작업 방식을 데이터 단위 정의와 품질 검증으로 확장하였음.'
  ].forEach(x => children.push(docBullet(x)));
  children.push(docHeading('역할 경계', 2));
  children.push(docParagraph('게임 서비스의 라이브 지표 분석, 추천 모델 운영, 온라인 실험 또는 데이터 파이프라인 운영 경력은 포함하지 않습니다. 최종 리소스와 기능 구현은 담당 직군이 수행했으며, 본인의 역할은 구조 설계·데이터 연결·요구사항 전달·빌드 검수였습니다.', { run: { color: C.gray } }));
  children.push(docHeading('이포커스 | 산업부 기자', 2));
  children.push(docParagraph('2020.09–2021.02'));
  children.push(docBullet('산업 관계자를 인터뷰하고 서로 다른 이해관계자의 설명과 공개 자료를 교차 확인하였음.'));
  children.push(docBullet('복잡한 사실관계를 독자가 이해할 수 있는 구조로 정리하고 마감 일정에 맞춰 기사로 작성하였음.'));

  children.push(pageBreak());
  children.push(docHeading('데이터 프로젝트'));
  children.push(docHeading('1. Commerce Analytics Engineering Lab', 2));
  children.push(docParagraph('2026.09 | 개인 프로젝트 | dbt, DuckDB, SQL, Python, Git', { run: { bold: true, color: C.green } }));
  [
    '7개 합성 seed와 17개 dbt 모델로 주문·결제·환불·상품·고객·재고 데이터를 5개 핵심 mart로 구성하였음.',
    '최신 상태 선택, 완료 결제–완료 환불 대사, 부분 환불과 늦게 도착한 데이터의 재산출 기준을 구현하였음.',
    '기본 키·참조 무결성·허용값·금액 대사·늦은 환불 반영을 포함한 47개 데이터 테스트를 구성하였음.',
    '두 번의 dbt build에서 71개 작업이 모두 통과하고 핵심 mart의 행 수와 SHA-256 해시가 동일함을 확인하였음.',
    '실제 CJ올리브영 데이터나 운영 환경이 아닌 로컬 합성 데이터 프로토타입임을 명시하였음.'
  ].forEach(x => children.push(docBullet(x)));
  children.push(docHeading('2. Customer Repurchase Prediction', 2));
  children.push(docParagraph('개인 프로젝트 | Python, NumPy, UCI Online Retail', { run: { bold: true, color: C.green } }));
  [
    '원본 거래 상품 행 541,909건을 정제해 397,884건과 고유 고객 4,338명을 분석 대상으로 구성하였음.',
    '최근 구매일·주문 빈도·구매 금액·평균 주문금액·상품 다양성과 과거 이력을 고객 특징으로 만들었음.',
    '상위 10% CRM 검토 용량을 정의하고 ROC-AUC, Precision@10%, Recall@10%를 평가 지표로 설계하였음.',
    '코드 리뷰에서 학습 레이블 기간과 최종 평가 기간이 겹치는 시간 누수를 발견하였음.',
    '현재 성능을 최종 성과로 사용하지 않고 비중첩 walk-forward 검증 후 재산출해야 함을 문서화하였음.'
  ].forEach(x => children.push(docBullet(x)));
  children.push(docHeading('3. Public Clickstream Behavior Analysis', 2));
  children.push(docParagraph('개인 프로젝트 | SQL, Node.js, UCI Clickstream', { run: { bold: true, color: C.green } }));
  [
    '공개 클릭 이벤트 165,474건을 24,026개 세션으로 집계하고 세션당 평균 클릭 6.89회를 확인하였음.',
    '구매·매출·장기 사용자 ID가 없어 분석 범위를 탐색 행동의 기술 통계로 제한하였음.',
    'SQL의 MIN(main_category)가 실제 첫 클릭을 선택하지 않으며 5,422개 세션에 영향을 주는 오류를 발견하였음.',
    '오류가 영향을 주는 카테고리별 결과를 제출 성과에서 제외하고 순서 기반 집계로 수정할 기준을 제시하였음.'
  ].forEach(x => children.push(docBullet(x)));

  children.push(pageBreak());
  children.push(docHeading('학력 및 교육'));
  children.push(docBullet('한국방송통신대학교 컴퓨터과학 전공, 통계·데이터과학 복수전공 과정에 재학하였음.'));
  children.push(docBullet('Google AI for Research and Insights, AI for Brainstorming and Planning, AI Fundamentals 교육을 이수하였음.'));
  children.push(docHeading('CJ올리브영 Data Scientist 직무 연결'));
  [
    '사용자 행동을 고객·세션 단위 특징으로 변환하고 제한된 처리 용량을 반영한 순위 문제로 정의하였음.',
    '미래 정보 사용 가능성을 점검하고 오프라인 평가와 실제 인과 효과를 구분하였음.',
    '데이터 grain, 지표 정의, 제외 조건, 품질 테스트와 재현 명령을 문서화하였음.',
    '여러 직군과 요구사항 및 완료 기준을 조율하고 구현 결과를 검수한 5년의 협업 경험을 보유하였음.'
  ].forEach(x => children.push(docBullet(x)));
  children.push(docHeading('솔직하게 남기는 격차'));
  [
    'Data Scientist 직무로서 상용 서비스를 운영한 경력은 확인되지 않음.',
    '추천 모델의 온라인 서빙, A/B 테스트 운영, 모델 모니터링과 재학습 파이프라인 경험은 확인되지 않음.',
    '대규모 분산 처리, 클라우드 데이터 플랫폼과 실시간 이벤트 파이프라인 운영 경험은 확인되지 않음.',
    '재구매·클릭스트림 프로젝트의 확인된 평가 오류를 수정하고 결과를 재산출해야 함.'
  ].forEach(x => children.push(docBullet(x)));
  children.push(docHeading('증거 링크'));
  [
    ['Commerce Analytics Engineering Lab', 'https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab'],
    ['Customer Repurchase Prediction', 'https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/customer-repurchase-analytics'],
    ['Clickstream Behavior Analysis', 'https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/clickstream-behavior-analysis']
  ].forEach(([label, link]) => children.push(new Paragraph({
    numbering: { reference: 'doc-bullets', level: 0 }, spacing: { after: 80 },
    children: [new ExternalHyperlink({ link, children: [new TextRun({ text: label, font: 'Malgun Gothic', size: 19, color: C.green, underline: {} })] })]
  })));

  const doc = new Document({
    creator: 'OpenAI Codex', title: '안성찬 CJ올리브영 Data Scientist 경력기술서',
    styles: {
      default: { document: { run: { font: 'Malgun Gothic', size: 19, color: C.ink } } },
      paragraphStyles: [
        { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
          run: { font: 'Malgun Gothic', size: 28, bold: true, color: C.dark },
          paragraph: { spacing: { before: 220, after: 110 }, outlineLevel: 0,
            border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: C.lime, space: 4 } } } },
        { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
          run: { font: 'Malgun Gothic', size: 22, bold: true, color: C.green },
          paragraph: { spacing: { before: 150, after: 70 }, outlineLevel: 1 } }
      ]
    },
    numbering: { config: [{ reference: 'doc-bullets', levels: [{
      level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 360, hanging: 210 } } }
    }] }] },
    sections: [{
      properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 720, right: 1200, bottom: 760, left: 1200 } } },
      headers: { default: new Header({ children: [new Paragraph({
        alignment: AlignmentType.RIGHT, spacing: { after: 0 },
        children: [new TextRun({ text: 'AN SEONGCHAN · DATA SCIENTIST', font: 'Arial', size: 13, color: C.gray, charSpacing: 20 })]
      })] }) },
      footers: { default: new Footer({ children: [new Paragraph({
        alignment: AlignmentType.CENTER,
        children: [new TextRun({ text: 'CJ OLIVE YOUNG  ·  ', font: 'Arial', size: 13, color: C.gray }), new TextRun({ children: [PageNumber.CURRENT], font: 'Arial', size: 13, color: C.gray })]
      })] }) },
      children
    }]
  });
  fs.writeFileSync(DOCX_PATH, await Packer.toBuffer(doc));
}

function addSlideTitle(pptx, slide, title, kicker) {
  slide.addText(kicker.toUpperCase(), { x: 0.65, y: 0.35, w: 3.3, h: 0.25, fontFace: 'Aptos', fontSize: 10, bold: true, charSpacing: 2, color: C.green, margin: 0 });
  slide.addText(title, { x: 0.65, y: 0.68, w: 8.7, h: 0.52, fontFace: 'Malgun Gothic', fontSize: 27, bold: true, color: C.dark, margin: 0, breakLine: false, fit: 'shrink' });
}

function addFooter(slide, n, dark = false) {
  slide.addText('AN SEONGCHAN · DATA SCIENTIST', { x: 0.65, y: 5.30, w: 3.2, h: 0.16, fontFace: 'Aptos', fontSize: 8, color: dark ? 'C9D8CF' : '738078', margin: 0, charSpacing: 1.1 });
  slide.addText(String(n).padStart(2, '0'), { x: 9.0, y: 5.27, w: 0.35, h: 0.2, fontFace: 'Aptos', fontSize: 9, bold: true, align: 'right', color: dark ? C.lime : C.green, margin: 0 });
}

function addCard(pptx, slide, x, y, w, h, opts = {}) {
  slide.addShape(pptx.ShapeType.roundRect, {
    x, y, w, h, rectRadius: 0.08,
    fill: { color: opts.fill || C.white },
    line: { color: opts.line || C.line, width: opts.lineWidth || 1 },
    shadow: opts.shadow === false ? undefined : { type: 'outer', color: '000000', blur: 2, offset: 1, angle: 45, opacity: 0.08 }
  });
}

function addPill(pptx, slide, text, x, y, w, fill, color = C.white) {
  slide.addShape(pptx.ShapeType.roundRect, { x, y, w, h: 0.28, rectRadius: 0.1, fill: { color: fill }, line: { color: fill } });
  slide.addText(text, { x, y: y + 0.01, w, h: 0.18, align: 'center', fontFace: 'Malgun Gothic', fontSize: 9, bold: true, color, margin: 0, fit: 'shrink' });
}

function addStat(slide, value, label, x, y, w, color = C.green) {
  slide.addText(value, { x, y, w, h: 0.55, fontFace: 'Aptos Display', fontSize: 30, bold: true, color, margin: 0, align: 'center', fit: 'shrink' });
  slide.addText(label, { x, y: y + 0.55, w, h: 0.38, fontFace: 'Malgun Gothic', fontSize: 10, color: C.gray, margin: 0, align: 'center', fit: 'shrink' });
}

function addBullets(slide, items, x, y, w, h, fontSize = 13, color = C.ink) {
  slide.addText(items.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < items.length - 1, paraSpaceAfterPt: 8 } })), {
    x, y, w, h, fontFace: 'Malgun Gothic', fontSize, color, margin: 0.04, breakLine: false, valign: 'top', fit: 'shrink'
  });
}

function addFlowArrow(pptx, slide, x, y, w) {
  slide.addShape(pptx.ShapeType.line, { x, y, w, h: 0, line: { color: C.green, width: 2, endArrowType: 'triangle' } });
}

async function buildPptx() {
  const pptx = new PptxGenJS();
  pptx.layout = 'LAYOUT_16x9';
  pptx.author = 'An Seongchan';
  pptx.subject = 'CJ Olive Young Data Scientist Portfolio';
  pptx.title = '안성찬 CJ올리브영 Data Scientist 포트폴리오';
  pptx.company = 'Personal Portfolio';
  pptx.lang = 'ko-KR';
  pptx.theme = {
    headFontFace: 'Malgun Gothic', bodyFontFace: 'Malgun Gothic', lang: 'ko-KR'
  };

  // 1. Cover
  {
    const s = pptx.addSlide(); s.background = { color: C.dark };
    s.addText('DATA SCIENTIST PORTFOLIO', { x: 0.72, y: 0.62, w: 4.2, h: 0.3, fontFace: 'Aptos', fontSize: 12, bold: true, charSpacing: 2.2, color: C.lime, margin: 0 });
    s.addText('사용자 행동을\n검증 가능한 의사결정으로', { x: 0.72, y: 1.2, w: 5.6, h: 1.45, fontFace: 'Malgun Gothic', fontSize: 34, bold: true, color: C.white, margin: 0, breakLine: false, fit: 'shrink' });
    s.addText('커머스 데이터 모델링 · 행동 분석 · 시간 검증', { x: 0.74, y: 3.0, w: 4.8, h: 0.35, fontFace: 'Malgun Gothic', fontSize: 15, color: 'DDE8E0', margin: 0 });
    s.addText('안성찬  |  CJ올리브영 Data Scientist 지원', { x: 0.74, y: 4.55, w: 4.8, h: 0.28, fontFace: 'Malgun Gothic', fontSize: 12, color: C.white, margin: 0 });
    const nodes = [
      { x: 6.5, y: 1.05, t: 'RAW', c: '86A993' },
      { x: 8.15, y: 2.1, t: 'MODEL', c: C.lime },
      { x: 6.65, y: 3.45, t: 'DECIDE', c: '43A86B' }
    ];
    nodes.forEach(n => {
      s.addShape(pptx.ShapeType.ellipse, { x: n.x, y: n.y, w: 1.15, h: 1.15, fill: { color: n.c }, line: { color: n.c } });
      s.addText(n.t, { x: n.x, y: n.y + 0.43, w: 1.15, h: 0.22, fontFace: 'Aptos', fontSize: 11, bold: true, color: n.t === 'MODEL' ? C.dark : C.white, align: 'center', margin: 0 });
    });
    s.addShape(pptx.ShapeType.line, { x: 7.55, y: 1.7, w: 0.8, h: 0.8, line: { color: 'B8CEC0', width: 2 } });
    s.addShape(pptx.ShapeType.line, { x: 7.55, y: 3.7, w: 0.8, h: -0.9, line: { color: 'B8CEC0', width: 2 } });
    s.addShape(pptx.ShapeType.line, { x: 6.95, y: 2.2, w: 0.1, h: 1.25, line: { color: 'B8CEC0', width: 2 } });
    addFooter(s, 1, true);
  }

  // 2. Profile
  {
    const s = pptx.addSlide(); s.background = { color: C.pale }; addSlideTitle(pptx, s, '경력의 중심은 “구조화하고 검증하는 일”입니다', 'Profile');
    const cards = [
      ['문제 구조화', '사용자 흐름을\n상태·조건·완료 기준으로 분해', '01'],
      ['데이터 검증', 'Excel·노드·공간·빌드 결과를\n교차 확인', '02'],
      ['협업 문서화', '개발·아트·사운드가 실행할\n요구사항과 검수 기준 작성', '03']
    ];
    cards.forEach((d, i) => { const x = 0.65 + i * 3.0; addCard(pptx, s, x, 1.45, 2.65, 1.55, { fill: C.white }); s.addText(d[2], { x: x+0.18, y:1.65, w:0.35,h:0.25,fontFace:'Aptos',fontSize:11,bold:true,color:C.lime,margin:0 }); s.addText(d[0], { x:x+0.18,y:2.0,w:2.2,h:0.3,fontFace:'Malgun Gothic',fontSize:17,bold:true,color:C.dark,margin:0 }); s.addText(d[1], { x:x+0.18,y:2.38,w:2.25,h:0.45,fontFace:'Malgun Gothic',fontSize:10.5,color:C.gray,margin:0,fit:'shrink' }); });
    s.addShape(pptx.ShapeType.line, { x: 1.0, y: 3.75, w: 7.9, h: 0, line: { color: C.line, width: 3 } });
    [['2020.09','산업부 기자'],['2021.03','게임 기획'],['2026.03','5년 실무 종료'],['현재','DS 전환 포트폴리오']].forEach((d,i)=>{ const x=0.85+i*2.5; s.addShape(pptx.ShapeType.ellipse,{x,y:3.62,w:0.25,h:0.25,fill:{color:i===3?C.lime:C.green},line:{color:C.white,width:2}}); s.addText(d[0],{x:x-0.1,y:4.02,w:1.0,h:0.2,fontFace:'Aptos',fontSize:10,bold:true,color:C.green,margin:0}); s.addText(d[1],{x:x-0.1,y:4.3,w:1.9,h:0.3,fontFace:'Malgun Gothic',fontSize:11,color:C.ink,margin:0,fit:'shrink'}); });
    addFooter(s,2);
  }

  // 3. Portfolio map
  {
    const s=pptx.addSlide(); s.background={color:C.white}; addSlideTitle(pptx,s,'세 프로젝트를 증거 수준에 따라 배치했습니다','Portfolio map');
    const data=[
      {n:'01',t:'Commerce Analytics\nEngineering Lab',sub:'모델링 · 지표 · 품질',status:'VERIFIED',fill:C.dark,tag:C.lime,tc:C.dark},
      {n:'02',t:'Public Clickstream\nBehavior Analysis',sub:'세션 특징 · 해석 통제',status:'FIX REQUIRED',fill:'E8F3EB',tag:C.amber,tc:C.white},
      {n:'03',t:'Customer Repurchase\nPrediction',sub:'Top-K · 시간 검증',status:'RE-EVALUATE',fill:'F2F5F3',tag:C.red,tc:C.white}
    ];
    data.forEach((d,i)=>{ const x=0.65+i*3.0; addCard(pptx,s,x,1.45,2.65,3.35,{fill:d.fill,line:d.fill}); s.addText(d.n,{x:x+0.2,y:1.68,w:0.45,h:0.35,fontFace:'Aptos Display',fontSize:20,bold:true,color:i===0?C.lime:C.green,margin:0}); s.addText(d.t,{x:x+0.2,y:2.25,w:2.2,h:0.9,fontFace:'Malgun Gothic',fontSize:19,bold:true,color:i===0?C.white:C.dark,margin:0,fit:'shrink'}); s.addText(d.sub,{x:x+0.2,y:3.35,w:2.1,h:0.35,fontFace:'Malgun Gothic',fontSize:11,color:i===0?'DDE8E0':C.gray,margin:0}); addPill(pptx,s,d.status,x+0.2,4.18,1.35,d.tag,d.tc); });
    s.addText('원칙  |  오류가 확인된 수치는 숨기지 않고 영향 범위와 재검증 기준을 함께 제시합니다.',{x:0.72,y:4.95,w:8.6,h:0.3,fontFace:'Malgun Gothic',fontSize:11,bold:true,color:C.green,margin:0}); addFooter(s,3);
  }

  // 4. Commerce architecture
  {
    const s=pptx.addSlide(); s.background={color:C.pale}; addSlideTitle(pptx,s,'원천 상태 이력을 신뢰 가능한 커머스 지표로','Project 1 · Architecture');
    const stages=[
      {x:0.65,w:2.1,t:'7 CSV SEEDS',b:'orders · payments\nrefunds · inventory',c:'DCEADF'},
      {x:3.15,w:2.1,t:'STAGING',b:'type / status\nlatest record / dedupe',c:'CDE3D4'},
      {x:5.65,w:1.6,t:'INTERMEDIATE',b:'reconciliation\nmovements',c:'B7D6C1'},
      {x:7.65,w:1.7,t:'MARTS',b:'facts · KPI\ninventory health',c:C.lime}
    ];
    stages.forEach((d,i)=>{ addCard(pptx,s,d.x,1.55,d.w,1.45,{fill:d.c,line:d.c,shadow:false}); s.addText(d.t,{x:d.x+0.12,y:1.85,w:d.w-0.24,h:0.25,fontFace:'Aptos',fontSize:12,bold:true,color:C.dark,align:'center',margin:0,fit:'shrink'}); s.addText(d.b,{x:d.x+0.12,y:2.25,w:d.w-0.24,h:0.45,fontFace:'Malgun Gothic',fontSize:10.5,color:C.ink,align:'center',margin:0,fit:'shrink'}); if(i<stages.length-1) addFlowArrow(pptx,s,d.x+d.w+0.08,2.26,0.28); });
    addCard(pptx,s,0.65,3.35,8.7,1.25,{fill:C.white});
    [['17','dbt models'],['47','data tests'],['5','core marts'],['2×','identical builds']].forEach((d,i)=>addStat(s,d[0],d[1],0.85+i*2.12,3.58,1.65,i===3?C.amber:C.green));
    addFooter(s,4);
  }

  // 5. Quality
  {
    const s=pptx.addSlide(); s.background={color:C.white}; addSlideTitle(pptx,s,'품질 규칙을 모델 밖의 약속으로 남겼습니다','Project 1 · Quality');
    const checks=[['KEY','고유성 · 결측'],['RELATION','참조 무결성'],['STATE','허용 상태값'],['AMOUNT','주문–결제–환불 대사'],['LATE DATA','늦은 환불 재산출'],['RERUN','행 수 · SHA-256 일치']];
    checks.forEach((d,i)=>{ const col=i%3,row=Math.floor(i/3); const x=0.65+col*2.95,y=1.45+row*1.15; addCard(pptx,s,x,y,2.6,0.86,{fill:i===5?C.dark:C.pale,line:i===5?C.dark:C.line,shadow:false}); s.addShape(pptx.ShapeType.ellipse,{x:x+0.16,y:y+0.23,w:0.26,h:0.26,fill:{color:i===5?C.lime:C.green},line:{color:i===5?C.lime:C.green}}); s.addText('✓',{x:x+0.18,y:y+0.22,w:0.22,h:0.2,fontFace:'Arial',fontSize:10,bold:true,color:i===5?C.dark:C.white,align:'center',margin:0}); s.addText(d[0],{x:x+0.55,y:y+0.15,w:1.8,h:0.18,fontFace:'Aptos',fontSize:9,bold:true,color:i===5?C.lime:C.green,margin:0}); s.addText(d[1],{x:x+0.55,y:y+0.42,w:1.8,h:0.23,fontFace:'Malgun Gothic',fontSize:11,bold:true,color:i===5?C.white:C.ink,margin:0,fit:'shrink'}); });
    addCard(pptx,s,0.65,4.0,8.7,0.75,{fill:C.mint,line:C.mint,shadow:false}); s.addText('71 / 71 PASS',{x:0.9,y:4.17,w:1.7,h:0.32,fontFace:'Aptos Display',fontSize:23,bold:true,color:C.green,margin:0}); s.addText('WARN 0  ·  ERROR 0  ·  SKIP 0  |  5개 핵심 mart 해시 일치',{x:2.85,y:4.21,w:5.9,h:0.25,fontFace:'Malgun Gothic',fontSize:12,bold:true,color:C.dark,margin:0,fit:'shrink'}); addFooter(s,5);
  }

  // 6. Clickstream
  {
    const s=pptx.addSlide(); s.background={color:C.pale}; addSlideTitle(pptx,s,'클릭 이벤트를 세션의 탐색 행동으로 변환','Project 2 · Clickstream');
    addCard(pptx,s,0.65,1.4,4.1,3.45,{fill:C.white});
    s.addChart(pptx.ChartType.doughnut,[{name:'Sessions',labels:['7+ clicks','1–6 clicks'],values:[8012,16014]}],{x:0.9,y:1.7,w:2.1,h:2.1,holeSize:68,showLegend:false,showTitle:false,showValue:false,chartColors:[C.green,'DDE7E0'],border:{color:C.white,pt:0},chartArea:{fill:{color:C.white},border:{color:C.white,pt:0}}});
    s.addText('33.3%',{x:1.22,y:2.4,w:1.45,h:0.3,fontFace:'Aptos Display',fontSize:20,bold:true,color:C.green,align:'center',margin:0,fit:'shrink'}); s.addText('7회 이상 탐색',{x:1.25,y:2.76,w:1.4,h:0.22,fontFace:'Malgun Gothic',fontSize:9.5,color:C.gray,align:'center',margin:0,fit:'shrink'});
    addStat(s,'165,474','click events',3.05,1.85,1.35); addStat(s,'24,026','sessions',3.05,2.85,1.35); addStat(s,'6.89','avg. clicks / session',3.05,3.85,1.35,C.amber);
    addCard(pptx,s,5.1,1.4,4.25,3.45,{fill:C.dark,line:C.dark});
    s.addText('해석 범위',{x:5.42,y:1.78,w:1.5,h:0.3,fontFace:'Malgun Gothic',fontSize:18,bold:true,color:C.lime,margin:0});
    addBullets(s,['탐색 깊이를 설명할 수 있음','구매·매출·리텐션은 설명할 수 없음','클릭 증가가 만족을 의미하지 않음','추천 효과에는 노출·구매 로그가 필요함'],5.42,2.25,3.5,1.55,13,C.white);
    s.addShape(pptx.ShapeType.line,{x:5.42,y:4.1,w:3.5,h:0,line:{color:'547663',width:1}}); s.addText('현재 결과는 행동 로그를 세션 특징으로 바꾸는 단계까지 증명합니다.',{x:5.42,y:4.28,w:3.45,h:0.35,fontFace:'Malgun Gothic',fontSize:10.5,bold:true,color:'DDE8E0',margin:0,fit:'shrink'});
    addFooter(s,6);
  }

  // 7. Clickstream review
  {
    const s=pptx.addSlide(); s.background={color:C.white}; addSlideTitle(pptx,s,'“첫 카테고리” 정의 오류를 데이터로 확인','Project 2 · Code review');
    addCard(pptx,s,0.65,1.4,4.1,2.2,{fill:C.softRed,line:'E7C6C1'}); addPill(pptx,s,'INCORRECT',0.9,1.7,1.05,C.red); s.addText('MIN(main_category)',{x:0.9,y:2.25,w:3.25,h:0.45,fontFace:'Consolas',fontSize:20,bold:true,color:C.red,margin:0}); s.addText('가장 이른 클릭이 아니라\n가장 작은 카테고리 코드를 선택',{x:0.9,y:2.88,w:3.1,h:0.5,fontFace:'Malgun Gothic',fontSize:12,color:C.ink,margin:0,fit:'shrink'});
    addCard(pptx,s,5.25,1.4,4.1,2.2,{fill:C.mint,line:'BBD6C3'}); addPill(pptx,s,'CORRECTION',5.5,1.7,1.15,C.green); s.addText('arg_min(category, order)',{x:5.5,y:2.25,w:3.4,h:0.45,fontFace:'Consolas',fontSize:18,bold:true,color:C.green,margin:0,fit:'shrink'}); s.addText('클릭 순서가 가장 이른 행의\n카테고리를 선택',{x:5.5,y:2.88,w:3.0,h:0.5,fontFace:'Malgun Gothic',fontSize:12,color:C.ink,margin:0,fit:'shrink'});
    addFlowArrow(pptx,s,4.78,2.48,0.32);
    addCard(pptx,s,0.65,3.95,8.7,0.75,{fill:C.dark,line:C.dark,shadow:false}); s.addText('5,422',{x:0.95,y:4.07,w:1.2,h:0.38,fontFace:'Aptos Display',fontSize:25,bold:true,color:C.lime,margin:0}); s.addText('/ 24,026 sessions',{x:2.0,y:4.17,w:1.8,h:0.24,fontFace:'Aptos',fontSize:12,bold:true,color:C.white,margin:0}); s.addText('영향받은 카테고리 비교는 수정 전 제출 성과에서 제외',{x:4.25,y:4.16,w:4.4,h:0.25,fontFace:'Malgun Gothic',fontSize:12,bold:true,color:C.white,margin:0,align:'right',fit:'shrink'}); addFooter(s,7);
  }

  // 8. Repurchase design
  {
    const s=pptx.addSlide(); s.background={color:C.pale}; addSlideTitle(pptx,s,'고객 점수를 “상위 10% 검토” 의사결정으로 연결','Project 3 · Repurchase');
    const flow=[['TRANSACTIONS','541,909 rows'],['CUSTOMER FEATURES','RFM · AOV · diversity'],['LOGISTIC SCORE','90-day repurchase'],['TOP 10%','CRM review queue']];
    flow.forEach((d,i)=>{const x=0.55+i*2.35; addCard(pptx,s,x,1.5,1.9,1.2,{fill:i===3?C.dark:C.white,line:i===3?C.dark:C.line}); s.addText(d[0],{x:x+0.12,y:1.8,w:1.65,h:0.2,fontFace:'Aptos',fontSize:10,bold:true,color:i===3?C.lime:C.green,align:'center',margin:0,fit:'shrink'}); s.addText(d[1],{x:x+0.12,y:2.14,w:1.65,h:0.25,fontFace:'Malgun Gothic',fontSize:10.5,color:i===3?C.white:C.ink,align:'center',margin:0,fit:'shrink'}); if(i<3)addFlowArrow(pptx,s,x+1.95,2.08,0.25);});
    addCard(pptx,s,0.65,3.2,8.7,1.4,{fill:C.white}); s.addText('평가 설계',{x:0.95,y:3.52,w:1.1,h:0.3,fontFace:'Malgun Gothic',fontSize:18,bold:true,color:C.dark,margin:0});
    [['ROC-AUC','전체 순위'],['Precision@10%','명단 정확도'],['Recall@10%','재구매 고객 포착'],['Baseline','recency only']].forEach((d,i)=>{const x=2.25+i*1.72;s.addText(d[0],{x,y:3.46,w:1.5,h:0.22,fontFace:'Aptos',fontSize:11,bold:true,color:C.green,align:'center',margin:0,fit:'shrink'});s.addText(d[1],{x,y:3.87,w:1.5,h:0.3,fontFace:'Malgun Gothic',fontSize:10,color:C.gray,align:'center',margin:0,fit:'shrink'});});
    s.addText('오프라인 순위 성능 ≠ 캠페인이 만든 증분 구매',{x:2.15,y:4.65,w:5.8,h:0.3,fontFace:'Malgun Gothic',fontSize:13,bold:true,color:C.red,align:'center',margin:0}); addFooter(s,8);
  }

  // 9. Leakage
  {
    const s=pptx.addSlide(); s.background={color:C.white}; addSlideTitle(pptx,s,'재현되는 수치라도 평가 설계가 틀리면 사용하지 않습니다','Project 3 · Leakage audit');
    s.addText('TRAIN LABEL WINDOWS',{x:0.72,y:1.45,w:1.8,h:0.2,fontFace:'Aptos',fontSize:9,bold:true,color:C.green,margin:0,charSpacing:1.2});
    const bars=[
      {y:1.9,start:1.45,w:3.2,label:'Jun 08 → Sep 05',c:'A8C8B2'},
      {y:2.55,start:2.15,w:3.2,label:'Jul 08 → Oct 05',c:C.amber},
      {y:3.2,start:2.85,w:3.2,label:'Aug 08 → Nov 05',c:C.red}
    ];
    bars.forEach(b=>{s.addShape(pptx.ShapeType.roundRect,{x:b.start,y:b.y,w:b.w,h:0.38,rectRadius:0.08,fill:{color:b.c},line:{color:b.c}});s.addText(b.label,{x:b.start+0.18,y:b.y+0.09,w:1.62,h:0.15,fontFace:'Aptos',fontSize:8.5,bold:true,color:b.c===C.red?C.white:C.dark,align:'left',margin:0,fit:'shrink'});});
    s.addShape(pptx.ShapeType.line,{x:4.8,y:1.55,w:0,h:2.45,line:{color:C.dark,width:2,dash:'dash'}}); s.addText('FINAL EVAL\nSep 08 →',{x:4.95,y:1.38,w:1.15,h:0.5,fontFace:'Aptos',fontSize:10,bold:true,color:C.dark,margin:0});
    addCard(pptx,s,6.3,1.45,3.05,2.55,{fill:C.softRed,line:'E7C6C1'}); addPill(pptx,s,'HIGH',6.6,1.73,0.65,C.red); s.addText('7월·8월 학습 레이블이\n최종 평가 미래 구간과 겹침',{x:6.6,y:2.2,w:2.45,h:0.75,fontFace:'Malgun Gothic',fontSize:16,bold:true,color:C.red,margin:0,fit:'shrink'}); s.addText('현재 성능표는 최종 성과로 사용하지 않음',{x:6.6,y:3.25,w:2.35,h:0.42,fontFace:'Malgun Gothic',fontSize:11,color:C.ink,margin:0,fit:'shrink'});
    addCard(pptx,s,0.65,4.35,8.7,0.5,{fill:C.mint,line:C.mint,shadow:false}); s.addText('QUALITY GATE  ·  training_label_end < evaluation_cutoff  ·  walk-forward 재평가',{x:0.9,y:4.5,w:8.15,h:0.2,fontFace:'Aptos',fontSize:11,bold:true,color:C.green,align:'center',margin:0,fit:'shrink'}); addFooter(s,9);
  }

  // 10. Work method and close
  {
    const s=pptx.addSlide(); s.background={color:C.dark};
    s.addText('HOW I WORK',{x:0.72,y:0.55,w:2.2,h:0.25,fontFace:'Aptos',fontSize:11,bold:true,charSpacing:2,color:C.lime,margin:0});
    s.addText('모델보다 먼저,\n믿을 수 있는 판단 구조를 만듭니다', {x:0.72,y:1.05,w:7.6,h:1.0,fontFace:'Malgun Gothic',fontSize:28,bold:true,color:C.white,margin:0,fit:'shrink'});
    const steps=[['01','질문'],['02','분석 단위'],['03','시점·특징'],['04','기준선·지표'],['05','품질 게이트'],['06','한계·다음 실험']];
    steps.forEach((d,i)=>{const x=0.72+i*1.45; s.addShape(pptx.ShapeType.ellipse,{x,y:2.8,w:0.48,h:0.48,fill:{color:i===5?C.lime:'2B6245'},line:{color:i===5?C.lime:'2B6245'}});s.addText(d[0],{x,y:2.94,w:0.48,h:0.15,fontFace:'Aptos',fontSize:9,bold:true,color:i===5?C.dark:C.white,align:'center',margin:0});s.addText(d[1],{x:x-0.25,y:3.48,w:1.0,h:0.32,fontFace:'Malgun Gothic',fontSize:10.5,color:'DDE8E0',align:'center',margin:0,fit:'shrink'});if(i<5)s.addShape(pptx.ShapeType.line,{x:x+0.52,y:3.04,w:0.86,h:0,line:{color:'6A9179',width:1.5}});});
    addCard(pptx,s,0.72,4.18,8.55,0.64,{fill:'1C4932',line:'1C4932',shadow:false}); s.addText('상용 DS 운영 경험은 아직 없습니다. 대신 데이터 범위·평가 오류·역할 경계를 정확히 밝히고, 검증 가능한 다음 단계를 제시합니다.',{x:0.98,y:4.36,w:8.05,h:0.25,fontFace:'Malgun Gothic',fontSize:12,bold:true,color:C.white,align:'center',margin:0,fit:'shrink'});
    s.addText('github.com/RaphaelAhn/data-portfolio',{x:0.74,y:5.0,w:3.5,h:0.2,fontFace:'Aptos',fontSize:10,color:C.lime,margin:0,hyperlink:{url:'https://github.com/RaphaelAhn/data-portfolio'}}); addFooter(s,10,true);
  }

  await pptx.writeFile({ fileName: PPTX_PATH });
}

(async () => {
  await buildDocx();
  await buildPptx();
  console.log(DOCX_PATH);
  console.log(PPTX_PATH);
})().catch(err => { console.error(err); process.exit(1); });
