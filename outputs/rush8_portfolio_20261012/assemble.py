import io
src = io.open("C:/AleFrontier/outputs/nc_portfolio_20261012/create_portfolio_nc.cjs", encoding="utf-8").read().split("\n")
L = lambda a, b: "\n".join(src[a-1:b]) + "\n"

head = L(1, 70)
head = (head.replace("Project Outant 컨텐츠 기획 포트폴리오", "러쉬에잇 에버플래닛 Junior MMORPG 기획자 포트폴리오")
  .replace("NC Open World Night", "Rush8 Night")
  .replace("NC Horizon Steel Frontiers 콘텐츠 디자이너 포트폴리오", "러쉬에잇 에버플래닛 Junior MMORPG 게임 기획자 포트폴리오")
  .replace("NC 콘텐츠 디자이너 지원  |  안성찬", "러쉬에잇 에버플래닛 게임 기획자 지원  |  안성찬")
  .replace('/notion_images";', '/notion_images";'))

cover = '''
// ---------- 1. 표지 ----------
{
  const s = pres.addSlide({ masterName: "COVER" });
  T(s, "RUSH8  ·  에버플래닛  ·  Junior MMORPG 게임 기획자", { x: 0.7, y: 0.9, w: 6, h: 0.35, fontSize: 14, bold: true, color: AMBER });
  T(s, "문서와 데이터,\n실제 플레이가\n일치하는지까지", { x: 0.7, y: 1.6, w: 5.7, h: 2.5, fontSize: 38, bold: true, valign: "top" });
  T(s, "모바일 MMORPG 5년,\n필드·퀘스트·성장 수치를\n끝까지 확인해 넘겼습니다", { x: 0.7, y: 4.3, w: 5.5, h: 1.2, fontSize: 18, color: MUTED });
  T(s, "안성찬", { x: 0.7, y: 5.9, w: 3, h: 0.5, fontSize: 24, bold: true });
  T(s, "게임 기획 5년 (모바일 MMORPG)  ·  개인 제작 포함", { x: 0.7, y: 6.45, w: 5.8, h: 0.4, fontSize: 14, color: MUTED });
  img(s, `${NI}/c_pf_overview.png`, 6.7, 0.9, 6.1, 3.43);
  img(s, `${NI}/c_bob_service.png`, 6.7, 4.5, 2.95, 1.85);
  img(s, IMG.overview, 9.85, 4.5, 2.95, 1.85);
  T(s, "UE 5.7 발전시설 블록아웃 · Bob's Steak House 영업 화면 · Ash City 조감", { x: 6.7, y: 6.5, w: 6.1, h: 0.3, fontSize: 11, color: MUTED });
}

// ---------- 2. 읽는 법 ----------
{
  const s = newSlide("이 포트폴리오를 읽는 법");
  card(s, 0.6, 1.5, 5.5, 5.2);
  T(s, "표기 규칙", { x: 0.9, y: 1.7, w: 5, h: 0.4, fontSize: 18, bold: true });
  const rows = [
    ["구현", WEST, "실제로 만들고 실행·검증한 것 (실무 데이터, 웹게임, UE 5.7 레벨)"],
    ["설계", AMBER, "규칙과 문서로만 존재하는 것. [제안]은 확정 전"],
    ["AI 보조", EAST, "지오메트리 생성·UE Python 자동화·문장 작성은 AI(Claude, Codex). 규칙·판정·채택은 본인"],
  ];
  let y = 2.3;
  rows.forEach(([k, c, d], i) => {
    const h = i === 2 ? 1.5 : 0.8;
    s.addShape(RR, { x: 0.9, y, w: 1.15, h: 0.36, fill: { color: BG }, line: { color: c, width: 1 }, rectRadius: 0.18 });
    T(s, k, { x: 0.9, y, w: 1.15, h: 0.36, fontSize: 12, bold: true, color: c, align: "center", valign: "middle" });
    T(s, d, { x: 2.2, y: y - 0.03, w: 3.7, h, fontSize: 14 });
    y += h + 0.2;
  });
  T(s, "실무 경력은 모바일 MMORPG(Unity) 레벨·퀘스트 5년입니다. UE는 개인 제작입니다.", { x: 0.9, y: 5.55, w: 5, h: 0.9, fontSize: 14, color: MUTED });

  T(s, "MMORPG 기획 업무 ↔ 이 문서의 근거", { x: 6.5, y: 1.5, w: 6.2, h: 0.4, fontSize: 18, bold: true });
  const H = (t) => ({ text: t, options: { bold: true, color: AMBER, fill: { color: BG }, fontSize: 13 } });
  const C = (t, o = {}) => ({ text: t, options: Object.assign({ color: TEXT, fill: { color: PANEL }, fontSize: 13 }, o) });
  s.addTable([
    [H("업무"), H("근거"), H("쪽")],
    [C("필드·던전·스폰 구성"), C("맵·스폰·포탈 연결, 배치"), C("3·5")],
    [C("퀘스트 데이터 연결"), C("퀘스트 4단계, 연결 키"), C("4")],
    [C("성장·재화 수치"), C("골드·재료 곡선, 도달 일수"), C("4")],
    [C("몬스터 행동·전투"), C("행동 명세, 보스 분석"), C("5·6")],
    [C("콘텐츠 루프 설계"), C("탐험·수집 루프"), C("7")],
    [C("검증·밸런스 확인"), C("시뮬레이션, 규칙 검사"), C("9")],
  ], { x: 6.5, y: 2.0, w: 6.25, colW: [2.65, 2.7, 0.9], rowH: 0.56, border: { type: "solid", color: LINE, pt: 0.75 }, valign: "middle", margin: [0, 0.1, 0, 0.1] });
  T(s, "공고에 담당업무가 적혀 있지 않아, 일반적인 MMORPG 기획 업무 기준으로 정리했습니다.", { x: 6.5, y: 6.1, w: 6.2, h: 0.6, fontSize: 12, color: MUTED });
}
'''

practical = L(121, 145)
dataslide = L(303, 329)
unit = L(415, 429)
action = L(382, 413)
loop = L(192, 212)
ash = L(147, 167)
ver = L(431, 449)
tail = L(451, 455)

proposal = '''
// ---------- 10. 적용 제안 ----------
{
  const s = newSlide("클래식 MMORPG 기획에서 할 수 있는 일", "제안 · 게임 정보 확인 전", AMBER);
  T(s, "에버플래닛의 세부 시스템은 공개 정보로 확인하지 못했습니다. 제 경험이 어디에 쓰이는지만 정리했습니다.", { x: 0.6, y: 1.35, w: 12.1, h: 0.45, fontSize: 16, color: MUTED });
  const cols = [
    ["필드·사냥터", WEST, "맵 기준·스폰 조건·포탈 연결을 문서와 데이터에서 함께 맞추고, 몬스터 수와 지역 조건으로 배치 우선순위를 정합니다 (3쪽)."],
    ["퀘스트·성장 수치", EAST, "퀘스트 키와 보상을 연결하고, 골드·재료 곡선의 도달 일수로 병목이 한쪽에 몰리는지 확인합니다 (4쪽)."],
    ["몬스터·스킬 자료", AMBER, "스킬 404개 분류 문서 경험으로 직업·스킬 자료를 정리하고, 몬스터 행동은 파라미터로 역할을 나눕니다 (3·5쪽)."],
  ];
  cols.forEach(([a, c, b], i) => {
    const x = 0.6 + i * 4.2;
    card(s, x, 1.95, 3.75, 2.9);
    s.addShape(RR, { x: x + 0.2, y: 2.15, w: 1.9, h: 0.4, fill: { color: BG }, line: { color: c, width: 1 }, rectRadius: 0.2 });
    T(s, a, { x: x + 0.2, y: 2.15, w: 1.9, h: 0.4, fontSize: 13, bold: true, color: c, align: "center", valign: "middle" });
    T(s, b, { x: x + 0.2, y: 2.8, w: 3.35, h: 2.0, fontSize: 14 });
  });
  card(s, 0.6, 5.1, 12.15, 1.7, PANEL2, AMBER);
  T(s, [
    { text: "입사 후 먼저 할 일 [제안]", options: { bold: true, color: AMBER, breakLine: true } },
    { text: "1. 기존 문서·데이터의 연결 키와 스폰 조건부터 읽고, 끊기는 곳을 목록으로 만듭니다.", options: { breakLine: true } },
    { text: "2. 맡은 콘텐츠는 문서·데이터·실제 플레이를 한 구간에서 대조한 뒤 넘깁니다.", options: { breakLine: true } },
    { text: "3. 모르는 규칙은 추측하지 않고 확인 후 기록합니다." },
  ], { x: 0.85, y: 5.2, w: 11.65, h: 1.5, fontSize: 14, paraSpaceAfter: 4, valign: "middle" });
}
'''

body = (cover + "\n" + practical + "\n" + dataslide + "\n" + unit + "\n" + action + "\n" + loop + "\n" + ash + "\n" + ver + "\n" + proposal + "\n" + tail)
body = (body
  .replace("오픈월드에 옮기면 [제안]", "MMORPG 필드에 옮기면 [제안]")
  .replace("지역별 행동·재료 차이로 풀고, 새 재료 발견을 다음 지역으로 가는 이유로 씁니다.", "지역별 몬스터·재료 차이로 풀고, 새 재료 발견을 다음 필드로 가는 이유로 씁니다.")
  .replace("(다음 쪽부터)", "(이 문서에서는 다루지 않음)")
  .replace("충돌 경로·접근로 검사와 PIE 보행 13지점 검증 (11쪽)", "충돌 경로·접근로 검사와 PIE 보행 13지점 검증 (8쪽)")
  .replace("Ash City 황무지 설정과 연결됩니다. ", "개인 제작 Ash City 설정에서 만든 몬스터입니다. ")
  .replace("Ash City: 무너진 세계의 오픈월드", "개인 제작: UE 5.7 필드 블록아웃")
  .replace("문서·데이터·실제 플레이 결과를 한 구간에서 대조 (3쪽)", "문서·데이터·실제 플레이 결과를 한 구간에서 대조 (3쪽)"))
io.open("create_portfolio_rush8.cjs", "w", encoding="utf-8").write(head + body)
