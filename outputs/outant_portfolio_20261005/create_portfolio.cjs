// Project Outant 컨텐츠 기획 포트폴리오 빌드 스크립트 (pptxgenjs)
const path = require("path");
const mod = (n) => require(path.join("C:/AleFrontier/outputs/.build_krafton_portfolio_20260929/node_modules", n));
const pptxgen = mod("pptxgenjs");
const { applyTheme } = require("C:/Users/ahnse/AppData/Roaming/Claude/local-agent-mode-sessions/skills-plugin/ef7798ea-adc5-451b-872f-2d2248fd9ae6/0a1f1c7a-45e9-49ec-91d7-cc36d142ed61/skills/pptx/scripts/apply_theme.js");

const OUT = process.argv[2];
const AC = "C:/AleFrontier/outputs/openworld_lowpoly_20260928";
const PF = "C:/AleFrontier/outputs/industrial_powerplant_20260926/OutantLevelDemo/Saved/PowerFacilityCaptures";
const IMG = {
  overview: `${AC}/Previews/Overview.png`,
  core: `${AC}/Previews/RuinedWealthyCore.png`,
  map: `${AC}/territory_proposal/territory_map.png`,
  westSpire: `${AC}/territory_proposal/engine_views/WestSpire.png`,
  eastArm: `${AC}/territory_proposal/engine_views/EastArm.png`,
  westGate: `${AC}/territory_proposal/engine_views/WestGate.png`,
  power: `${PF}/Night/CAM_PF_Overview.png`,
};

const BG = "0E1620", PANEL = "16222F", PANEL2 = "1D2B3A", LINE = "2B3D4F";
const TEXT = "EAF0F4", MUTED = "9FB0BD";
const WEST = "6FBF8E", EAST = "4DB6D6", AMBER = "E0A95A", RED = "E5645A";

const THEME = {
  name: "Outant Night",
  headFontFace: "Malgun Gothic",
  bodyFontFace: "Malgun Gothic",
  colors: {
    dk1: BG, lt1: TEXT, dk2: PANEL, lt2: MUTED,
    accent1: WEST, accent2: EAST, accent3: AMBER, accent4: RED, accent5: PANEL2, accent6: MUTED,
    hlink: EAST, folHlink: MUTED,
  },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.title = "Project Outant 컨텐츠 기획 포트폴리오";
pres.author = "안성찬";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };

pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: BG },
  objects: [
    { text: { text: "Project Outant 컨텐츠 기획  |  안성찬", options: { x: 0.6, y: 7.02, w: 6, h: 0.3, fontSize: 10, color: MUTED, margin: 0 } } },
  ],
  slideNumber: { x: 12.1, y: 7.02, w: 0.65, h: 0.3, fontSize: 10, color: MUTED, align: "right" },
});
pres.defineSlideMaster({ title: "COVER", background: { color: BG } });

const RR = pres.ShapeType.roundRect;
const RECT = pres.ShapeType.rect;

function T(s, text, o) { s.addText(text, Object.assign({ isTextBox: true, margin: 0, color: TEXT, fontSize: 14, valign: "top" }, o)); }
function card(s, x, y, w, h, fill = PANEL, line = LINE, name) {
  s.addShape(RR, { x, y, w, h, fill: { color: fill }, line: { color: line, width: 0.75 }, rectRadius: 0.08, objectName: name });
}
function chip(s, text, color, x = 10.3, w = 2.45) {
  s.addShape(RR, { x, y: 0.55, w, h: 0.38, fill: { color: BG }, line: { color, width: 1 }, rectRadius: 0.19 });
  T(s, text, { x, y: 0.55, w, h: 0.38, fontSize: 12, bold: true, color, align: "center", valign: "middle" });
}
function newSlide(title, chipText, chipColor) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  T(s, title, { x: 0.6, y: 0.42, w: 9.5, h: 0.75, fontSize: 30, bold: true, valign: "middle" });
  if (chipText) chip(s, chipText, chipColor || AMBER);
  return s;
}
function img(s, p, x, y, w, h) { s.addImage({ path: p, x, y, w, h, sizing: { type: "cover", w, h } }); }
function bullets(items, o = {}) {
  return items.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: i < items.length - 1, paraSpaceAfter: o.gap ?? 6 } }));
}

// ---------- 1. 표지 ----------
{
  const s = pres.addSlide({ masterName: "COVER" });
  T(s, "NX3GAMES  ·  PROJECT OUTANT  ·  컨텐츠 기획", { x: 0.7, y: 0.9, w: 6, h: 0.35, fontSize: 14, bold: true, color: AMBER });
  T(s, "무너진 세계에서\n두 기술이 맞서는\n오픈월드", { x: 0.7, y: 1.6, w: 5.7, h: 2.5, fontSize: 38, bold: true, valign: "top" });
  T(s, "세계관·성장·규칙을\n하나의 구조로 설계했습니다", { x: 0.7, y: 4.3, w: 5.5, h: 0.9, fontSize: 18, color: MUTED });
  T(s, "안성찬", { x: 0.7, y: 5.9, w: 3, h: 0.5, fontSize: 24, bold: true });
  T(s, "게임 기획 5년 (모바일 MMORPG)  ·  UE 5.7 개인 제작", { x: 0.7, y: 6.45, w: 5.8, h: 0.4, fontSize: 14, color: MUTED });
  img(s, IMG.overview, 6.7, 0.9, 6.1, 3.43);
  img(s, IMG.westSpire, 6.7, 4.5, 2.95, 1.85);
  img(s, IMG.eastArm, 9.85, 4.5, 2.95, 1.85);
  T(s, "UE 5.7 에디터 캡처 · Ash City 조감, 서쪽 생체 첨탑, 동쪽 거대 로봇 팔", { x: 6.7, y: 6.5, w: 6.1, h: 0.3, fontSize: 11, color: MUTED });
}

// ---------- 2. 읽는 법 ----------
{
  const s = newSlide("이 포트폴리오를 읽는 법");
  card(s, 0.6, 1.5, 5.5, 5.2);
  T(s, "표기 규칙", { x: 0.9, y: 1.7, w: 5, h: 0.4, fontSize: 18, bold: true });
  const rows = [
    ["구현", WEST, "UE 5.7에서 만들고 검증한 것"],
    ["설계", AMBER, "규칙과 서사로만 존재하는 것"],
    ["AI 보조", EAST, "지오메트리 생성·UE Python 자동화·문장 작성은 AI(Claude, Codex). 세계관·규칙·판정·채택은 본인"],
  ];
  let y = 2.3;
  rows.forEach(([k, c, d], i) => {
    const h = i === 2 ? 1.5 : 0.8;
    s.addShape(RR, { x: 0.9, y, w: 1.15, h: 0.36, fill: { color: BG }, line: { color: c, width: 1 }, rectRadius: 0.18 });
    T(s, k, { x: 0.9, y, w: 1.15, h: 0.36, fontSize: 12, bold: true, color: c, align: "center", valign: "middle" });
    T(s, d, { x: 2.2, y: y - 0.03, w: 3.7, h, fontSize: 14 });
    y += h + 0.2;
  });
  T(s, "실무 경력은 모바일 MMORPG(Unity) 레벨·퀘스트 5년이며, UE는 개인 제작입니다.", { x: 0.9, y: 5.55, w: 5, h: 0.9, fontSize: 14, color: MUTED });

  T(s, "공고 업무 ↔ 이 문서의 근거", { x: 6.5, y: 1.5, w: 6.2, h: 0.4, fontSize: 18, bold: true });
  const H = (t) => ({ text: t, options: { bold: true, color: AMBER, fill: { color: BG }, fontSize: 13 } });
  const C = (t, o = {}) => ({ text: t, options: Object.assign({ color: TEXT, fill: { color: PANEL }, fontSize: 13 }, o) });
  s.addTable([
    [H("공고 업무·요건"), H("근거"), H("쪽")],
    [C("내러티브 기반 플레이 설계"), C("서사 연대기, 보스 3종"), C("4·9")],
    [C("성장 기반 컨텐츠 설계"), C("두 진영 성장, 승리 규칙, AI"), C("4·5·7")],
    [C("컨텐츠 데이터 설계"), C("거점 생성 규칙, 행동 명세"), C("6·8·11")],
    [C("세계관 기획·스크립트"), C("서·동 세계관, 대사 샘플"), C("4·9")],
    [C("언리얼 엔진 경험"), C("UE 5.7 오픈월드, 발전시설"), C("3·8·11")],
    [C("액션 RPG 이해"), C("보스 분석에서 몬스터 설계"), C("10")],
    [C("직접 만들어 본 경험"), C("1인 제작 게임 규칙 검증"), C("12")],
  ], { x: 6.5, y: 2.0, w: 6.25, colW: [2.65, 2.7, 0.9], rowH: 0.56, border: { type: "solid", color: LINE, pt: 0.75 }, valign: "middle", margin: [0, 0.1, 0, 0.1] });
}

// ---------- 3. Ash City 개요 ----------
{
  const s = newSlide("Ash City: 무너진 세계의 오픈월드", "구현 · 공간 블록아웃", WEST);
  img(s, IMG.overview, 0.6, 1.5, 7.1, 4.0);
  T(s, "UE 5.7 에디터 캡처. 7개 구역을 한 레벨에 이어 붙였습니다 (구역 전환·로딩 화면 없음)", { x: 0.6, y: 5.6, w: 7.1, h: 0.5, fontSize: 12, color: MUTED });
  const stats = [["12 × 12 km", "단일 persistent 레벨"], ["31.5 km", "8자 순환 고속도로"], ["20 랜드마크", "7개 구역, 서·동 각 10곳"], ["13 / 13", "PIE 보행 검증 지점"]];
  stats.forEach(([a, b], i) => {
    const x = 8.05 + (i % 2) * 2.4, y = 1.5 + Math.floor(i / 2) * 1.55;
    card(s, x, y, 2.25, 1.4);
    T(s, a, { x: x + 0.15, y: y + 0.2, w: 1.95, h: 0.5, fontSize: 22, bold: true, color: WEST });
    T(s, b, { x: x + 0.15, y: y + 0.8, w: 1.95, h: 0.5, fontSize: 13, color: MUTED });
  });
  card(s, 8.05, 4.65, 4.65, 1.75, PANEL2);
  T(s, [
    { text: "구현: ", options: { bold: true, color: WEST } },
    { text: "공간 블록아웃, 충돌 경로 5,783건 + 신규 접근로 1,578건 검사 통과", options: { breakLine: true } },
    { text: "설계만: ", options: { bold: true, color: AMBER } },
    { text: "전투·AI·마법·탈것·온라인 (다음 쪽부터)" },
  ], { x: 8.25, y: 4.85, w: 4.3, h: 1.5, fontSize: 14, paraSpaceAfter: 8 });
  T(s, "블록아웃 지오메트리 생성과 UE Python 자동화는 AI(Codex), 구역·랜드마크 배치와 규칙은 본인이 정했습니다.", { x: 0.6, y: 6.2, w: 7.1, h: 0.6, fontSize: 12, color: MUTED });
}

// ---------- 4. 두 진영 ----------
{
  const s = newSlide("같은 폐허, 다른 두 기술", "구현 + 설계", AMBER);
  T(s, "극도로 발전한 기술, 파괴된 환경. 두 세력이 누구의 것도 아닌 중앙을 두고 맞섭니다.", { x: 0.6, y: 1.35, w: 12.1, h: 0.45, fontSize: 18, color: MUTED });
  const cols = [
    { x: 0.6, c: WEST, name: "서쪽 · 생체·유전공학 (재생 모드)", im: IMG.westSpire, rows: [["철학", "땅이 죽었다면 사람이 땅에 맞게 변한다"], ["성장", "변이·적응: 성장할수록 몸이 환경에 맞게 바뀐다"], ["공간", "철도·화차의 긴 시야, 배양 돔·뿌리 지대의 근거리 교전"]] },
    { x: 6.85, c: EAST, name: "동쪽 · 로봇·사이버네틱스 (밀폐 모드)", im: IMG.eastArm, rows: [["철학", "땅을 포기하고 사람을 지킨다"], ["성장", "모듈 이식: 장치를 갈아 끼우며 성장한다"], ["공간", "굽은 통로·배관 하부로 시야를 끊고, 로봇 팔 조립장은 정면 방어"]] },
  ];
  cols.forEach((k) => {
    card(s, k.x, 1.95, 5.9, 4.1);
    img(s, k.im, k.x + 0.15, 2.1, 5.6, 1.55);
    T(s, k.name, { x: k.x + 0.2, y: 3.75, w: 5.5, h: 0.4, fontSize: 17, bold: true, color: k.c });
    let y = 4.25;
    k.rows.forEach(([a, b]) => {
      T(s, a, { x: k.x + 0.2, y, w: 0.7, h: 0.55, fontSize: 14, bold: true, color: k.c });
      T(s, b, { x: k.x + 0.95, y, w: 4.75, h: 0.55, fontSize: 14 });
      y += 0.6;
    });
  });
  card(s, 0.6, 6.2, 12.15, 0.65, PANEL2);
  T(s, "중앙 부촌 폐허 = 정화 코어. 쥔 쪽이 동력을 독점하고, 코어는 한 번에 한 모드만 낼 수 있습니다.", { x: 0.85, y: 6.2, w: 11.7, h: 0.65, fontSize: 15, bold: true, valign: "middle" });
}

// ---------- 5. 승리 규칙 ----------
{
  const s = newSlide("중앙을 차지하는 순서", "설계 · 규칙 확정", AMBER);
  const steps = [
    ["1", "시작", "중앙에서 시작,\n튜토리얼 후 진영 선택"],
    ["2", "거점 점령", "거점 점령으로 안전 구역 확보,\n적은 재탈환 가능"],
    ["3", "고속도로", "상대 외곽 거점을 전부 점령,\n하나 잃으면 중립"],
    ["4", "마지막 거점", "9곳 점령 후 마지막 거점은\n상대 보스 처치가 필요"],
    ["5", "중앙 획득", "중앙·고속도로 확보,\n상대 탈것·트램 박탈"],
    ["6", "기지 점령 = 승리", "다수 군대 → 중간 보스\n→ 최종 보스"],
  ];
  steps.forEach(([n, t, d], i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = 0.6 + col * 4.2, y = 1.5 + row * 1.95;
    const last = i === 5;
    card(s, x, y, 3.75, 1.65, last ? PANEL2 : PANEL, last ? AMBER : LINE);
    s.addShape(pres.ShapeType.ellipse, { x: x + 0.2, y: y + 0.2, w: 0.46, h: 0.46, fill: { color: last ? AMBER : EAST }, line: { color: BG, width: 0 } });
    T(s, n, { x: x + 0.2, y: y + 0.2, w: 0.46, h: 0.46, fontSize: 14, bold: true, color: BG, align: "center", valign: "middle" });
    T(s, t, { x: x + 0.8, y: y + 0.2, w: 2.8, h: 0.46, fontSize: 17, bold: true, valign: "middle" });
    T(s, d, { x: x + 0.2, y: y + 0.8, w: 3.4, h: 0.8, fontSize: 14, color: TEXT });
    if (col < 2) T(s, "▶", { x: x + 3.77, y: y + 0.55, w: 0.4, h: 0.5, fontSize: 18, color: MUTED, align: "center" });
  });
  card(s, 0.6, 5.55, 5.95, 1.3, PANEL, RED);
  T(s, [{ text: "빼앗긴 진영", options: { bold: true, color: RED, breakLine: true } }, { text: "탈것·트램을 완전히 잃고, 고속도로는 진입은\n가능하나 다수 적군이 공격하는 자살 구간" }], { x: 0.85, y: 5.7, w: 5.5, h: 1.05, fontSize: 14, paraSpaceAfter: 4 });
  card(s, 6.8, 5.55, 5.95, 1.3, PANEL, AMBER);
  T(s, [{ text: "패배 조건", options: { bold: true, color: AMBER, breakLine: true } }, { text: "AI도 같은 조건(내 거점 전부 + 기지)을\n먼저 달성하면 AI의 승리입니다" }], { x: 7.05, y: 5.7, w: 5.5, h: 1.05, fontSize: 14, paraSpaceAfter: 4 });
}

// ---------- 6. 거점 생성 ----------
{
  const s = newSlide("40개 스팟, 10개의 거점", "설계 · 생성 규칙", AMBER);
  const pick = { W: [2, 7, 11, 13, 18, 20, 26, 29, 33, 38], E: [0, 5, 9, 14, 17, 22, 25, 31, 35, 39] };
  const grid = (x0, y0, color, set, label) => {
    T(s, label, { x: x0, y: y0 - 0.45, w: 3.2, h: 0.35, fontSize: 15, bold: true, color });
    for (let i = 0; i < 40; i++) {
      const r = Math.floor(i / 8), c = i % 8;
      const on = set.includes(i);
      s.addShape(RR, { x: x0 + c * 0.37, y: y0 + r * 0.37, w: 0.31, h: 0.31, fill: { color: on ? color : PANEL2 }, line: { color: on ? color : LINE, width: 0.75 }, rectRadius: 0.04 });
    }
  };
  grid(0.7, 2.1, WEST, pick.W, "서쪽 40개 스팟");
  grid(4.0, 2.1, EAST, pick.E, "동쪽 40개 스팟");
  s.addShape(RR, { x: 0.7, y: 4.35, w: 0.3, h: 0.3, fill: { color: WEST }, line: { color: WEST, width: 0.75 }, rectRadius: 0.04 });
  T(s, "거점 10곳 (게임 생성마다 랜덤)", { x: 1.1, y: 4.35, w: 3, h: 0.3, fontSize: 13, valign: "middle" });
  s.addShape(RR, { x: 0.7, y: 4.85, w: 0.3, h: 0.3, fill: { color: PANEL2 }, line: { color: LINE, width: 0.75 }, rectRadius: 0.04 });
  T(s, "거점이 되지 않은 30곳 (일반 건물)", { x: 1.1, y: 4.85, w: 3.6, h: 0.3, fontSize: 13, valign: "middle" });
  T(s, "예시 배치입니다. 실제 생성 알고리즘은 아직 구현하지 않았습니다.", { x: 0.7, y: 5.5, w: 6.3, h: 0.5, fontSize: 12, color: MUTED });
  const blocks = [
    ["같은 크기, 다른 형태", "거점이 아닌 스팟에는 같은 크기의 일반 건물을 둡니다. 어떤 스팟이 뽑혀도 동선·시야·교전 구조가 달라지지 않습니다."],
    ["생성 제약 [제안]", "스팟마다 규모(소·중·대)와 위치(외곽·내부·후방) 태그를 두고, 외곽 거점 최소 수와 모든 거점의 도달 가능성을 만족하는 조합만 뽑습니다."],
    ["정찰이 의미를 갖는다 [제안]", "같은 크기라 겉모습으로 구분되지 않으므로, 은신·정찰로 확인한 거점만 지도에 표시합니다."],
  ];
  let y = 1.5;
  blocks.forEach(([a, b]) => {
    card(s, 7.4, y, 5.35, 1.65);
    T(s, a, { x: 7.65, y: y + 0.18, w: 4.9, h: 0.4, fontSize: 16, bold: true, color: AMBER });
    T(s, b, { x: 7.65, y: y + 0.65, w: 4.9, h: 0.95, fontSize: 14 });
    y += 1.8;
  });
}

// ---------- 7. AI·온라인 ----------
{
  const s = newSlide("AI도 승리를 노린다", "설계 · 수치 미정", AMBER);
  T(s, "플레이는 액션 어드벤처, 승리 규칙은 문명식입니다. AI가 지속적으로 전쟁하고 발전합니다.", { x: 0.6, y: 1.35, w: 12.1, h: 0.45, fontSize: 18, color: MUTED });
  const cards = [
    ["싱글", "AI와 플레이어가\n거점을 서로 뺏고 뺏깁니다.\n싱글에서도 쟁탈전의\n긴장을 줍니다.", WEST],
    ["온라인 PvE", "상대 진영은 AI입니다.", EAST],
    ["온라인 PvP", "상대 진영도 플레이어입니다.", EAST],
    ["인원 불균형", "1:3, 1:4도 허용하고\n소수 쪽을 다소 강하게\n보정합니다.\n보정 방식은 미정입니다.", AMBER],
  ];
  cards.forEach(([a, b, c], i) => {
    const x = 0.6 + (i % 2) * 3.55, y = 2.05 + Math.floor(i / 2) * 2.35;
    card(s, x, y, 3.4, 2.2);
    T(s, a, { x: x + 0.2, y: y + 0.2, w: 3, h: 0.4, fontSize: 17, bold: true, color: c });
    T(s, b, { x: x + 0.2, y: y + 0.75, w: 3.0, h: 1.35, fontSize: 15 });
  });
  card(s, 7.9, 2.05, 4.85, 4.55, PANEL2);
  T(s, "AI 진영의 진행 [제안]", { x: 8.15, y: 2.25, w: 4.4, h: 0.4, fontSize: 17, bold: true, color: AMBER });
  const loop = ["발전: 시간과 점령에 따라\n병력·기술 단계가 오름", "파견: 단계별로 거점 공격\n부대를 보냄", "점령·재탈환: 뺏고 뺏기며\n판세가 바뀜", "경고: 승리 직전 단계를\n플레이어에게 알림"];
  loop.forEach((t, i) => {
    const y = 2.85 + i * 0.85;
    s.addShape(pres.ShapeType.ellipse, { x: 8.15, y, w: 0.42, h: 0.42, fill: { color: AMBER }, line: { color: BG, width: 0 } });
    T(s, String(i + 1), { x: 8.15, y, w: 0.42, h: 0.42, fontSize: 13, bold: true, color: BG, align: "center", valign: "middle" });
    T(s, t, { x: 8.75, y: y - 0.05, w: 3.8, h: 0.75, fontSize: 14 });
  });
  T(s, "AI는 플레이 중에만 진행합니다.\n오프라인 누적은 없습니다.", { x: 8.15, y: 6.1, w: 4.4, h: 0.45, fontSize: 12, color: MUTED });
}

// ---------- 8. 레벨 구현·검증 ----------
{
  const s = newSlide("레벨 구현과 검증", "구현 + 검증", WEST);
  img(s, IMG.map, 0.6, 1.45, 5.35, 5.35);
  T(s, "20개 랜드마크 배치도. 이후 UE에 SITE 액터 20개와 접근로로 반영했습니다.", { x: 6.2, y: 1.45, w: 6.5, h: 0.5, fontSize: 12, color: MUTED });
  const H = (t) => ({ text: t, options: { bold: true, color: AMBER, fill: { color: BG }, fontSize: 13 } });
  const C = (t, o = {}) => ({ text: t, options: Object.assign({ color: TEXT, fill: { color: PANEL }, fontSize: 13 }, o) });
  T(s, "정면 대 우회 (설계 중심선)", { x: 6.2, y: 2.0, w: 6.5, h: 0.4, fontSize: 16, bold: true });
  s.addTable([
    [H("경로"), H("길이"), H("흐름")],
    [C("서 정면"), C("3.77 km"), C("초소 → 거목 관문 → 진입로 → 첨탑")],
    [C("서 우회"), C("6.77 km"), C("통행소 → 물류기지 → 조차장 → 배양 돔")],
    [C("동 정면"), C("3.72 km"), C("초소 → 기계 관문 → 진입로 → 로봇 팔")],
    [C("동 우회"), C("7.12 km"), C("거래소 → 격납기지 → 관리소 → 제어소")],
  ], { x: 6.2, y: 2.45, w: 6.55, colW: [1.1, 1.05, 4.4], rowH: 0.5, border: { type: "solid", color: LINE, pt: 0.75 }, valign: "middle", margin: [0, 0.1, 0, 0.1] });
  T(s, "우회로의 군소 세력은 상대적으로 약하지만, 최종 거점의 정규군까지 약하다고 가정하지 않았습니다.", { x: 6.2, y: 5.12, w: 6.5, h: 0.55, fontSize: 13, color: MUTED });
  card(s, 6.2, 5.7, 6.55, 1.1, PANEL2, WEST);
  T(s, [{ text: "검증  ", options: { bold: true, color: WEST } }, { text: "충돌 경로 5,783건·신규 접근로 1,578건·외곽 ray 468건 통과, 실제 PIE 보행 13/13 지점 접지 유지. 전체 월드 완주 검증은 아닙니다." }], { x: 6.4, y: 5.8, w: 6.2, h: 0.9, fontSize: 13, valign: "middle" });
}

// ---------- 9. 서사 ----------
{
  const s = newSlide("코어는 하나, 선택은 둘", "설계 · 서사 AI 보조", AMBER);
  const tl = [
    ["충돌", "소행성이 땅을 죽였고, 상류층 도시(중앙) 지하에 정화 코어가 남았다"],
    ["계획", "생물학·공학 두 책임자가 코어를 완성하려 했다"],
    ["분열", "코어는 한 번에 한 모드만:\n재생(땅을 되살림) 대\n밀폐(환경을 포기)"],
    ["현재", "서·동이 코어를 두고 맞서고, 황무지엔 잔해에서 진화한 변이체 잔향이 산다"],
  ];
  tl.forEach(([a, b], i) => {
    const y = 1.5 + i * 1.02;
    s.addShape(RR, { x: 0.6, y, w: 1.0, h: 0.42, fill: { color: BG }, line: { color: AMBER, width: 1 }, rectRadius: 0.21 });
    T(s, a, { x: 0.6, y, w: 1.0, h: 0.42, fontSize: 13, bold: true, color: AMBER, align: "center", valign: "middle" });
    T(s, b, { x: 1.8, y: y - 0.04, w: 4.3, h: 0.95, fontSize: 14 });
  });
  const H = (t, c = AMBER) => ({ text: t, options: { bold: true, color: c, fill: { color: BG }, fontSize: 13 } });
  const C = (t, o = {}) => ({ text: t, options: Object.assign({ color: TEXT, fill: { color: PANEL }, fontSize: 13 }, o) });
  s.addTable([
    [H("보스"), H("서쪽", WEST), H("동쪽", EAST)],
    [C("마지막 거점"), C("뿌리 지킴이"), C("방어 관제 로봇")],
    [C("기지 중간"), C("배양 돔 관리자"), C("격납고 사령 기체")],
    [C("최종"), C("최초의 거목"), C("관제 지능")],
  ], { x: 6.5, y: 1.5, w: 6.25, colW: [1.65, 2.3, 2.3], rowH: 0.52, border: { type: "solid", color: LINE, pt: 0.75 }, valign: "middle", margin: [0, 0.1, 0, 0.1] });
  card(s, 6.5, 3.8, 6.25, 1.85, PANEL2, AMBER);
  T(s, [{ text: "공동 기원 반전", options: { bold: true, color: AMBER, breakLine: true } }, { text: "최초의 거목은 생물학 책임자가 코어와 융합한 모습이고, 관제 지능은 공학 책임자의 의식 백업입니다. 두 최종 보스는 상대를 막기 위해 남은 같은 연구진입니다." }], { x: 6.7, y: 3.95, w: 5.85, h: 1.6, fontSize: 15, paraSpaceAfter: 6 });
  card(s, 0.6, 5.85, 5.95, 1.0, PANEL, WEST);
  T(s, [{ text: "최초의 거목", options: { bold: true, color: WEST, fontSize: 12, breakLine: true } }, { text: "…너도 선택하러 왔구나. 나도 한때 그렇게 말했다." }], { x: 0.85, y: 5.95, w: 5.5, h: 0.85, fontSize: 14, valign: "middle", paraSpaceAfter: 2 });
  card(s, 6.8, 5.85, 5.95, 1.0, PANEL, EAST);
  T(s, [{ text: "관제 지능", options: { bold: true, color: EAST, fontSize: 12, breakLine: true } }, { text: "분기 기록 복원 중. 마지막 결정권자 식별: 동료 1." }], { x: 7.05, y: 5.95, w: 5.5, h: 0.85, fontSize: 14, valign: "middle", paraSpaceAfter: 2 });
}

// ---------- 10. 액션 분석 ----------
{
  const s = newSlide("액션 분석에서 몬스터 설계로", "UE5 설계 명세", AMBER);
  T(s, "직접 플레이한 보스 전투를 0.1초 단위로 분석해 규칙 4개를 뽑고, 변이체 잔향에 적용했습니다.", { x: 0.6, y: 1.35, w: 12.1, h: 0.45, fontSize: 18, color: MUTED });
  card(s, 0.6, 1.95, 5.9, 2.35);
  T(s, "막기 불가 점프 공격: 아이콘부터 타격까지 0.9초", { x: 0.85, y: 2.1, w: 5.5, h: 0.4, fontSize: 15, bold: true });
  const X0 = 1.4, XW = 4.3;
  s.addShape(RECT, { x: X0, y: 3.0, w: XW, h: 0.14, fill: { color: LINE }, line: { color: LINE, width: 0 } });
  s.addShape(RECT, { x: X0, y: 3.0, w: XW / 3, h: 0.14, fill: { color: AMBER }, line: { color: AMBER, width: 0 } });
  s.addShape(RECT, { x: X0 + XW / 3, y: 3.0, w: XW * 2 / 3, h: 0.14, fill: { color: RED }, line: { color: RED, width: 0 } });
  [["0초", "회피 아이콘", X0], ["0.3초", "도약", X0 + XW / 3], ["0.9초", "타격", X0 + XW]].forEach(([a, b, x]) => {
    T(s, a, { x: x - 0.6, y: 3.25, w: 1.2, h: 0.3, fontSize: 13, bold: true, align: "center" });
    T(s, b, { x: x - 0.6, y: 3.55, w: 1.2, h: 0.3, fontSize: 12, color: MUTED, align: "center" });
  });
  T(s, "놓친 이유는 예고 길이가 아니라, 아이콘이 화면 폭의 약 1.3%로 작고 보스 몸과 겹친 크기·위치였습니다.", { x: 0.85, y: 2.5, w: 5.4, h: 0.45, fontSize: 12, color: MUTED });
  T(s, "→ 첫 보스라면 예고를 늘리기보다 아이콘의 크기와 위치를 키웁니다.", { x: 0.85, y: 3.95, w: 5.4, h: 0.3, fontSize: 12, bold: true, color: AMBER });
  const H = (t) => ({ text: t, options: { bold: true, color: AMBER, fill: { color: BG }, fontSize: 13 } });
  const C = (t, o = {}) => ({ text: t, options: Object.assign({ color: TEXT, fill: { color: PANEL }, fontSize: 12 }, o) });
  s.addTable([
    [H("뽑은 규칙"), H("잔향 적용")],
    [C("대응이 다르면 모습도 다르게"), C("막기 불가: 전신 붉은 발광,\n예고 0.6초 이상")],
    [C("공격마다 정답은 하나"), C("연타 = 막기, 범위 = 회피,\n파편 = 되받아치기")],
    [C("잘 싸우면 선택지가 늘어난다"), C("되받아치기 성공 → 그로기\n→ 큰 공격 기회")],
    [C("페이즈 전환은 겉모습으로"), C("HP 50% 각성: 몸이 떠오르고\n잔해가 궤도를 돈다")],
  ], { x: 6.8, y: 1.95, w: 5.95, colW: [2.65, 3.3], rowH: 0.62, border: { type: "solid", color: LINE, pt: 0.75 }, valign: "middle", margin: [0, 0.1, 0, 0.1] });
  ["6패턴", "판정 8개", "규칙 검사 통과", "30fps Notify 구간"].forEach((t, i) => {
    const x = 0.6 + (i % 2) * 3.0, y = 4.5 + Math.floor(i / 2) * 0.55;
    s.addShape(RR, { x, y, w: 2.9, h: 0.45, fill: { color: PANEL }, line: { color: EAST, width: 1 }, rectRadius: 0.22 });
    T(s, t, { x, y, w: 2.9, h: 0.45, fontSize: 13, bold: true, color: EAST, align: "center", valign: "middle" });
  });
  card(s, 6.8, 5.15, 5.95, 1.7, PANEL2);
  T(s, [
    { text: "규칙 검사 스크립트", options: { bold: true, color: AMBER, breakLine: true } },
    { text: "판정마다 예고 12프레임(막기 불가 18프레임) 이상, 마지막 판정 뒤 반격 기회 15프레임 이상인지 확인합니다. 예고 6프레임 기습 패턴을 넣으면 실패로 잡힙니다." },
  ], { x: 7.0, y: 5.25, w: 5.55, h: 1.5, fontSize: 13, paraSpaceAfter: 4, valign: "middle" });
  card(s, 0.6, 5.7, 5.9, 1.15);
  T(s, "잔향은 소행성 충돌 후 잔해 지대에서 염동력으로 진화한 변이체이며 Ash City 황무지 설정과 연결됩니다. UE5 공식 기능 기준의 설계 명세이고 실무 엔진은 Unity입니다.", { x: 0.8, y: 5.7, w: 5.5, h: 1.15, fontSize: 12, color: MUTED, valign: "middle" });
}

// ---------- 11. UE5 구현 ----------
{
  const s = newSlide("UE5 구현과 행동 명세", "구현(블록아웃) + 명세", WEST);
  img(s, IMG.power, 0.6, 1.5, 6.1, 3.43);
  T(s, "발전시설 6구역 중 1구역(외부). UE 5.7 에디터 캡처, 전투·진행은 미구현", { x: 0.6, y: 5.0, w: 6.1, h: 0.4, fontSize: 12, color: MUTED });
  T(s, "선형 목표 안의 분기와 재합류", { x: 7.0, y: 1.5, w: 5.7, h: 0.4, fontSize: 16, bold: true, color: WEST });
  T(s, "진입 → 첫 조우 → 상부·하부 분기 →\n중앙 → 목표. 깊이 들어갈수록 강한 적\n3종을 배치(6·4·2)하고, 검증용 더미 12개로\n이동 여유와 압박 위치를 검토했습니다.", { x: 7.0, y: 1.95, w: 5.7, h: 1.3, fontSize: 14 });
  T(s, "역할 구분", { x: 7.0, y: 3.4, w: 5.7, h: 0.35, fontSize: 14, bold: true, color: AMBER });
  T(s, "본인: 6구역 구성, 적 콘셉트, 배치, 검수\nAI(Codex): UE 에디터 Python으로\n모델 생성·배치·조명·렌더 자동화", { x: 7.0, y: 3.8, w: 5.7, h: 0.85, fontSize: 13, color: MUTED });
  card(s, 0.6, 5.5, 5.95, 1.4);
  T(s, [{ text: "추적형 (Unity 던전)", options: { bold: true, color: EAST, breakLine: true } }, { text: "대기 → 추적 → 복귀. 세 거리를 분리해\n경계 떨림을 막고, 복귀 중 재감지는 없음" }], { x: 0.8, y: 5.6, w: 5.55, h: 1.25, fontSize: 14, paraSpaceAfter: 3 });
  card(s, 6.8, 5.5, 5.95, 1.4);
  T(s, [{ text: "순찰형 (UE5 발전시설)", options: { bold: true, color: WEST, breakLine: true } }, { text: "대기 → 목표 탐색 → 이동 → 복귀.\n반경 +50 이탈 시 즉시 복귀,\n안전 지점은 최대 64회 탐색" }], { x: 7.0, y: 5.6, w: 5.55, h: 1.25, fontSize: 14, paraSpaceAfter: 3 });
  T(s, "같은 로직, 파라미터만으로 적의 역할을 나눕니다.", { x: 7.0, y: 4.75, w: 5.7, h: 0.5, fontSize: 14, bold: true, color: AMBER });
}

// ---------- 12. 실무와 검증 습관 ----------
{
  const s = newSlide("5년의 실무와 검증 습관", "실무 + 개인 제작", EAST);
  card(s, 0.6, 1.5, 5.9, 4.1);
  T(s, "모바일 MMORPG 실무 (Unity)", { x: 0.85, y: 1.65, w: 5.4, h: 0.4, fontSize: 17, bold: true, color: EAST });
  [["5년", "레벨 디자인·퀘스트 구현"], ["약 40개", "던전 (5개 지역 필드 포함)"], ["33개", "필드 배틀맵 스폰 수정"], ["404개", "스킬 분류 문서"]].forEach(([a, b], i) => {
    const x = 0.85 + (i % 2) * 2.75, y = 2.25 + Math.floor(i / 2) * 1.0;
    T(s, a, { x, y, w: 2.6, h: 0.45, fontSize: 22, bold: true, color: EAST });
    T(s, b, { x, y: y + 0.45, w: 2.6, h: 0.45, fontSize: 12, color: MUTED });
  });
  T(s, "퀘스트는 수락 → 진행 → 목표 → 완료 4단계로 나눠 문서·데이터 키·맵·스폰을 대조했습니다. 전투 공식 기획서는 검토·테이블 입력·구현 확인에 참여했고 설계는 팀 작업입니다.", { x: 0.85, y: 4.35, w: 5.4, h: 1.15, fontSize: 13 });
  card(s, 6.8, 1.5, 5.95, 4.1);
  T(s, "Dough to Journey (1인 제작, 시뮬레이션 측정)", { x: 7.05, y: 1.65, w: 5.5, h: 0.4, fontSize: 17, bold: true, color: AMBER });
  s.addChart(pres.charts.BAR, [{ name: "클리어율(%)", labels: ["안 부딪치는 것만", "가벼운 것만", "무조건 올림", "한 맛 집중", "전부 지나치기"], values: [76, 62, 60, 57, 6] }], {
    x: 6.95, y: 2.1, w: 5.65, h: 2.9, barDir: "bar", chartColors: [AMBER], catAxisOrientation: "maxMin",
    showValue: true, dataLabelColor: TEXT, dataLabelFontSize: 12, dataLabelFontFace: "+mn-lt", dataLabelPosition: "outEnd",
    catAxisLabelColor: TEXT, catAxisLabelFontSize: 12, catAxisLabelFontFace: "+mn-lt", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" },
    valAxisMaxVal: 100, valAxisMinVal: 0, showLegend: false,
  });
  T(s, "설계 결함 6건을 찾아 고친 뒤, 전략마다 240판으로 확인한 클리어율입니다. 실제 유저 지표가 아닙니다.", { x: 7.05, y: 5.0, w: 5.5, h: 0.55, fontSize: 12, color: MUTED });
  card(s, 0.6, 5.85, 12.15, 1.0, PANEL2, AMBER);
  T(s, "규칙을 정하고, 측정하고, 고칩니다.\n실무의 빌드 검수, 1인 제작의 시뮬레이션, Ash City의 충돌·보행 검증은 같은 습관입니다.", { x: 0.85, y: 5.85, w: 11.65, h: 1.0, fontSize: 15, bold: true, valign: "middle" });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
