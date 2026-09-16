import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const root = path.dirname(fileURLToPath(import.meta.url));
const skillDir = "C:/Users/ahnse/.codex/plugins/cache/openai-primary-runtime/presentations/26.905.11957/skills/presentations";
const runtimePython = "C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe";
const buildDir = path.join(root, ".pptx-build");
const finalPath = path.join(root, "output", "Ahn_Seongchan_Data_Analyst_Application_Portfolio.pptx");
const { resolvePresentationFont, applyPresentationChartFont, finalizePresentation } = await import(pathToFileURL(path.join(skillDir, "container_tools/artifact_tool_utils.mjs")).href);
await fs.mkdir(buildDir, { recursive: true });
const font = resolvePresentationFont({ fontFamily: "Malgun Gothic" });
const pres = Presentation.create({ slideSize: { width: 1280, height: 720 } });
const W = 1280, H = 720;
const NAVY = "#0D2B50", TEAL = "#007C78", SKY = "#69B9E8", WHITE = "#FFFFFF", INK = "#132844", MUTED = "#62758A", PALE = "#F4F8FA", ORANGE = "#E58B35";

function box(slide, text, left, top, width, height, size, opts = {}) {
  const shape = slide.shapes.add({ geometry: "textbox", position: { left, top, width, height }, fill: "none", line: { fill: "none", width: 0 } });
  shape.text = text;
  shape.text.style = { typeface: font, fontSize: size, color: opts.color ?? INK, bold: opts.bold ?? false, autoFit: "shrinkText", ...(opts.align ? { align: opts.align } : {}) };
  return shape;
}
function rect(slide, left, top, width, height, fill, radius = false) {
  return slide.shapes.add({ geometry: radius ? "roundRect" : "rect", position: { left, top, width, height }, fill, line: { fill, width: 0 } });
}
function chrome(slide, label, n) {
  slide.background.fill = WHITE;
  rect(slide, 0, 0, W, 42, TEAL);
  box(slide, label, 72, 11, 420, 20, 12, { color: WHITE, bold: true });
  box(slide, `안성찬 | Data Analyst Application Portfolio`, 72, 690, 500, 16, 9, { color: MUTED });
  box(slide, `${n} / 9`, 1130, 690, 78, 16, 9, { color: MUTED, align: "right" });
}
function title(slide, text, sub) { box(slide, text, 72, 84, 1120, 58, 30, { bold: true }); if (sub) box(slide, sub, 72, 151, 1110, 46, 16, { color: MUTED }); }
function metric(slide, value, label, x) { rect(slide, x, 240, 290, 112, PALE, true); box(slide, value, x + 12, 258, 266, 38, 25, { bold: true, align: "center" }); box(slide, label, x + 12, 308, 266, 20, 12, { color: MUTED, align: "center" }); }
function note(slide, text) { slide.speakerNotes.textFrame.setText(text); }

const cover = pres.slides.add();
cover.background.fill = NAVY;
rect(cover, 72, 112, 96, 4, SKY); rect(cover, 1050, 40, 230, 230, TEAL, true); rect(cover, 975, 215, 72, 72, ORANGE, true);
box(cover, "데이터 분석가\n채용 지원 포트폴리오", 72, 170, 720, 140, 42, { color: WHITE, bold: true });
box(cover, "공개 데이터로 검증한 고객 행동 분석과 재구매 우선순위화", 72, 335, 700, 40, 18, { color: "#D4E8EE" });
box(cover, "안성찬", 72, 555, 320, 42, 27, { color: WHITE, bold: true }); box(cover, "Data Analyst | SQL · Python · Product & CRM Analytics", 72, 605, 760, 28, 17, { color: "#D4E8EE" });
box(cover, "모든 수치는 공개 데이터의 오프라인 분석 결과이며 실제 기업 성과나 실험 결과를 주장하지 않습니다.", 72, 670, 900, 16, 9, { color: "#B7CBD7" });
note(cover, "Public-data portfolio case studies.");

const s2 = pres.slides.add(); chrome(s2, "OVERVIEW", 2); title(s2, "분석으로 의사결정을 구체화", "분석 결과, 의사결정의 범위, 다음 검증을 한 흐름으로 제시합니다.");
metric(s2, "2", "public-data case studies", 72); metric(s2, "397,884", "clean transaction lines", 395); metric(s2, "24,026", "clickstream sessions", 718);
box(s2, "포트폴리오의 질문", 72, 400, 500, 32, 20, { color: TEAL, bold: true });
box(s2, "고객 재구매 우선순위화\nCRM 검토 자원이 제한될 때 누구를 먼저 볼 것인가?\n\n세션 탐색 행동 분석\n사용자는 상품을 얼마나 깊게 탐색하는가?", 72, 445, 680, 145, 17, {});
box(s2, "작성 원칙\n공개 원천과 재현 경로를 명시합니다.\n오프라인 예측 성능과 실제 캠페인 효과를 구분합니다.\n실제 기업 고객·매출·실험 결과를 주장하지 않습니다.", 795, 400, 390, 150, 15, { color: INK });

const s3 = pres.slides.add(); chrome(s3, "CASE 1 · CRM ANALYTICS", 3); title(s3, "고객 재구매 우선순위화", "CRM 검토 자원이 제한돼 있을 때 어떤 고객을 먼저 검토할 것인가?");
box(s3, "공개 원천", 72, 225, 180, 26, 18, { color: TEAL, bold: true }); box(s3, "UCI Online Retail. 취소 송장, Customer ID가 없는 행, 수량 또는 단가가 0 이하인 행을 제외했습니다.", 72, 260, 1040, 52, 16, {});
metric(s3, "397,884", "clean transaction lines", 72); metric(s3, "4,338", "unique customers", 395); metric(s3, "90 days", "prediction horizon", 718);
box(s3, "검증 설계", 72, 400, 220, 28, 19, { color: TEAL, bold: true }); box(s3, "분석 단위: Customer ID당 1행\n피처: 최근성, 주문 수, 구매 수량, 매출, 평균 주문금액, 상품 다양성, 이전 구매 이력\n평가: 과거 3개 시점으로 학습하고 2011-09-08 이후 90일을 최종 평가", 72, 445, 1050, 110, 16, {});
note(s3, "Source: UCI Online Retail, DOI 10.24432/C5BW33.");

const s4 = pres.slides.add(); chrome(s4, "CASE 1 · EVIDENCE", 4); title(s4, "동일 검토 용량에서 56명을 더 포착", "최종 평가 대상 3,357명 중 57.0%가 이후 90일 내 재구매했습니다.");
const chart1 = s4.charts.add("bar", { position: { left: 72, top: 245, width: 620, height: 285 }, categories: ["최근성 기준선", "로지스틱 회귀"], series: [{ name: "포착한 재구매 고객", values: [265, 321], fill: TEAL }], barOptions: { direction: "bar", grouping: "clustered" }, hasLegend: false, dataLabels: { showValue: true, position: "outEnd" } }); applyPresentationChartFont(chart1, { fontFamily: font });
box(s4, "오프라인 우선순위 성능", 745, 250, 360, 28, 19, { color: TEAL, bold: true });
box(s4, "최근성 기준선\nROC-AUC 0.687\nPrecision@Top 10% 78.9%\n\n로지스틱 회귀\nROC-AUC 0.735\nPrecision@Top 10% 95.5%", 745, 295, 360, 175, 16, {});
box(s4, "이 결과는 검토 순서를 정하는 오프라인 근거입니다. 캠페인이 재구매를 일으켰다는 증거는 아닙니다.", 72, 575, 1060, 45, 15, { color: MUTED });
note(s4, "Source: projects/customer-repurchase-analytics/outputs/summary.json. Chart is editable.");

const s5 = pres.slides.add(); chrome(s5, "CASE 1 · DECISION DESIGN", 5); title(s5, "CRM 검토 큐와 홀드아웃 실험", "점수는 자동 발송 규칙이 아니라 사람 검토를 돕는 입력으로 사용합니다.");
box(s5, "1  점수화\n구매 이력으로 고객 우선순위를 계산", 72, 235, 500, 60, 18, { color: TEAL, bold: true });
box(s5, "2  사람 검토\n최근 카테고리, 주문금액, 구매 주기와 운영 제약을 확인", 72, 325, 700, 60, 18, { color: TEAL, bold: true });
box(s5, "3  무작위 홀드아웃\n고점수 고객 안에서 처리군과 대조군을 무작위 배정", 72, 415, 700, 60, 18, { color: TEAL, bold: true });
box(s5, "4  다음 결정\n증분 재구매율, 공헌이익, 수신거부율을 근거로 확대, 수정 실험, 중단을 선택", 72, 505, 900, 60, 18, { color: ORANGE, bold: true });

const s6 = pres.slides.add(); chrome(s6, "CASE 2 · PRODUCT ANALYTICS", 6); title(s6, "세션 탐색 행동 분석", "사용자는 상품을 얼마나 깊게 탐색하며, 짧거나 긴 탐색 세션은 어떤 비중인가?");
box(s6, "UCI Clickstream Data for Online Shopping의 CC BY 4.0 공개 데이터를 사용했습니다. 세션 ID별 클릭 수와 최대 클릭 순서를 집계해 탐색 깊이를 정의했습니다.", 72, 225, 1040, 55, 16, {});
metric(s6, "165,474", "public click events", 72); metric(s6, "24,026", "sessions", 395); metric(s6, "6.89", "mean clicks per session", 718);
box(s6, "분석 범위", 72, 400, 240, 28, 19, { color: TEAL, bold: true }); box(s6, "구매, 매출, 실험군, 장기 사용자 식별자가 없어 이 사례는 기술 통계로만 해석합니다.", 72, 445, 980, 50, 16, {});
note(s6, "Source: UCI Clickstream Data for Online Shopping, CC BY 4.0.");

const s7 = pres.slides.add(); chrome(s7, "CASE 2 · EVIDENCE", 7); title(s7, "세션 탐색 깊이", "클릭 수의 분포를 제품 문제로 단정하지 않고, 추가 이벤트와 함께 해석합니다.");
const chart2 = s7.charts.add("bar", { position: { left: 72, top: 240, width: 650, height: 310 }, categories: ["1회", "2-3회", "4-6회", "7회 이상"], series: [{ name: "세션 수", values: [5042, 5940, 5032, 8012], fill: TEAL }], barOptions: { direction: "bar", grouping: "clustered" }, hasLegend: false, dataLabels: { showValue: true, position: "outEnd" } }); applyPresentationChartFont(chart2, { fontFamily: font });
box(s7, "첫 카테고리별 평균 클릭 수", 765, 255, 350, 28, 19, { color: TEAL, bold: true }); box(s7, "Trousers  7.91\nSale  7.21\nBlouses  5.99\nSkirts  5.85", 765, 305, 280, 140, 17, {});
box(s7, "카테고리별 차이는 인과 관계가 아닙니다. 유입 채널, 가격, 재고, 노출 수, 정렬, 필터 사용의 영향을 이 데이터만으로 분리할 수 없습니다.", 72, 575, 1080, 45, 15, { color: MUTED });
note(s7, "Source: checked-in clickstream case-study summary. Chart is editable.");

const s8 = pres.slides.add(); chrome(s8, "EXPERIMENT DESIGN", 8); title(s8, "관측에서 실험으로", "행동 지표는 출발점이며, 결과 지표와 가드레일을 갖춘 실험이 필요합니다.");
box(s8, "1회 탐색 세션 21.0%\n추가 데이터: 구매, 이탈, 검색어, 오류, 유입 채널\n성공 판단: 구매/장바구니 전환, 검색 재시도, 오류율", 72, 235, 1080, 85, 16, {});
box(s8, "카테고리별 탐색 깊이 차이\n추가 데이터: 노출 수, 가격, 재고, 정렬, 필터 사용\n성공 판단: 탐색 후 전환, 필터 사용률, 재방문", 72, 350, 1080, 85, 16, {});
box(s8, "7회 이상 세션 33.3%\n추가 데이터: 세션 종료 이유, 구매, 페이지 성능\n성공 판단: 전환, 체류, 반복 클릭, 오류율", 72, 465, 1080, 85, 16, {});
box(s8, "Primary metric은 변경이 해결하려는 결과를 직접 측정합니다. Guardrail은 고객 경험과 수익성의 악화를 막습니다.", 72, 590, 1060, 30, 15, { color: MUTED });

const s9 = pres.slides.add(); chrome(s9, "REPRODUCIBILITY & SOURCES", 9); title(s9, "재현성과 데이터 사용 원칙", "원천 데이터 행은 저장소에 포함하지 않고, 공개 원천과 분석 경로를 명시합니다.");
box(s9, "GitHub\ngithub.com/RaphaelAhn/data-portfolio\n\n고객 재구매 분석\nprojects/customer-repurchase-analytics\n\n세션 탐색 행동 분석\nprojects/clickstream-behavior-analysis", 72, 235, 520, 260, 17, {});
box(s9, "공개 원천\nOnline Retail, UCI Machine Learning Repository\nDOI: 10.24432/C5BW33\n\nClickstream Data for Online Shopping\nUCI Machine Learning Repository, CC BY 4.0", 655, 235, 520, 260, 17, {});
box(s9, "공개 데이터의 시간과 도메인이 현재 특정 기업을 대표하는지는 확인하지 않았습니다. 실제 온라인 실험, 운영 성과, 고객 영향은 검증하지 않았습니다.", 72, 555, 1080, 50, 15, { color: MUTED });

const candidatePath = path.join(buildDir, "candidate.pptx");
await (await PresentationFile.exportPptx(pres)).save(candidatePath);
const requirements = { explicitTotalSlideCount: 9, requiredNativeTableOwnerSlides: [], requiredNativeChartOwnerSlides: [4, 7], materializeLiteralChartWorkbooks: true };
await finalizePresentation({ ...requirements, workspaceDir: "C:/AleFrontier", candidatePath, finalPath, pythonExecutable: runtimePython, integrityValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_package_integrity.py"), layoutValidatorPath: path.join(skillDir, "container_tools/inspect_presentation_layout_geometry.py"), layoutArgs: ["--expected-slide-size-emu", "12192000,6858000", "--validate-bullet-geometry", "--validate-heading-fit"], fontPolicy: { basis: "design", families: [font] }, verifyArtifactToolImport: true, receiptPath: "C:/AleFrontier/.pptx-finalization/data-analyst-portfolio.validation.json" });
console.log(finalPath);
