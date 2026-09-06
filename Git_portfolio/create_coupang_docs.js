const fs = require('fs');
const path = require('path');
const {
  AlignmentType, BorderStyle, Document, Packer, Paragraph, TabStopType,
  TabStopPosition, TextRun, UnderlineType
} = require('docx');

const outDir = path.join(__dirname, 'coupang_application');
fs.mkdirSync(outDir, { recursive: true });

const navy = '17365D';
const blue = '2E75B6';
const gray = '5B6573';
const light = 'D9E2F3';

const text = (value, options = {}) => new TextRun({
  text: value,
  font: 'Malgun Gothic',
  size: options.size ?? 19,
  bold: options.bold ?? false,
  color: options.color ?? '1F2937',
  italics: options.italics ?? false,
  break: options.break,
});

const p = (children = [], options = {}) => new Paragraph({
  children: Array.isArray(children) ? children : [children],
  spacing: { after: options.after ?? 70, before: options.before ?? 0, line: options.line ?? 276 },
  alignment: options.alignment,
  tabStops: options.tabStops,
  border: options.border,
  pageBreakBefore: options.pageBreakBefore,
});

const section = (label) => p(text(label, { size: 22, bold: true, color: navy }), {
  before: 210,
  after: 100,
  border: { bottom: { style: BorderStyle.SINGLE, size: 9, color: blue, space: 4 } },
});

const roleLine = (org, role, dates) => p([
  text(org, { size: 20, bold: true, color: navy }), text(` | ${role}`), text(`\t${dates}`, { color: gray })
], { after: 28, tabStops: [{ type: TabStopType.RIGHT, position: TabStopPosition.MAX }] });

const bullet = (value) => p(text(value), { after: 28 });

const base = (children) => new Document({
  styles: { default: { document: { run: { font: 'Malgun Gothic', size: 19 } } } },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 850, right: 850, bottom: 850, left: 850 } } },
    children,
  }],
});

async function makeResume() {
  const children = [
    p(text('안성찬', { size: 36, bold: true, color: navy }), { after: 30 }),
    p(text('Business Analyst (Retail Finance) 지원 이력서', { size: 20, color: blue, bold: true }), { after: 80 }),
    p([text('[전화번호]  |  [이메일]  |  [포트폴리오 링크]', { size: 17, color: gray })], { after: 110 }),
    section('PROFILE'),
    p(text('모바일 MMORPG 기획팀에서 5년간 공간·콘텐츠 데이터·퀘스트 조건을 문서와 Excel로 구조화하고, Unity 구현 및 빌드 검증까지 연결했습니다. 문제를 항목·조건·담당 범위로 분해하고, 구현 결과를 대조하여 후속 조치를 관리한 경험을 바탕으로 데이터 기반 의사결정 지원 업무로의 전환을 준비하고 있습니다.')),
    section('CORE STRENGTHS'),
    bullet('데이터 구조화 및 검증: 월드·맵·날씨·사운드·퀘스트·스폰 계열 데이터를 Excel로 관리하고, 에디터 값·노드·공간 조건을 대조하여 연결 상태를 확인하였음'),
    bullet('문제 정의와 기준화: 공간·기능·조건의 문제를 위치와 제작 항목 단위로 특정하고, 담당 조직별 완료 조건과 수정 우선순위를 문서화하였음'),
    bullet('협업 및 품질 관리: 개발·아트·사운드 조직의 요청사항과 반영 결과를 대조하고, 빌드에서 이동·충돌·스폰·퀘스트 진행을 재검증하였음'),
    bullet('도구: Excel, Unity, FBX 블록아웃, 사내 퀘스트 노드 도구'),
    section('EXPERIENCE'),
    roleLine('KATKIT', '모바일 MMORPG 기획팀 | 레벨 디자인', '2021.03–2026.03'),
    p(text('개발·통합·테스트·폴리싱 단계 참여 | 클로즈 베타 직전까지 참여', { size: 17, color: gray }), { after: 50 }),
    bullet('5개 지역 필드와 층·구역·세부 맵 기준 약 40개 던전의 콘셉트, 동선, 배치 기준 및 FBX 블록아웃을 설계하였음'),
    bullet('필드 배틀맵 33개의 스폰을 수정하고, 배틀맵 선택 규칙·포털 구조·월드·스폰·사운드 데이터를 관리하였음'),
    bullet('퀘스트 선행 조건, NPC, 대화 키, 보상, 종료 노드를 연결하고 수락부터 완료까지의 진행 흐름을 빌드에서 확인하였음'),
    bullet('개발·아트·사운드 수정 요청서를 작성하고 반영 결과를 검수했으며, 미니맵·내비메시·충돌·이동·표시 관련 후속 수정 항목을 관리하였음'),
    bullet('상업 거점 A의 문제를 4개 구역과 삭제·이동·추가 제작 항목으로 분해하고, 기능 위치와 검수 기준을 명확히 하였음'),
    roleLine('이포커스', '산업부 기자', '2020.09–2021.02'),
    bullet('이해관계자 인터뷰와 사실관계 교차 확인을 통해 복잡한 산업 정보를 마감 내 기사 구조로 정리하였음'),
    section('EDUCATION & TRAINING'),
    roleLine('한국방송통신대학교', '컴퓨터과학·통계학 재학', '[재학 기간 미기재]'),
    roleLine('서인천고등학교', '졸업', '[졸업 연도 미기재]'),
    p(text('Epic Games Game Design, Google AI Essentials | 2026.03–2026.04', { size: 18 }), { after: 35 }),
    section('ADDITIONAL INFORMATION'),
    p(text('병역: 보충역 제대', { size: 18 })),
  ];
  fs.writeFileSync(path.join(outDir, '안성찬_쿠팡_Business_Analyst_이력서.docx'), await Packer.toBuffer(base(children)));
}

async function makeLetter() {
  const children = [
    p(text('커버레터', { size: 32, bold: true, color: navy }), { after: 25 }),
    p(text('쿠팡 Business Analyst (Retail Finance) 지원 | 안성찬', { size: 19, color: blue, bold: true }), { after: 100 }),
    section('지원 동기'),
    p(text('저는 복잡한 문제를 실행 가능한 기준으로 구조화하고, 실제 구현 결과까지 확인하는 방식으로 일해 왔습니다. 모바일 MMORPG 기획팀에서 공간·퀘스트·스폰 데이터를 연결하고 빌드에서 흐름을 검증한 경험을 통해, 의사결정의 출발점은 해석 가능한 데이터와 신뢰할 수 있는 기준이라는 점을 배웠습니다. 수백만 개의 상품과 복잡한 유통 구조를 데이터로 모델링해 Retail 비즈니스의 의사결정을 지원하는 쿠팡 Retail FP&A Business Analyst 직무에 도전하고자 합니다.')), 
    section('문제를 구조화하고, 완료 조건까지 연결한 경험'),
    p(text('KATKIT에서 5개 지역 필드, 약 40개 던전 범위의 레벨 제작에 참여했습니다. 이 과정에서 공간 설계만 담당한 것이 아니라 월드·맵·날씨·사운드·퀘스트·스폰 계열 데이터를 Excel로 관리하고, 포털·NPC·퀘스트 노드·공간의 연결 조건을 함께 확인했습니다. 오류가 발생하거나 수정이 필요한 경우에는 문제를 막연한 의견으로 남기지 않고 위치, 조건, 제작 항목, 담당 조직 단위로 분해했습니다. 이후 개발·아트·사운드 조직에 요청 기준을 전달하고, 빌드에서 반영 결과를 대조하며 후속 수정 사항을 관리했습니다.')), 
    p(text('예를 들어 상업 거점 A 개편에서는 어두운 인상, 기능성 NPC 분산, 반복 오브젝트, 구역별 역할 불명확이라는 문제를 4개 구역과 삭제·이동·추가 항목으로 나누었습니다. 이를 바탕으로 기능 위치와 검수 기준을 문서화하고, 실제 구현 화면에서 누락·위치·가독성 문제를 확인했습니다. 이러한 경험은 복잡한 현황을 측정 가능한 단위로 정의하고, 이해관계자가 같은 기준으로 실행하도록 지원하는 업무 방식과 연결됩니다.')), 
    section('Retail Finance BA로 전환하며'),
    p(text('저의 강점은 데이터를 단독 산출물이 아니라 의사결정과 실행을 연결하는 매개로 다루는 태도입니다. 산업부 기자로서 이해관계자의 설명을 교차 확인하고 복잡한 정보를 구조화했던 경험도, 현상을 하나의 관점으로 단정하지 않고 근거를 확인하는 습관의 기반이 되었습니다. 쿠팡에서는 Retail FP&A의 P&L 데이터와 KPI가 의미하는 비즈니스 맥락을 빠르게 학습하고, 정확한 정의와 재현 가능한 분석 기준을 만드는 데 기여하고 싶습니다.')), 
    p(text('새로운 도메인에서도 제공된 자료에 없는 경험을 과장하지 않고, Excel 기반 데이터 관리·조건 검증·반복 업무 기준화 경험을 토대로 빠르게 학습하겠습니다. 빠르게 변화하는 환경에서도 문제를 정의하고, 실행 가능한 자료와 검증 가능한 결과로 끝까지 책임지는 분석가가 되겠습니다.')), 
    p(text('감사합니다.', { size: 19, bold: true, color: navy }), { before: 150 }),
    p(text('안성찬 드림', { size: 18 }), { after: 0 }),
  ];
  fs.writeFileSync(path.join(outDir, '안성찬_쿠팡_Business_Analyst_커버레터.docx'), await Packer.toBuffer(base(children)));
}

Promise.all([makeResume(), makeLetter()]).catch((error) => { console.error(error); process.exit(1); });
