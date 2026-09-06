import fs from "node:fs/promises";
import path from "node:path";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const OUT = "C:/Git_portfolio/deliverables/oliveyoung_application";
const QA = path.join(OUT, "qa_portfolio");
const FINAL = path.join(OUT, "안성찬_CJ올리브영_Data_Analytics_Engineer_포트폴리오.pptx");

const C = {
  white: "#FFFFFF",
  ink: "#111111",
  navy: "#16324F",
  blue: "#2E74B5",
  accent: "#6DCBF4",
  pale: "#EEF5F8",
  panel: "#F2F2F2",
  rule: "#B8BCC4",
  muted: "#5B6573",
  green: "#2E7D5B",
  amber: "#9A6700",
};

const FONT = "Malgun Gothic";
const W = 1280;
const H = 720;
const LEFT = 56;
const RIGHT = 1224;

function addText(slide, text, left, top, width, height, opts = {}) {
  const box = slide.shapes.add({
    geometry: "textbox",
    name: opts.name || `text-${left}-${top}`,
    position: { left, top, width, height },
    fill: "none",
    line: { style: "solid", fill: "none", width: 0 },
  });
  box.text = text;
  box.text.style = {
    fontSize: opts.fontSize ?? 18,
    typeface: FONT,
    color: opts.color ?? C.ink,
    bold: opts.bold ?? false,
    alignment: opts.align ?? "left",
    verticalAlignment: opts.valign ?? "top",
    autoFit: opts.autoFit ?? "shrinkText",
    insets: opts.insets ?? { top: 0, right: 0, bottom: 0, left: 0 },
  };
  return box;
}

function addRect(slide, left, top, width, height, fill = C.panel, name = "panel") {
  return slide.shapes.add({
    geometry: "rect",
    name,
    position: { left, top, width, height },
    fill,
    line: { style: "solid", fill: "none", width: 0 },
  });
}

function addRule(slide, left, top, width, color = C.rule, weight = 1) {
  return slide.shapes.add({
    geometry: "straightConnector1",
    name: `rule-${left}-${top}`,
    position: { left, top, width, height: 0.1 },
    fill: "none",
    line: { style: "solid", fill: color, width: weight },
  });
}

function addFooter(slide, n) {
  addText(slide, "안성찬 · Data Analytics Engineer Portfolio", LEFT, 672, 500, 18, { fontSize: 12, color: C.muted });
  addText(slide, String(n), 1170, 672, 54, 18, { fontSize: 12, color: C.muted, align: "right" });
}

function addSlideTitle(slide, title, n, kicker = "PORTFOLIO") {
  addText(slide, kicker, LEFT, 34, 250, 24, { fontSize: 16, color: C.blue, bold: true });
  addText(slide, title, LEFT, 74, 1168, 62, { fontSize: 40, color: C.navy, bold: true, autoFit: "none" });
  addRule(slide, LEFT, 148, 1168, C.rule, 1);
  addFooter(slide, n);
}

function addBulletList(slide, items, left, top, width, opts = {}) {
  const fontSize = opts.fontSize ?? 20;
  const gap = opts.gap ?? 64;
  items.forEach((item, i) => {
    addText(slide, "•", left, top + i * gap, 24, gap - 4, { fontSize, color: opts.bulletColor ?? C.blue, bold: true });
    addText(slide, item, left + 28, top + i * gap, width - 28, gap - 4, { fontSize, color: opts.color ?? C.ink });
  });
}

function note(slide, lines) {
  slide.speakerNotes.textFrame.setText(["[Sources]", ...lines]);
  slide.speakerNotes.setVisible(true);
}

async function writeBlob(filePath, blob) {
  await fs.writeFile(filePath, new Uint8Array(await blob.arrayBuffer()));
}

async function main() {
  await fs.mkdir(QA, { recursive: true });
  const deck = Presentation.create({ slideSize: { width: W, height: H } });

  // 1. Sparse cover, based on Codex Grid slide-01.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addText(s, "DATA ANALYTICS ENGINEER", LEFT, 48, 520, 30, { fontSize: 18, color: C.blue, bold: true });
    addText(s, "커머스 원천 데이터를\n신뢰 가능한 지표로", LEFT, 190, 1040, 210, { fontSize: 62, color: C.navy, bold: true, autoFit: "none" });
    addText(s, "CJ올리브영 지원 포트폴리오 · 안성찬", LEFT, 510, 680, 50, { fontSize: 26, color: C.ink });
    addText(s, "SQL · dbt · DuckDB · Data Quality", LEFT, 580, 680, 34, { fontSize: 18, color: C.muted });
    addText(s, "01", 1160, 650, 64, 22, { fontSize: 12, color: C.muted, align: "right" });
    note(s, [
      "User-supplied role posting: https://career.oliveyoung.com/ko/o/211262",
      "Portfolio repository: https://github.com/RaphaelAhn/data-portfolio",
    ]);
  }

  // 2. Evidence map, based on Codex Grid slide-03 table-evidence silhouette.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "직무 요구를 구현 증거로 연결했습니다", 2, "ROLE FIT");
    const rows = [
      ["복잡한 SQL 변환", "주문·결제·환불 통합 모델"],
      ["차원 모델링", "주문 fact와 고객·상품 dimension"],
      ["ETL/ELT 구조", "raw → staging → intermediate → mart"],
      ["데이터 품질", "47개 테스트와 금액·참조 무결성 대사"],
      ["운영 사고", "늦은 환불 반영과 멱등성 검증"],
    ];
    addText(s, "요구 역량", 74, 180, 330, 32, { fontSize: 19, color: C.muted, bold: true });
    addText(s, "확인 가능한 포트폴리오 증거", 430, 180, 720, 32, { fontSize: 19, color: C.muted, bold: true });
    addRule(s, 70, 220, 1110, C.ink, 1.5);
    rows.forEach((r, i) => {
      const y = 235 + i * 76;
      if (i % 2 === 0) addRect(s, 70, y - 6, 1110, 66, C.pale, `row-${i}`);
      addText(s, r[0], 88, y + 6, 300, 38, { fontSize: 19, bold: true, color: C.navy });
      addText(s, r[1], 430, y + 6, 720, 38, { fontSize: 19 });
      addRule(s, 70, y + 60, 1110, C.rule, 0.7);
    });
    note(s, [
      "Role mapping prepared from the user-supplied CJ Olive Young posting and the project implementation.",
      "Project: https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab",
    ]);
  }

  // 3. Paired problem/decision slide, based on Codex Grid slide-05.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "같은 주문도 기준이 다르면 매출이 달라집니다", 3, "PROBLEM");
    addRect(s, 56, 190, 540, 400, C.panel, "fragmented-sources");
    addText(s, "분리된 원천", 86, 224, 450, 40, { fontSize: 26, color: C.navy, bold: true });
    addBulletList(s, [
      "주문 상태와 결제 상태가 다름",
      "부분 환불과 지연 환불이 존재",
      "재고 이벤트에는 중복·순서 문제가 발생",
      "팀마다 포함·제외 조건이 달라질 수 있음",
    ], 90, 292, 450, { fontSize: 19, gap: 64 });
    addText(s, "→", 610, 340, 54, 72, { fontSize: 48, color: C.blue, bold: true, align: "center" });
    addText(s, "필요한 결정", 706, 224, 450, 40, { fontSize: 26, color: C.navy, bold: true });
    addBulletList(s, [
      "완료 주문과 결제의 판정 기준",
      "환불을 반영할 기준 날짜",
      "모델별 grain과 기본 키",
      "실패해야 하는 품질 테스트",
    ], 710, 292, 450, { fontSize: 19, gap: 64, bulletColor: C.green });
    note(s, ["Project problem statement: https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab"]);
  }

  // 4. Simple layered flow, based on Codex Grid process layouts.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "규칙의 위치를 계층으로 분리했습니다", 4, "DATA FLOW");
    const layers = [
      { y: 180, h: 90, fill: "#E9F5FB", label: "RAW / SEEDS", body: "orders · order_items · payments · refunds · products · customers · inventory_events" },
      { y: 292, h: 90, fill: "#DDF0F8", label: "STAGING", body: "타입·상태 표준화 · 최신 레코드 선택 · 이벤트 중복 제거" },
      { y: 404, h: 90, fill: "#CFE9F4", label: "INTERMEDIATE", body: "주문 금액 · 결제/환불 대사 · 일별 재고 변동" },
      { y: 516, h: 90, fill: "#BFE0EE", label: "MARTS", body: "fact / dimension · 일별 커머스 KPI · 재고 건전성" },
    ];
    layers.forEach((l, i) => {
      addRect(s, 100, l.y, 1080, l.h, l.fill, `layer-${i}`);
      addText(s, l.label, 130, l.y + 25, 240, 34, { fontSize: 23, color: C.navy, bold: true });
      addText(s, l.body, 390, l.y + 25, 740, 38, { fontSize: 18, color: C.ink });
    });
    note(s, ["Model layers: https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab/models"]);
  }

  // 5. Four-point grid, based on Codex Grid slide-13.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "모델마다 한 행의 의미를 먼저 고정했습니다", 5, "DIMENSIONAL MODEL");
    const items = [
      ["fct_orders", "주문 1건", "결제·환불·순매출을 주문 단위로 결합"],
      ["fct_order_items", "주문상품 1건", "상품·카테고리별 수량과 금액 분석"],
      ["fct_inventory_daily", "상품×이동일", "일별 이동량과 누적 기말 재고"],
      ["daily KPI / inventory", "일자 또는 상품", "표준 지표와 현재 품절 상태 제공"],
    ];
    items.forEach((it, i) => {
      const col = i % 2;
      const row = Math.floor(i / 2);
      const x = 70 + col * 585;
      const y = 190 + row * 210;
      addRule(s, x, y, 525, i === 0 ? C.blue : C.rule, i === 0 ? 4 : 1);
      addText(s, it[0], x, y + 22, 500, 38, { fontSize: 24, color: C.navy, bold: true });
      addText(s, `Grain  ${it[1]}`, x, y + 77, 500, 28, { fontSize: 17, color: C.blue, bold: true });
      addText(s, it[2], x, y + 120, 500, 55, { fontSize: 18 });
    });
    note(s, ["Model grains and purposes: https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab"]);
  }

  // 6. Three-example timeline, based on Codex Grid slide-17.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "세 가지 실패 시나리오를 코드로 검증했습니다", 6, "EXAMPLES");
    addRule(s, 100, 340, 1060, C.ink, 1.5);
    const examples = [
      ["01", "주문–결제–환불", "부분 환불까지 대사해\n순매출을 계산"],
      ["02", "늦게 도착한 환불", "과거 주문일 지표를 재계산하고\n재실행 결과를 비교"],
      ["03", "재고 이벤트", "중복을 제거하고 누적 재고와\n품절 상태를 판정"],
    ];
    examples.forEach((e, i) => {
      const x = 100 + i * 380;
      s.shapes.add({ geometry: "ellipse", name: `node-${i}`, position: { left: x, top: 332, width: 18, height: 18 }, fill: i === 1 ? C.blue : C.ink, line: { style: "solid", fill: "none", width: 0 } });
      addText(s, e[0], x, 280, 56, 28, { fontSize: 18, color: C.blue, bold: true });
      addText(s, e[1], x, 388, 300, 38, { fontSize: 23, color: C.navy, bold: true });
      addText(s, e[2], x, 446, 310, 90, { fontSize: 18 });
    });
    note(s, [
      "Examples and metric behavior: https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab",
      "Detailed guide: https://github.com/RaphaelAhn/data-portfolio/blob/main/projects/commerce-analytics-engineering-lab/docs/TECHNICAL_GUIDE.md",
    ]);
  }

  // 7. Metric proof slide, based on Codex Grid slide-19.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "두 번 실행해도 결과는 같았습니다", 7, "VERIFICATION");
    addText(s, "dbt build를 연속 두 번 실행하고 핵심 마트의 행 수와 SHA-256 해시를 비교했습니다.", 56, 160, 1120, 54, { fontSize: 21 });
    const stats = [
      ["71 × 2", "두 번의 build에서\n모든 항목 통과"],
      ["47", "키·관계·상태·금액을\n검증한 데이터 테스트"],
      ["5 / 5", "핵심 마트의 행 수와\n해시가 동일"],
    ];
    stats.forEach((st, i) => {
      const x = 56 + i * 397;
      addRect(s, x, 280, 355, 290, i === 1 ? "#E5F3FA" : C.panel, `stat-panel-${i}`);
      addText(s, st[0], x + 26, 330, 300, 92, { fontSize: 48, color: i === 1 ? C.blue : C.navy, bold: true });
      addText(s, st[1], x + 26, 446, 300, 90, { fontSize: 19 });
    });
    note(s, [
      "Verification script: https://github.com/RaphaelAhn/data-portfolio/blob/main/projects/commerce-analytics-engineering-lab/scripts/verify_idempotency.py",
      "Project README records dbt 1.9.8, dbt-duckdb 1.9.6, 7 seeds, 17 models, and 47 data tests.",
    ]);
  }

  // 8. Career bridge, paired narrative based on Codex Grid slide-05.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addSlideTitle(s, "게임 기획의 구조화 경험을 데이터 품질 사고로 확장했습니다", 8, "CAREER BRIDGE");
    addText(s, "2021.03–2026.03", 70, 185, 300, 28, { fontSize: 18, color: C.blue, bold: true });
    addText(s, "게임 콘텐츠 기획·레벨 디자인", 70, 226, 480, 52, { fontSize: 27, color: C.navy, bold: true });
    addBulletList(s, [
      "사용자 흐름을 단계와 조건으로 분해",
      "기획·아트·개발의 요구사항 조율",
      "데이터·퀘스트 노드·Unity 결과 대조",
    ], 74, 315, 480, { fontSize: 19, gap: 70 });
    addText(s, "→", 600, 345, 70, 70, { fontSize: 50, color: C.blue, bold: true, align: "center" });
    addText(s, "Data Analytics Engineer", 720, 226, 470, 52, { fontSize: 27, color: C.navy, bold: true });
    addBulletList(s, [
      "grain·키·상태를 명시한 모델 계약",
      "정합성을 실패 조건으로 만든 테스트",
      "재처리 결과를 비교하는 멱등성 검증",
    ], 724, 315, 450, { fontSize: 19, gap: 70, bulletColor: C.green });
    note(s, ["Career facts were taken from the user's existing resume materials in the local workspace; confidential project names and internal metrics were excluded."]);
  }

  // 9. Closing synthesis, based on Codex Grid slide-26.
  {
    const s = deck.slides.add();
    s.background.fill = C.white;
    addText(s, "SCOPE", LEFT, 48, 180, 28, { fontSize: 18, color: C.blue, bold: true });
    addText(s, "구현한 것은 선명하게,\n구현하지 않은 것은 정확하게", LEFT, 182, 1060, 190, { fontSize: 54, color: C.navy, bold: true, autoFit: "none" });
    addText(s, "증명 범위", LEFT, 438, 180, 30, { fontSize: 20, color: C.green, bold: true });
    addText(s, "SQL 모델링 · 지표 정의 · 품질 테스트 · 재현 가능한 로컬 배치", 220, 438, 900, 34, { fontSize: 20 });
    addText(s, "제외 범위", LEFT, 494, 180, 30, { fontSize: 20, color: C.amber, bold: true });
    addText(s, "실제 올리브영 데이터 · 클라우드 규모 운영 · 실시간 파이프라인 · 매출 영향", 220, 494, 940, 34, { fontSize: 20 });
    addRule(s, LEFT, 564, 1168, C.rule, 1);
    addText(s, "github.com/RaphaelAhn/data-portfolio", LEFT, 595, 760, 38, { fontSize: 21, color: C.blue, bold: true });
    addText(s, "안성찬 · as_j560@naver.com", LEFT, 642, 760, 28, { fontSize: 16, color: C.muted });
    addText(s, "09", 1160, 650, 64, 22, { fontSize: 12, color: C.muted, align: "right" });
    note(s, [
      "Portfolio repository: https://github.com/RaphaelAhn/data-portfolio",
      "Scope statement: https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab",
    ]);
  }

  for (const [i, slide] of deck.slides.items.entries()) {
    const file = path.join(QA, `slide-${String(i + 1).padStart(2, "0")}.png`);
    await writeBlob(file, await deck.export({ slide, format: "png", scale: 1 }));
    const layout = await slide.export({ format: "layout" });
    await fs.writeFile(path.join(QA, `slide-${String(i + 1).padStart(2, "0")}.layout.json`), await layout.text());
  }
  await writeBlob(path.join(QA, "portfolio-montage.webp"), await deck.export({ format: "webp", montage: true, scale: 1 }));
  const pptx = await PresentationFile.exportPptx(deck);
  await pptx.save(FINAL);
  console.log(FINAL);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
