import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
import { Presentation, PresentationFile, FileBlob } from "@oai/artifact-tool";

const workspaceDir = "C:/AleFrontier";
const buildDir = path.join(workspaceDir, "outputs/.build_krafton_portfolio_20260929");
const renderDir = path.join(buildDir, "renders");
const finalPath = path.join(workspaceDir, "outputs/krafton_portfolio_20260929/PUBG_유료화_기획자_지원_포트폴리오_개인정보제외_v2.pptx");
const skillDir = "C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.927.11222/skills/presentations";
const W = 1600;
const H = 900;
const FONT = "Malgun Gothic";
const C = {
  bg: "#F6F8FA", white: "#FFFFFF", ink: "#102B42", body: "#32495A",
  muted: "#627584", teal: "#087F83", pale: "#E7F2F1", line: "#D5DEE5",
  dark: "#0E1B25", light: "#B7C9D5", gold: "#D49C36", red: "#C85D4C"
};

const sources = {
  resume: "C:/AleFrontier/outputs/wanted_game_data_resume_20260926.md",
  scope: "C:/AleFrontier/outputs/career_portfolios_20260831/제작상태_출처.txt",
  images: "C:/AleFrontier/outputs/career_portfolios_20260831/assets/",
  posting: "https://www.gamejob.co.kr/Recruit/GI_READ/View?GI_No=285234"
};

const assetPaths = {
  blockout: path.join(workspaceDir, "outputs/career_portfolios_20260831/assets/image2.jpeg"),
  environment: path.join(workspaceDir, "outputs/career_portfolios_20260831/assets/image3.jpeg"),
  combat: path.join(workspaceDir, "outputs/career_portfolios_20260831/assets/image4.jpeg"),
  terrain: path.join(workspaceDir, "outputs/career_portfolios_20260831/assets/image.png")
};

await fs.mkdir(buildDir, { recursive: true });
await fs.mkdir(renderDir, { recursive: true });
await fs.mkdir(path.dirname(finalPath), { recursive: true });

const { resolvePresentationFont, finalizePresentation } = await import(
  pathToFileURL(path.join(skillDir, "container_tools/artifact_tool_utils.mjs")).href
);
const availableFont = resolvePresentationFont({ fontFamily: FONT });
if (!availableFont) throw new Error("Selected Korean font is unavailable: " + FONT);

const imageData = {};
for (const [key, file] of Object.entries(assetPaths)) {
  const b = await fs.readFile(file);
  imageData[key] = {
    blob: b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength),
    contentType: file.toLowerCase().endsWith(".png") ? "image/png" : "image/jpeg"
  };
}

const pres = Presentation.create({ slideSize: { width: W, height: H } });
const pageAudit = [];

function addText(slide, name, value, x, y, w, h, size, color = C.body, bold = false, opts = {}) {
  const sh = slide.shapes.add({
    name,
    geometry: "textbox",
    position: { left: x, top: y, width: w, height: h },
    fill: "none",
    line: { fill: "none", width: 0 }
  });
  sh.text = value;
  sh.text.style = {
    typeface: FONT,
    fontSize: size,
    bold,
    color,
    verticalAlignment: "top",
    wrap: "square",
    autoFit: "none",
    alignment: opts.align || "left",
    insets: { left: 0, right: 0, top: 0, bottom: 0 }
  };
  pageAudit.at(-1).boxes.push({ name, x, y, w, h, value, size });
  return sh;
}

function addRect(slide, name, x, y, w, h, fill, radius = false) {
  const sh = slide.shapes.add({
    name,
    geometry: radius ? "roundRect" : "rect",
    position: { left: x, top: y, width: w, height: h },
    fill,
    line: { fill: "none", width: 0 }
  });
  pageAudit.at(-1).boxes.push({ name, x, y, w, h, value: "", size: 0, decorative: true });
  return sh;
}

function addImage(slide, key, x, y, w, h) {
  const img = imageData[key];
  slide.images.add({
    name: "evidence-" + key,
    blob: img.blob,
    contentType: img.contentType,
    alt: {
      blockout: "원본 환경 블록아웃 작업 이미지",
      environment: "원본 완성 환경 작업 이미지",
      combat: "원본 전투 공간 블록아웃 작업 이미지",
      terrain: "원본 지형과 경로 작업 이미지"
    }[key],
    fit: "contain",
    position: { left: x, top: y, width: w, height: h }
  });
  pageAudit.at(-1).boxes.push({ name: "evidence-" + key, x, y, w, h, value: "image", size: 0 });
}

function addSlide(tag, title, description = "") {
  const slide = pres.slides.add();
  slide.background.fill = C.bg;
  pageAudit.push({ boxes: [] });
  addText(slide, "section", tag.toUpperCase(), 76, 42, 1448, 28, 18, C.teal, true);
  addText(slide, "title", title, 76, 91, 1448, 82, 48, C.ink, true);
  if (description) addText(slide, "description", description, 78, 182, 1438, 52, 23, C.muted, false);
  return slide;
}

function addFooter(slide, page, dark = false) {
  const color = dark ? "#526675" : C.line;
  const textColor = dark ? "#9FB3C0" : C.muted;
  addRect(slide, "footer-rule", 76, 850, 1448, 1.5, color);
  addText(slide, "footer-label", "PUBG PC 유료화 기획 지원 포트폴리오  ·  경력과 제안 과제 구분", 76, 865, 1270, 24, 14, textColor);
  addText(slide, "page-number", String(page).padStart(2, "0") + " / 10", 1442, 862, 82, 28, 15, textColor, true, { align: "right" });
}

function setNotes(slide, text) {
  slide.speakerNotes.textFrame.setText(text);
}

// 1 — Cover
{
  const s = pres.slides.add();
  s.background.fill = C.white;
  pageAudit.push({ boxes: [] });
  addText(s, "target", "KRAFTON  /  PUBG PC  /  PREMIUM ECONOMY PLANNING", 76, 58, 640, 32, 17, C.teal, true);
  addText(s, "cover-title", "플레이 경험을\n설계와 검증으로\n이어 온 기획자", 76, 170, 650, 248, 62, C.ink, true);
  addText(s, "cover-subtitle", "모바일 MMORPG 레벨·콘텐츠 기획\n2021.03–2026.03  |  5년", 80, 470, 590, 98, 25, C.body);
  addText(s, "cover-context", "지원 직무  ·  유료화 기획자", 80, 665, 590, 39, 23, C.muted, true);
  addImage(s, "terrain", 716, 104, 808, 676);
  addText(s, "cover-credit", "경력 이미지  |  지형·경로 사례", 716, 795, 800, 30, 16, C.muted);
  addFooter(s, 1);
  setNotes(s, "Career facts are based on outputs/wanted_game_data_resume_20260926.md. The image is from outputs/career_portfolios_20260831/assets/image.png, previously identified as a terrain and path case image. Personal name, contact details, and personal links are intentionally omitted.");
}

// 2 — Profile
{
  const s = addSlide("경력 요약", "게임 콘텐츠 기획 5년", "공간·퀘스트·게임 데이터를 실제 플레이 진행과 연결했습니다.");
  addText(s, "career-role", "모바일 MMORPG  /  레벨·콘텐츠 기획", 80, 286, 980, 48, 31, C.ink, true);
  addText(s, "career-dates", "2021.03–2026.03", 80, 342, 980, 36, 22, C.muted);
  addRect(s, "experience-stat-surface", 1114, 275, 340, 270, C.ink, true);
  addText(s, "experience-stat", "5", 1150, 304, 255, 124, 104, C.white, true, { align: "center" });
  addText(s, "experience-unit", "YEARS IN GAME PLANNING", 1150, 439, 255, 36, 17, "#BFE7E2", true, { align: "center" });
  const rows = [
    ["공간", "필드·도시 공간·던전의 배치와 동선"],
    ["콘텐츠", "퀘스트 조건·NPC·대화·보상·종료 연결"],
    ["검수", "Unity 빌드에서 진입·진행·완료 흐름 확인"]
  ];
  rows.forEach((r, i) => {
    const y = 487 + i * 89;
    addText(s, "profile-label-" + i, r[0], 82, y, 180, 40, 22, C.teal, true);
    addText(s, "profile-detail-" + i, r[1], 280, y, 1115, 48, 24, C.body);
  });
  addFooter(s, 2);
  setNotes(s, "Source: outputs/wanted_game_data_resume_20260926.md. Employer name is omitted for privacy. Tenure is derived from the dates recorded in the source resume. Do not imply monetization or live economy ownership.");
}

// 3 — Working method
{
  const s = addSlide("업무 방식", "기획 내용을 구현 기준으로 정리합니다", "콘텐츠와 데이터가 실제 플레이 흐름에서 맞물리는지 확인해 왔습니다.");
  const steps = [
    ["01", "요구사항", "목적과 완료 조건 정리"],
    ["02", "설계·데이터", "공간·퀘스트·스폰 구조 구체화"],
    ["03", "협업 반영", "변경 범위와 구현 기준 공유"],
    ["04", "빌드 확인", "진입·진행·완료 결과 점검"]
  ];
  steps.forEach((item, i) => {
    const x = 82 + i * 374;
    addText(s, "step-num-" + i, item[0], x, 300, 340, 54, 36, C.teal, true);
    addText(s, "step-title-" + i, item[1], x, 373, 340, 48, 28, C.ink, true);
    addText(s, "step-description-" + i, item[2], x, 438, 318, 92, 21, C.body);
    if (i < steps.length - 1) addText(s, "step-arrow-" + i, "→", x + 319, 365, 44, 52, 29, C.muted, true, { align: "center" });
  });
  addRect(s, "method-note-surface", 82, 603, 1372, 111, C.pale, true);
  addText(s, "method-note", "이 흐름은 MMORPG 콘텐츠 기획 실무에서 해온 확인 방식입니다.\n게임 유료화 BM을 운영한 경험을 뜻하지는 않습니다.", 112, 626, 1310, 70, 21, C.body);
  addFooter(s, 3);
  setNotes(s, "Sources: outputs/wanted_game_data_resume_20260926.md; outputs/career_portfolios_20260831/제작상태_출처.txt. This workflow summarizes documented level/content planning and implementation review. It is not a claim of monetization operations.");
}

// 4 — Level design evidence
{
  const s = addSlide("실무 사례 01  /  공간", "던전 공간 구조와 이동 흐름", "블록아웃과 Unity 목업으로 공간 규모와 동선을 검토했습니다.");
  addImage(s, "blockout", 76, 274, 934, 493);
  addText(s, "case-scope-label", "담당 범위", 1060, 298, 420, 36, 19, C.teal, true);
  addText(s, "case-scope", "층·구역·세부 맵 기준\n던전 레벨의 콘셉트와 동선", 1060, 346, 444, 100, 25, C.ink, true);
  addText(s, "case-method-label", "확인 방식", 1060, 485, 420, 36, 19, C.teal, true);
  addText(s, "case-method", "FBX 블록아웃과 Unity 목업에서\n공간 규모와 이동 흐름을 점검", 1060, 532, 444, 96, 23, C.body);
  addText(s, "case-evidence", "환경 블록아웃 원본 이미지", 1060, 696, 444, 35, 16, C.muted);
  addFooter(s, 4);
  setNotes(s, "Source: outputs/wanted_game_data_resume_20260926.md for dungeon planning, FBX blockout, and Unity mockup; image: outputs/career_portfolios_20260831/assets/image2.jpeg, previously labeled as environment blockout. This image is not described as a PUBG map and is not paired with another image as a before/after comparison. No unverified count or performance result is claimed.");
}

// 5 — Quest structure
{
  const s = addSlide("실무 사례 02  /  퀘스트", "퀘스트 조건에서 완료까지 연결", "노드와 실제 진행이 한 흐름으로 이어지는지 확인했습니다.");
  const stages = [
    ["조건", "시작 가능 상태\n전제 조건"],
    ["진행", "NPC·대화 키\n목표·행동"],
    ["결과", "보상·종료 노드\n후속 진행"]
  ];
  stages.forEach((item, i) => {
    const x = 112 + i * 480;
    addText(s, "quest-index-" + i, "0" + (i + 1), x, 310, 390, 55, 37, C.teal, true);
    addText(s, "quest-stage-" + i, item[0], x, 383, 390, 52, 30, C.ink, true);
    addText(s, "quest-details-" + i, item[1], x, 456, 385, 84, 23, C.body);
    if (i < stages.length - 1) addText(s, "quest-arrow-" + i, "→", x + 396, 384, 62, 52, 31, C.muted, true, { align: "center" });
  });
  addRect(s, "quest-summary-surface", 112, 616, 1376, 104, C.white, true);
  addText(s, "quest-summary", "퀘스트 조건·NPC·대화·보상·종료 노드를 연결하고, 수락부터 완료까지 빌드에서 확인", 144, 646, 1310, 52, 22, C.body);
  addFooter(s, 5);
  setNotes(s, "Source: outputs/wanted_game_data_resume_20260926.md; outputs/career_portfolios_20260831/제작상태_출처.txt. The diagram is a simplified summary of documented quest planning and validation work, not a reproduction of an internal tool screen or a specific confidential quest.");
}

// 6 — Runtime review
{
  const s = addSlide("실무 사례 03  /  구현 검수", "구현된 환경에서 접근 흐름을 다시 봅니다", "문서와 실제 빌드가 일치하는지 플레이 진행 관점에서 확인했습니다.");
  addText(s, "review-entry-label", "진입", 86, 305, 178, 38, 20, C.teal, true);
  addText(s, "review-entry", "포털·스폰과\n시작 위치", 86, 355, 440, 82, 25, C.ink, true);
  addText(s, "review-progress-label", "진행", 86, 475, 178, 38, 20, C.teal, true);
  addText(s, "review-progress", "NPC 대화와\n퀘스트 상태 변화", 86, 525, 440, 82, 25, C.ink, true);
  addText(s, "review-completion-label", "완료", 86, 643, 178, 38, 20, C.teal, true);
  addText(s, "review-completion", "보상·종료 처리와\n후속 동선", 86, 693, 440, 82, 25, C.ink, true);
  addImage(s, "environment", 590, 286, 914, 444);
  addText(s, "environment-caption", "구현 환경 사례 이미지  ·  블록아웃 이미지와 동일 장소 비교 아님", 590, 748, 914, 40, 16, C.muted);
  addFooter(s, 6);
  setNotes(s, "Source: outputs/career_portfolios_20260831/제작상태_출처.txt for the original image identification and limits; image: outputs/career_portfolios_20260831/assets/image3.jpeg. It is a separate completed environment image, not confirmed to be the same place as slide 4. Resume source: outputs/wanted_game_data_resume_20260926.md.");
}

// 7 — PUBG experience
{
  const s = addSlide("PUBG 이용 경험", "은신처와 제작소를 이용했습니다", "확인된 이용 경험을 바탕으로 프리미엄 콘텐츠를 관찰할 질문을 세웁니다.");
  addRect(s, "hideout-surface", 88, 293, 560, 173, C.dark, true);
  addText(s, "hideout-name", "은신처", 122, 323, 500, 52, 34, C.white, true);
  addText(s, "hideout-label", "직접 이용한 콘텐츠", 122, 394, 500, 34, 18, "#BFE7E2");
  addRect(s, "workshop-surface", 688, 293, 560, 173, C.ink, true);
  addText(s, "workshop-name", "제작소", 722, 323, 500, 52, 34, C.white, true);
  addText(s, "workshop-label", "직접 이용한 콘텐츠", 722, 394, 500, 34, 18, "#BFE7E2");
  addText(s, "observation-heading", "이용 경험에서 확인할 질문", 90, 535, 650, 40, 23, C.teal, true);
  addText(s, "observation-questions", "콘텐츠의 가치가 어떻게 전달되는가?\n보상과 재화 사용은 이해하기 쉬운가?\n과금·무과금 이용자 모두 어떤 가치를 얻는가?", 90, 594, 920, 135, 24, C.body);
  addText(s, "experience-limit", "구매 경험과 이용 빈도는 확인되지 않아 분석 근거로 쓰지 않았습니다.", 90, 742, 1120, 30, 16, C.muted);
  addFooter(s, 7);
  setNotes(s, "Source: user statement in the current conversation: has used PUBG Hideout and Workshop only. No purchase, preference, frequency, or outcome is inferred.");
}

// 8 — Hypothetical design exercise
{
  const s = addSlide("제안 과제  /  가설·미실행", "비경쟁형 프리미엄 콘텐츠 설계안", "가상 사례: 외형 수집 경험에 유료 선택을 더하되 경쟁 성능에는 영향을 주지 않습니다.");
  addText(s, "proposal-label", "제안 방향", 86, 281, 240, 38, 20, C.teal, true);
  addText(s, "proposal-title", "테마형 외형 컬렉션", 86, 330, 668, 48, 31, C.ink, true);
  addText(s, "proposal-copy", "플레이 참여로 기본 컬렉션을 진행하고,\n원하는 이용자에게 꾸미기 선택지를 제공합니다.", 86, 405, 650, 88, 22, C.body);
  addText(s, "free-route-label", "플레이 경로", 822, 284, 280, 38, 19, C.teal, true);
  addText(s, "free-route", "주간 목표 참여\n기본 외형 보상\n진행 상황 명확히 안내", 822, 338, 320, 156, 22, C.ink);
  addText(s, "paid-route-label", "선택형 프리미엄", 1190, 284, 330, 38, 19, C.gold, true);
  addText(s, "paid-route", "추가 외형 구성\n수집 완성 선택지\n가격·구성 사전 공개", 1190, 338, 330, 156, 22, C.ink);
  addRect(s, "guardrail-surface", 820, 555, 700, 139, C.pale, true);
  addText(s, "guardrail-title", "설계 가드레일", 852, 578, 260, 36, 19, C.teal, true);
  addText(s, "guardrail-copy", "전투 성능 비개입  ·  보상 조건 명확  ·  무료 참여 가치 유지", 852, 626, 635, 44, 20, C.body);
  addText(s, "hypothesis-disclaimer", "공고를 바탕으로 만든 신규 제안 연습이며 실제 PUBG 기획안·출시안이 아닙니다.", 86, 735, 1420, 36, 16, C.muted);
  addFooter(s, 8);
  setNotes(s, "Hypothetical design exercise created for this application, not actual PUBG product direction, internal information, or released content. Grounding: the public job posting describes non-Pay-to-Win premium content and sustainable game economy planning. Posting: " + sources.posting);
}

// 9 — Analysis plan
{
  const s = addSlide("제안 과제  /  분석·검증 계획", "성과와 이용자 경험을 함께 측정합니다", "지표 정의와 판단 기준을 출시 전에 정하고, 그룹별 결과를 나눠 봅니다.");
  const blocks = [
    ["유입·참여", "노출 대비 상세 진입\n참여·완료율"],
    ["구매", "참여 대비 전환\n구매자당 매출"],
    ["경제", "재화 유입·사용·잔액\n기존 상품 구매 변화"],
    ["경험", "무료 보상 수령\n진행 지속·이탈 변화"]
  ];
  blocks.forEach((b, i) => {
    const x = 84 + i * 374;
    addText(s, "metric-category-" + i, b[0], x, 298, 330, 40, 22, C.teal, true);
    addText(s, "metric-detail-" + i, b[1], x, 359, 330, 98, 22, C.ink);
    if (i < blocks.length - 1) addText(s, "metric-divider-" + i, "/", x + 333, 351, 28, 42, 25, C.line, true, { align: "center" });
  });
  addRect(s, "analysis-method-surface", 84, 523, 1405, 145, C.white, true);
  addText(s, "analysis-method-title", "비교 방식", 116, 551, 210, 35, 18, C.teal, true);
  addText(s, "analysis-method-copy", "가능하면 대상 적격 이용자 중 홀드아웃과 비교합니다.\n무작위 비교가 어렵다면 유사 기간·콘텐츠와 비교하고 인과 효과를 단정하지 않습니다.", 335, 545, 1090, 78, 20, C.body);
  addText(s, "analysis-groups", "세부 그룹 예시  ·  신규 이용자  /  기존 구매 경험자  /  비구매 이용자", 85, 711, 1375, 32, 18, C.ink, true);
  addText(s, "analysis-disclaimer", "분석 설계 예시이며 실제 PUBG 데이터를 분석하거나 실험을 실행한 결과가 아닙니다.", 85, 765, 1375, 30, 16, C.muted);
  addFooter(s, 9);
  setNotes(s, "Hypothetical analysis plan, not a result. The public job posting asks for data-based evaluation, player segments, promotion and cannibalization analysis, and sustainable currency flows. Posting: " + sources.posting + " No actual PUBG service data was provided or analyzed. Metrics and experiment feasibility would be confirmed with the live service team.");
}

// 10 — Close
{
  const s = pres.slides.add();
  s.background.fill = C.ink;
  pageAudit.push({ boxes: [] });
  addText(s, "closing-tag", "ROLE FIT  /  EXPERIENCE BOUNDARIES", 78, 55, 1440, 30, 17, "#73C9C0", true);
  addText(s, "closing-title", "기획 경험은 구체적으로,\nBM 경험의 경계는 분명하게", 78, 120, 1435, 130, 48, C.white, true);
  const cols = [
    ["입증된 경험", "MMORPG 레벨·콘텐츠 기획\n퀘스트·공간 데이터 확인\nUnity 빌드 검수"],
    ["직무와 연결", "콘텐츠 구조화\n플레이 흐름 분석\n측정 기준을 먼저 정하는 접근"],
    ["경험의 경계", "유료화 BM 실무 경험 없음\n게임 경제 운영 경험 없음\n제안 사례는 가설·미실행"]
  ];
  cols.forEach((c, i) => {
    const x = 82 + i * 487;
    addText(s, "closing-label-" + i, c[0], x, 332, 430, 40, 22, i === 2 ? "#E2B557" : "#73C9C0", true);
    addText(s, "closing-copy-" + i, c[1], x, 397, 443, 136, 22, C.white);
  });
  addRect(s, "closing-callout-surface", 82, 603, 1402, 125, "#193C51", true);
  addText(s, "closing-callout", "실무에서 쌓은 설계·검수 습관을 바탕으로\n프리미엄 콘텐츠와 게임 경제 분석 역량을 확장하겠습니다.", 116, 629, 1334, 74, 26, C.white, true);
  addFooter(s, 10, true);
  setNotes(s, "Role requirements are paraphrased from the public GameJob posting: " + sources.posting + ". Experience statements use outputs/wanted_game_data_resume_20260926.md and the original portfolio source notes. BM and game-economy professional experience are explicitly not claimed.");
}

// Check authored text boxes are within the canvas before export.
for (let i = 0; i < pageAudit.length; i++) {
  for (const b of pageAudit[i].boxes) {
    if (b.x < 0 || b.y < 0 || b.x + b.w > W + 1 || b.y + b.h > H + 1) {
      throw new Error("Out-of-canvas element on slide " + (i + 1) + ": " + b.name);
    }
  }
}

const candidatePath = path.join(buildDir, "candidate.pptx");
await (await PresentationFile.exportPptx(pres)).save(candidatePath);
for (let i = 0; i < pres.slides.items.length; i++) {
  const slide = pres.slides.items[i];
  const png = await pres.export({ slide, format: "png", scale: 1 });
  await fs.writeFile(path.join(renderDir, "slide-" + String(i + 1).padStart(2, "0") + ".png"), new Uint8Array(await png.arrayBuffer()));
  const layout = await slide.export({ format: "layout" });
  await fs.writeFile(path.join(renderDir, "slide-" + String(i + 1).padStart(2, "0") + ".layout.json"), await layout.text());
}

const result = await finalizePresentation({
  explicitTotalSlideCount: 10,
  requiredNativeTableOwnerSlides: [],
  requiredNativeChartOwnerSlides: [],
  workspaceDir,
  candidatePath,
  finalPath,
  pythonExecutable: "C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe",
  integrityValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_package_integrity.py"),
  layoutValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_layout_geometry.py"),
  layoutArgs: ["--expected-slide-size-emu", "15240000,8572500", "--validate-heading-fit"],
  fontPolicy: { basis: "design", families: [FONT] },
  verifyArtifactToolImport: true,
  receiptPath: path.join(buildDir, "validation-v2.json")
});

// Import the delivered PPTX and render it again so previews correspond to the final file.
const finalDeck = await PresentationFile.importPptx(await FileBlob.load(finalPath));
for (let i = 0; i < finalDeck.slides.items.length; i++) {
  const slide = finalDeck.slides.items[i];
  const png = await finalDeck.export({ slide, format: "png", scale: 1 });
  await fs.writeFile(path.join(renderDir, "final-slide-" + String(i + 1).padStart(2, "0") + ".png"), new Uint8Array(await png.arrayBuffer()));
}

console.log(JSON.stringify({ finalPath, slideCount: finalDeck.slides.items.length, font: FONT, validation: result }, null, 2));
