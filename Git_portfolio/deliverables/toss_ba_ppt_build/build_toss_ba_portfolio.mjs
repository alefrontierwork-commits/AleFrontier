import fs from "node:fs/promises";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const OUT = "C:/Git_portfolio/deliverables/토스_Business_Analyst_포트폴리오.pptx";
const W = 1280;
const H = 720;
const C = {
  ink: "#101828",
  muted: "#667085",
  light: "#F2F4F7",
  line: "#D0D5DD",
  blue: "#3182F6",
  sky: "#EAF3FF",
  navy: "#14213D",
  white: "#FFFFFF",
  amber: "#F79009",
  amberBg: "#FFF4E5",
  green: "#12B76A",
  greenBg: "#E9F9F0",
  red: "#D92D20",
  redBg: "#FEECEA",
};

async function saveBlob(path, blob) {
  await fs.writeFile(path, new Uint8Array(await blob.arrayBuffer()));
}

function rect(slide, x, y, w, h, fill, radius = "rounded-xl", line = "none") {
  return slide.shapes.add({
    geometry: radius === "none" ? "rect" : "roundRect",
    position: { left: x, top: y, width: w, height: h },
    fill,
    line: line === "none" ? { style: "solid", fill: "none", width: 0 } : { style: "solid", fill: line, width: 1 },
    ...(radius === "none" ? {} : { borderRadius: radius }),
  });
}

function text(slide, value, x, y, w, h, size = 18, color = C.ink, bold = false, align = "left") {
  const shape = slide.shapes.add({
    geometry: "textbox",
    position: { left: x, top: y, width: w, height: h },
    fill: "none",
    line: { style: "solid", fill: "none", width: 0 },
  });
  shape.text = value;
  shape.text.style = { fontSize: size, color, bold, alignment: align, fontFace: "Malgun Gothic" };
  return shape;
}

function footer(slide, n) {
  text(slide, "합성 데이터 기반 포트폴리오 데모 · 실제 운영 데이터 및 성과를 주장하지 않음", 72, 682, 900, 18, 10, C.muted);
  text(slide, String(n).padStart(2, "0"), 1168, 678, 40, 22, 12, C.muted, true, "right");
}

function label(slide, value, x, y, w, color = C.blue) {
  text(slide, value.toUpperCase(), x, y, w, 22, 12, color, true);
}

function title(slide, value, sub, n, dark = false) {
  label(slide, "토스 BUSINESS ANALYST 포트폴리오", 72, 50, 380, dark ? "#9EC5FF" : C.blue);
  text(slide, value, 72, 86, 1080, 60, 38, dark ? C.white : C.ink, true);
  if (sub) text(slide, sub, 72, 152, 1000, 42, 18, dark ? "#D0D5DD" : C.muted);
  if (!dark) footer(slide, n);
}

function arrow(slide, x, y, w = 52, color = C.blue) {
  text(slide, "→", x, y, w, 36, 30, color, true, "center");
}

function card(slide, x, y, w, h, headline, body, accent = C.blue) {
  rect(slide, x, y, w, h, C.white, "rounded-xl", C.line);
  rect(slide, x, y, 7, h, accent, "rounded-xl");
  const compact = h <= 100;
  text(slide, headline, x + 24, y + (compact ? 12 : 22), w - 48, compact ? 22 : 34, compact ? 16 : 20, C.ink, true);
  text(slide, body, x + 24, y + (compact ? 42 : 66), w - 48, compact ? h - 50 : h - 82, compact ? 12 : 15, C.muted);
}

function flowNode(slide, x, y, w, h, kicker, headline, body, color = C.blue) {
  rect(slide, x, y, w, h, C.white, "rounded-xl", C.line);
  rect(slide, x + 20, y + 18, 34, 8, color, "rounded-xl");
  text(slide, kicker, x + 20, y + 40, w - 40, 18, 11, color, true);
  text(slide, headline, x + 20, y + 68, w - 40, 44, 20, C.ink, true);
  text(slide, body, x + 20, y + 116, w - 40, h - 132, 14, C.muted);
}

const deck = Presentation.create({ slideSize: { width: W, height: H } });

// 1. Cover
{
  const s = deck.slides.add();
  s.background.fill = C.navy;
  label(s, "토스 BUSINESS ANALYST", 76, 74, 320, "#9EC5FF");
  text(s, "B2B 매출 운영과\nAX 포트폴리오", 76, 142, 720, 160, 56, C.white, true);
  text(s, "의사결정용 데이터 마트부터 Sales Ops 실행 흐름,\n안전한 AI 지원까지 연결한 포트폴리오입니다.", 78, 334, 680, 78, 22, "#D0D5DD");
  rect(s, 76, 510, 314, 40, "#1D3557", "rounded-xl");
  text(s, "SQL · dbt · Sales Ops · AI 가드레일", 94, 519, 278, 22, 14, "#B8D6FF", true);
  rect(s, 866, 94, 266, 474, "#1D3557", "rounded-xl");
  text(s, "데이터 신호", 908, 142, 180, 30, 18, "#B8D6FF", true);
  text(s, "데이터 마트", 908, 220, 180, 30, 18, C.white, true);
  text(s, "실행 큐", 908, 298, 180, 30, 18, C.white, true);
  text(s, "사람의 검토", 908, 376, 180, 30, 18, C.white, true);
  text(s, "안전한 AI", 908, 454, 180, 30, 18, C.white, true);
  text(s, "합성 데이터 기반 포트폴리오 데모", 76, 654, 420, 18, 11, "#98A2B3");
}

// 2. Positioning
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "BA는 데이터 신호를 다음 행동으로 바꿉니다.", "리포팅 자체보다 현업의 실행으로 이어지는 운영 흐름에 집중했습니다.", 2);
  flowNode(s, 76, 270, 222, 216, "입력", "흩어진 데이터 신호", "리드, 활동, 영업기회, 매출 정보가 서로 다른 화면에 존재합니다.");
  arrow(s, 306, 354);
  flowNode(s, 372, 270, 222, 216, "모델", "의사결정용 데이터 마트", "필드를 표준화하고 품질을 검증해 판단 근거를 드러냅니다.", C.green);
  arrow(s, 602, 354, 52, C.green);
  flowNode(s, 668, 270, 222, 216, "업무 흐름", "담당자별 실행 큐", "담당자가 누구를 왜 먼저 볼지 바로 확인합니다.", C.amber);
  arrow(s, 898, 354, 52, C.amber);
  flowNode(s, 964, 270, 222, 216, "통제", "사람이 검토한 실행", "AI는 보조하고 CRM 기록이나 발송 전 사람이 확인합니다.", C.red);
}

// 3. Case 1
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "사례 1 — 오늘 먼저 볼 리드를 우선순위화합니다.", "블랙박스 점수 대신 근거를 설명할 수 있는 B2B 리드 점수와 Sales Ops Copilot을 설계했습니다.", 3);
  text(s, "의사결정 규칙", 76, 250, 250, 26, 20, C.ink, true);
  text(s, "우선순위 점수 = 의도 + 적합도 + 예상 가치", 76, 286, 550, 42, 27, C.blue, true);
  text(s, "영업 담당자가 추천 근거를 직접 검토할 수 있도록 구성했습니다.", 76, 342, 514, 50, 17, C.muted);
  card(s, 690, 242, 144, 192, "의도", "관측된 활동\n데모 요청\n가격 페이지 조회", C.blue);
  text(s, "+", 842, 311, 38, 40, 30, C.muted, true, "center");
  card(s, 888, 242, 144, 192, "적합도", "기업 규모\n산업 맥락\n담당자 정보", C.green);
  text(s, "+", 1040, 311, 38, 40, 30, C.muted, true, "center");
  card(s, 1086, 242, 144, 192, "가치", "영업기회 단계\n예상 가치\n권장 행동", C.amber);
  rect(s, 76, 470, 1100, 104, C.sky, "rounded-xl");
  text(s, "P0", 108, 500, 66, 36, 28, C.blue, true);
  text(s, "40점 이상 · 오늘 접촉", 188, 503, 260, 30, 18, C.ink, true);
  text(s, "P1", 510, 500, 66, 36, 28, C.amber, true);
  text(s, "20–39점 · 맥락 검토", 590, 503, 288, 30, 18, C.ink, true);
  text(s, "P2", 936, 500, 66, 36, 28, C.muted, true);
  text(s, "19점 이하 · 신호 관찰", 1016, 503, 230, 30, 18, C.ink, true);
}

// 4. Case 1 architecture
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "모든 추천은 원천 신호까지 추적할 수 있어야 합니다.", "데이터 준비, 판단 로직, 사람의 실행 경계를 분리했습니다.", 4);
  flowNode(s, 76, 254, 222, 260, "원천", "합성 CRM + 활동", "리드 속성, 접점, 영업기회, 매출 데이터를 사용합니다.", C.blue);
  arrow(s, 307, 352);
  flowNode(s, 376, 254, 222, 260, "DBT", "표준화 + 품질 테스트", "필드와 키·관계를 검증해 신뢰할 입력을 만듭니다.", C.green);
  arrow(s, 607, 352, 52, C.green);
  flowNode(s, 676, 254, 222, 260, "마트", "리드 우선순위 모델", "등급, 점수 근거, 권장 다음 행동을 산출합니다.", C.amber);
  arrow(s, 907, 352, 52, C.amber);
  flowNode(s, 976, 254, 222, 260, "운영", "실행 큐 + Copilot", "담당자는 큐를 좁혀 보고 Copilot의 근거 있는 초안을 검토합니다.", C.red);
  text(s, "명시적인 사람의 확인 없이는 CRM 기록이나 고객 접촉을 실행하지 않습니다.", 208, 560, 864, 30, 18, C.red, true, "center");
}

// 5. Case 2
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "사례 2 — 일별 모니터링과 성과 귀속을 구분합니다.", "채널·캠페인 데이터 마트는 운영 현황을 보여 주며 코호트 전환 성과로 해석하지 않습니다.", 5);
  rect(s, 76, 246, 532, 300, C.light, "rounded-xl");
  text(s, "일별 유입 신호", 108, 278, 360, 32, 24, C.ink, true);
  text(s, "리드", 112, 350, 130, 22, 15, C.muted);
  text(s, "MQLs", 112, 406, 130, 22, 15, C.muted);
  text(s, "SQLs", 112, 462, 130, 22, 15, C.muted);
  for (const [y, width, c] of [[350, 250, C.blue], [406, 190, C.green], [462, 130, C.amber]]) rect(s, 224, y, width, 18, c, "rounded-xl");
  rect(s, 676, 246, 532, 300, C.sky, "rounded-xl");
  text(s, "일별 매출 신호", 708, 278, 360, 32, 24, C.ink, true);
  text(s, "인식 매출은 리드 생성일이 아니라\n고유한 매출 인식일에 관찰합니다.", 708, 350, 390, 54, 18, C.muted);
  rect(s, 708, 446, 220, 44, C.white, "rounded-xl");
  text(s, "채널 + 캠페인", 726, 456, 186, 22, 14, C.blue, true);
  text(s, "해석의 경계", 76, 586, 250, 24, 18, C.red, true);
  text(s, "별도의 귀속 모델 없이 일별 리드·매출 화면을 코호트 전환이나 캠페인 ROI로 해석하지 않습니다.", 328, 586, 846, 24, 16, C.ink);
}

// 6. Case 3
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "사례 3 — 실행 큐가 분석을 실제 업무로 연결합니다.", "UI는 판단 근거를 보여 주고 Copilot은 사람이 검토할 추천만 제공합니다.", 6);
  rect(s, 76, 238, 560, 324, C.navy, "rounded-xl");
  text(s, "리드 우선순위 데스크", 110, 276, 290, 28, 22, C.white, true);
  rect(s, 110, 328, 118, 74, "#1D3557", "rounded-xl");
  text(s, "4", 132, 340, 40, 32, 28, C.white, true);
  text(s, "검토할 리드", 132, 374, 80, 16, 11, "#C7D7FE");
  rect(s, 246, 328, 118, 74, "#1D3557", "rounded-xl");
  text(s, "2", 268, 340, 40, 32, 28, "#9EC5FF", true);
  text(s, "오늘의 P0", 268, 374, 80, 16, 11, "#C7D7FE");
  rect(s, 382, 328, 210, 74, "#1D3557", "rounded-xl");
  text(s, "우선순위 + 근거", 402, 346, 164, 22, 14, C.white, true);
  text(s, "담당자별 실행 큐", 110, 446, 380, 22, 15, "#C7D7FE");
  card(s, 722, 238, 434, 82, "1. 승인된 마트 값만 사용", "승인되지 않은 맥락이나 고객 사실을 추론하지 않습니다.", C.blue);
  card(s, 722, 344, 434, 82, "2. 불확실성과 최신성 표시", "모든 추천에 근거, 미확인 정보, 데이터 기준 시각을 표시합니다.", C.amber);
  card(s, 722, 450, 434, 82, "3. 사람의 명시적 확인", "검토 없이 CRM 업무, 메시지, 재무 결정을 자동 실행하지 않습니다.", C.red);
}

// 7. Review
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "운영 환경의 보완점까지 포트폴리오에 담았습니다.", "코드 리뷰는 데이터 정확성, 의사결정 계약, 보안 경계에 초점을 맞췄습니다.", 7);
  card(s, 76, 244, 254, 246, "점수 최신성", "과거 활동 신호에는 감쇠를 적용하고 영업기회 가치는 현재 활성 스냅샷을 사용해야 합니다.", C.red);
  card(s, 356, 244, 254, 246, "성과 귀속 경계", "리드 생성일과 매출 인식일은 서로 다른 기준입니다. 전환 주장에는 코호트 마트가 필요합니다.", C.amber);
  card(s, 636, 244, 254, 246, "데이터 계약", "매출과 리드 관계, 마트의 의도된 grain을 테스트하고 고아 레코드를 감사해야 합니다.", C.green);
  card(s, 916, 244, 254, 246, "UI · 접근 통제", "UI는 하나의 마트 원천을 사용하고 실데이터 연결 전에 허용·거부 경로를 테스트해야 합니다.", C.blue);
  rect(s, 76, 538, 1094, 54, C.light, "rounded-xl");
  text(s, "정적 리뷰 결과: 운영 보완이 필요한 Medium 4건, Low 3건 · 실제 회사 성과를 주장하지 않음", 104, 554, 1020, 22, 16, C.ink, true, "center");
}

// 8. Validation
{
  const s = deck.slides.add();
  s.background.fill = C.white;
  title(s, "좋은 BA 프로토타입은 측정 가능한 검증으로 완성됩니다.", "화면 구현이 아니라 우선순위 업무가 실제로 개선되는지를 KPI로 확인합니다.", 8);
  const cols = [76, 346, 616, 886];
  const items = [
    ["01", "속도", "P0 판정부터 첫 접촉까지 걸린 시간", C.blue],
    ["02", "수용도", "담당자의 추천 행동 수용률", C.green],
    ["03", "성과", "기준선 대비 후속 단계 전환율", C.amber],
    ["04", "안전", "근거 일치율, 권한 실패, 미확인 쓰기", C.red],
  ];
  for (let i = 0; i < items.length; i++) {
    const [num, head, body, c] = items[i];
    rect(s, cols[i], 274, 224, 238, C.white, "rounded-xl", C.line);
    text(s, num, cols[i] + 22, 302, 70, 42, 30, c, true);
    text(s, head, cols[i] + 22, 366, 170, 30, 22, C.ink, true);
    text(s, body, cols[i] + 22, 414, 178, 70, 15, C.muted);
  }
  text(s, "검증 계획이며 실제 성과 데이터가 아닙니다.", 76, 566, 480, 22, 14, C.muted, true);
}

// 9. Closing
{
  const s = deck.slides.add();
  s.background.fill = C.navy;
  label(s, "마무리", 76, 74, 120, "#9EC5FF");
  text(s, "데이터와 실행 사이에\n다리를 놓습니다.", 76, 132, 710, 148, 52, C.white, true);
  text(s, "이 포트폴리오는 B2B 조직을 위한 BA 접근을 보여 줍니다.\n판단은 추적 가능하게, 업무는 실행 가능하게, AI 지원은 검토 가능하게 설계했습니다.", 78, 318, 820, 76, 21, "#D0D5DD");
  rect(s, 76, 472, 1064, 82, "#1D3557", "rounded-xl");
  text(s, "다음 단계: dbt build/test · 과거 결과로 점수 보정 · UI 데이터 원천 단일화 · 접근권한과 확인 절차 강제", 104, 498, 1008, 28, 16, "#B8D6FF", true, "center");
  text(s, "토스 Business Analyst 포트폴리오", 76, 654, 360, 18, 11, "#98A2B3");
  text(s, "09", 1168, 650, 40, 22, 12, "#98A2B3", true, "right");
}

for (let i = 0; i < deck.slides.items.length; i++) {
  const png = await deck.export({ slide: deck.slides.items[i], format: "png", scale: 1 });
  await saveBlob(`C:/Git_portfolio/deliverables/toss_ba_ppt_build/slide-${String(i + 1).padStart(2, "0")}.png`, png);
}
const montage = await deck.export({ format: "webp", montage: true, scale: 1 });
await saveBlob("C:/Git_portfolio/deliverables/toss_ba_ppt_build/montage.webp", montage);
const pptx = await PresentationFile.exportPptx(deck);
await pptx.save(OUT);
