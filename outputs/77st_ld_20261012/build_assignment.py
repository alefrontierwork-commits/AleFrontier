"""77ST. Games 레벨 디자이너 과제: 던전 레벨 디자인 제안 (PPTX). 모든 수치는 [제안] 시작값."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch, Wedge
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = Path(__file__).parent
IMG = HERE / "img"
OUT = HERE / "안성찬_던전레벨디자인제안_77ST.pptx"
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
INK, TEAL, ORG, GRY, BG = "#1d2a33", "#1e8c78", "#e0782d", "#8a959c", "#f4f6f7"


def save(f, name):
    f.savefig(IMG / name, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(f)


def fig_graph():
    f, ax = plt.subplots(figsize=(11, 4.3)); ax.axis("off"); ax.set_xlim(0, 11); ax.set_ylim(0, 4.3)
    nodes = {
        "R1": (0.9, 2.2, "R1 진입\nS · 안전", GRY), "R2": (2.7, 2.2, "R2 전투\nM · 적응", TEAL),
        "R3": (4.4, 2.2, "R3 분기\nS · 선택", INK), "R4a": (6.1, 3.3, "R4a 엘리트\nL · 위험", ORG),
        "R4b": (6.1, 1.1, "R4b 정비전투\nM · 안정", TEAL), "R5": (7.7, 2.2, "R5 보상·휴식\nS · 합류", GRY),
        "R6": (9.2, 2.2, "R6 웨이브전\nL · 압박", TEAL), "R7": (10.2, 3.5, "R7 보스 앞\nS", GRY),
        "R8": (10.2, 0.9, "R8 보스\nXL", ORG)}
    for k, (x, y, t, c) in nodes.items():
        ax.add_patch(Rectangle((x - .62, y - .42), 1.24, .84, fc=c, ec="none", zorder=3))
        ax.text(x, y, t, ha="center", va="center", color="white", fontsize=8.6, fontweight="bold", zorder=4)

    def arr(a, b):
        (x1, y1, *_), (x2, y2, *_) = nodes[a], nodes[b]
        ax.add_patch(FancyArrowPatch((x1 + .62, y1), (x2 - .62, y2), arrowstyle="-|>", mutation_scale=11,
                                     color=INK, lw=1.3, zorder=2, shrinkA=0, shrinkB=0))
    for a, b in [("R1", "R2"), ("R2", "R3"), ("R3", "R4a"), ("R3", "R4b"), ("R4a", "R5"), ("R4b", "R5"), ("R5", "R6")]:
        arr(a, b)
    ax.add_patch(FancyArrowPatch((9.5, 2.62), (9.85, 3.1), arrowstyle="-|>", mutation_scale=11, color=INK, lw=1.3))
    ax.add_patch(FancyArrowPatch((10.2, 3.05), (10.2, 1.35), arrowstyle="-|>", mutation_scale=11, color=INK, lw=1.3))
    ax.add_patch(Rectangle((2.1, 0.3), 1.2, .7, fc="white", ec=GRY, ls="--", lw=1.2, zorder=3))
    ax.text(2.7, .65, "비밀방 (선택)\nS · 보상", ha="center", va="center", fontsize=8, color=GRY, zorder=4)
    ax.plot([2.7, 2.7], [1.0, 1.78], color=GRY, ls="--", lw=1.2)
    ax.text(6.9, 3.3, "위험 경로", color=ORG, fontsize=9, fontweight="bold")
    ax.text(6.9, 1.1, "안정 경로", color=TEAL, fontsize=9, fontweight="bold")
    ax.text(.1, 4.15, "S 12m · M 20m · L 30m · XL 40m 정방 기준 [제안] / 비밀방은 R2 안의 상호작용으로 열림", fontsize=8.2, color=INK)
    save(f, "graph.png")


def fig_pace():
    x = ["R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
    combat = [1, 5, 1, 8, 0, 9, 1, 10]; tens = [2, 5, 4, 8, 2, 8, 6, 10]; rew = [0, 3, 6, 8, 9, 4, 5, 10]
    f, ax = plt.subplots(figsize=(7.6, 3.9))
    ax.plot(x, combat, "-o", color=TEAL, lw=2.2, label="전투 밀도")
    ax.plot(x, tens, "-s", color=ORG, lw=2.2, label="긴장도")
    ax.plot(x, rew, "--^", color=INK, lw=1.8, label="보상 기대")
    ax.axvspan(3.5, 4.5, color=GRY, alpha=.15); ax.text(4, 11.2, "휴식", ha="center", fontsize=9, color=GRY)
    ax.set_ylim(-.5, 12); ax.set_ylabel("상대 강도 (0~10, 설계 의도)")
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=3, frameon=False, fontsize=9)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    save(f, "pace.png")


def fig_arena():
    f, ax = plt.subplots(figsize=(6.6, 6.6)); ax.set_xlim(-8, 22); ax.set_ylim(-3, 23); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 20, 20, fc="#e9eef0", ec=INK, lw=3))
    for (x, y, w, h) in [(8, -.3, 4, .6), (8, 19.7, 4, .6), (-.3, 8, .6, 4), (19.7, 8, .6, 4)]:
        ax.add_patch(Rectangle((x, y), w, h, fc="white", ec="none", zorder=5))
    for x, y in [(5, 5), (13, 5), (5, 13), (13, 13)]: ax.add_patch(Rectangle((x, y), 2.4, 1.0, fc=TEAL, ec="none", zorder=3))
    ax.add_patch(Rectangle((9, 9), 2, 2, fc=INK, ec="none", zorder=3))
    ax.add_patch(Circle((16.5, 16.5), 1.6, fc=ORG, alpha=.35, ec=ORG, ls="--", zorder=2))
    ax.text(16.5, 16.5, "증기\n분출", ha="center", va="center", fontsize=8, color=INK, zorder=4)
    cm = {"A": "#c0392b", "B": "#8e44ad", "C": "#2c7fb8"}
    for g, pts in {"A": [(5.2, 16.8), (4.2, 14.2)], "B": [(17, 3)], "C": [(10, 18)]}.items():
        for x, y in pts:
            ax.add_patch(Circle((x, y), .65, fc=cm[g], ec="white", zorder=6))
            ax.text(x, y, g, ha="center", va="center", color="white", fontsize=8, fontweight="bold", zorder=7)
    ax.add_patch(Wedge((10, 0.2), 18, 62, 118, fc=GRY, alpha=.18, ec="none", zorder=1))
    ax.add_patch(Circle((10, 1.4), .8, fc="white", ec=INK, lw=2, zorder=8))
    ax.text(10, -1.3, "진입 (플레이어)", ha="center", fontsize=9, fontweight="bold")
    ax.text(-7.5, -2.7, "정사각 20m [제안] · 청록 낮은 엄폐 1.1m · 검정 높은 엄폐 2.0m · 회색 부채꼴 = 진입 시야", fontsize=7.4, color=GRY)
    kw = dict(fontsize=8.2, arrowprops=dict(arrowstyle="-", color=INK), zorder=9)
    ax.annotate("① 정면 C는 높은 엄폐에 가려지고\nB는 시야 밖 (진입 직후 A만 노출)", (9.0, 10.2), (-7.5, 9.0), **kw)
    ax.annotate("② 낮은 엄폐 4개는\n대각 이동용 회피 거점", (5.0, 5.5), (-7.5, 3.4), **kw)
    ax.annotate("③ 위험 요소는 C 스폰 쪽\n측면에 배치 (밀어내기 유도)", (16.3, 18.0), (11.5, 21.4), **kw)
    save(f, "arena.png")


def fig_fork():
    f, ax = plt.subplots(figsize=(7.2, 4.6)); ax.set_xlim(0, 14); ax.set_ylim(-.8, 9); ax.axis("off")
    ax.add_patch(Rectangle((3.5, 0.5), 7, 5, fc="#e9eef0", ec=INK, lw=3))
    ax.add_patch(Rectangle((6.2, .35), 1.6, .3, fc="white", zorder=5)); ax.text(7, -.1, "진입", ha="center", fontsize=9)
    ax.add_patch(Rectangle((3.35, 3.2), .3, 1.6, fc=ORG, zorder=5)); ax.add_patch(Rectangle((10.35, 3.2), .3, 1.6, fc=TEAL, zorder=5))
    ax.add_patch(Rectangle((.3, 3.0), 3.0, 2.0, fc="white", ec=ORG, lw=2))
    ax.text(1.8, 4.0, "A 위험 문\n붉은 마력 균열\n엘리트 실루엣 노출", ha="center", va="center", fontsize=8.4, color=ORG, fontweight="bold")
    ax.add_patch(Rectangle((10.7, 3.0), 3.0, 2.0, fc="white", ec=TEAL, lw=2))
    ax.text(12.2, 4.0, "B 안정 문\n청색 정비등\n상점 소음 노출", ha="center", va="center", fontsize=8.4, color=TEAL, fontweight="bold")
    ax.add_patch(Rectangle((6.2, 2.6), 1.6, 1.2, fc=INK)); ax.text(7, 3.2, "정보 단말", ha="center", va="center", color="white", fontsize=8.4)
    ax.text(7, 7.3, "각 문 너머 일부만 보이는 '유리창' 시야로 위험과 보상을 예고합니다.\n단말에서는 보상 종류만 공개하고 수치는 숨깁니다.", ha="center", fontsize=9, color=INK)
    ax.text(7, 6.1, "R3 분기룸 · 12m × 10m [제안]", ha="center", fontsize=9.5, fontweight="bold")
    save(f, "fork.png")


fig_graph(); fig_pace(); fig_arena(); fig_fork()


def crop(name):
    """UE 캡처의 검은 여백을 잘라 img/ue_<name>.png 로 저장하고 (경로, 가로/세로)를 돌려준다."""
    from PIL import Image
    im = Image.open(HERE / "ue_shots" / (name + ".png")).convert("RGB")
    box = im.point(lambda v: 255 if v > 24 else 0).convert("L").getbbox()
    m = 24
    box = (max(box[0] - m, 0), max(box[1] - m, 0), min(box[2] + m, im.width), min(box[3] + m, im.height))
    im = im.crop(box)
    out = IMG / ("ue_" + name + ".png")
    im.save(out)
    return out, im.width / im.height

prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
blank = prs.slide_layouts[6]
C = lambda h: RGBColor.from_string(h.lstrip("#"))


def tb(s, x, y, w, h, text, size=14, bold=False, color=INK, align=PP_ALIGN.LEFT):
    t = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = t.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(.04)
    for i, line in enumerate(text if isinstance(text, list) else [text]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align; p.space_after = Pt(6)
        r = p.add_run(); r.text = line; r.font.size = Pt(size); r.font.bold = bold; r.font.name = "Malgun Gothic"; r.font.color.rgb = C(color)
    return t


def slide(n, kicker, title):
    s = prs.slides.add_slide(blank)
    bar = s.shapes.add_shape(1, 0, 0, Inches(.18), prs.slide_height); bar.fill.solid(); bar.fill.fore_color.rgb = C(TEAL); bar.line.fill.background()
    tb(s, .6, .35, 9, .3, kicker, 11, True, TEAL)
    tb(s, .6, .65, 12.1, .9, title, 24, True)
    tb(s, 11.9, 7.0, 1.2, .3, str(n), 10, False, GRY, PP_ALIGN.RIGHT)
    return s


def table(s, x, y, rows, colw, size=11.5, rowh=.42):
    sh = s.shapes.add_table(len(rows), len(colw), Inches(x), Inches(y), Inches(sum(colw)), Inches(rowh * len(rows))); t = sh.table
    for j, cw in enumerate(colw): t.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        t.rows[i].height = Inches(rowh)
        for j, txt in enumerate(row):
            c = t.cell(i, j); c.text = ""; r = c.text_frame.paragraphs[0].add_run(); r.text = txt
            r.font.size = Pt(size); r.font.name = "Malgun Gothic"; r.font.bold = (i == 0 or j == 0)
            c.fill.solid(); c.fill.fore_color.rgb = C(TEAL if i == 0 else ("#ffffff" if i % 2 else BG))
            r.font.color.rgb = RGBColor(255, 255, 255) if i == 0 else C(INK)
            c.margin_left = c.margin_right = Inches(.08)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE


# 1 표지
s = prs.slides.add_slide(blank)
bg = s.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height); bg.fill.solid(); bg.fill.fore_color.rgb = C(INK); bg.line.fill.background()
tb(s, .9, 1.7, 11, .4, "77ST. GAMES  ·  신규프로젝트 레벨 디자이너 과제", 14, True, "#6fd3bf")
tb(s, .9, 2.3, 11.5, 1.8, ["공명 주조소", "던전 레벨 디자인 제안"], 40, True, "#ffffff")
tb(s, .9, 4.6, 11.5, 1.2, ["진입부터 보스 앞까지, 선택 한 번과 휴식 한 번으로 리듬을 만드는 8룸 구성",
                           "순서가 바뀌어도 읽히는 모듈러 구조"], 16, False, "#c9d4da")
tb(s, .9, 6.5, 11.8, .5, "안성찬  |  설계 제안서입니다. R2·R3는 UE 5.7 쿼터뷰 그레이박스로 구성했고(스폰·문 동작 미구현), 모든 수치는 테스트로 조정할 시작값입니다.", 11.5, False, "#8fa3ad")

# 2 전제
s = slide(2, "01  전제와 목표", "공고에 공개된 정보만 전제로 삼고, 나머지는 가정으로 표시했습니다")
table(s, .6, 1.8, [
    ["구분", "내용", "근거"],
    ["확정 전제", "과학과 마법이 공존하는 세계 · 액션 로그라이트 · 빠른 전투와 깊이 있는 성장", "공고 팀·프로젝트 소개"],
    ["확정 전제", "PC·콘솔 타깃 · UE5에서 블록아웃해 플레이 가능한 형태로 구현", "공고 업무 내용"],
    ["가정 (제안)", "한 런은 여러 구역으로 이어지고, 이 제안은 그중 한 구역(룸 8개)입니다", "정보 없음 · 임의 설정"],
    ["가정 (제안)", "쿼터뷰(고정 대각 시점, 클릭 이동)이고 대시 회피 길이는 4m로 둡니다", "정보 없음 · 임의 설정"],
    ["설계 목표", "① 긴장·휴식·보상의 리듬  ② 의미 있는 선택  ③ 반복해도 지루하지 않은 구성", "공고 레벨 설계 항목"],
], (1.8, 7.7, 2.6), 12, .62)
tb(s, .6, 5.9, 12.1, 1, ["공명 주조소: 마력을 기계로 정련하던 폐시설이며, 코어가 폭주해 장치가 적과 함정이 된 던전입니다.",
                         "세계관은 레벨 구조를 보여 주기 위한 배경이고 프로젝트 IP와 연결하지 않았습니다."], 12.5, False, GRY)

# 3 구조
s = slide(3, "02  전체 구조", "8개 룸의 선형 뼈대에 분기 한 번과 비밀방 하나를 얹었습니다")
s.shapes.add_picture(str(IMG / "graph.png"), Inches(1.2), Inches(1.65), width=Inches(10.4))
tb(s, .6, 6.2, 12.1, 1, ["·  R3에서 위험(R4a)과 안정(R4b)을 고르고, 두 길은 R5 휴식에서 다시 합쳐 제작 범위를 통제합니다.",
                         "·  룸은 크기(S·M·L·XL)로 표준화해 같은 구조를 다른 구성으로 다시 쓸 수 있게 했습니다."], 13)

# 4 페이싱
s = slide(4, "03  페이싱", "전투 밀도가 오르고 내리는 지점을 먼저 정하고 룸을 채웠습니다")
s.shapes.add_picture(str(IMG / "pace.png"), Inches(.6), Inches(1.7), width=Inches(7.6))
tb(s, 8.5, 1.9, 4.3, 4.8, ["R3과 R5는 전투를 비워 판단과 회복의 시간을 둡니다.",
                           "R4(엘리트)와 R6(웨이브)는 서로 다른 압박입니다. 엘리트는 단일 대상 집중, 웨이브는 다수 대응입니다.",
                           "R7은 전투 없이 보스 문과 아레나를 먼저 보여 줘 긴장을 쌓습니다.",
                           "곡선은 설계 의도이고, 테스트 결과로 R4와 R6의 높이를 조정합니다."], 13.5)

# 5 전투룸
s = slide(5, "04  전투룸 상세", "진입 시야를 가린 20m 아레나로 첫 2초의 판단을 만듭니다")
s.shapes.add_picture(str(IMG / "arena.png"), Inches(.5), Inches(1.5), height=Inches(5.5))
table(s, 6.7, 1.75, [["스폰", "시점", "역할"], ["A (2기)", "입장 직후", "진입 방향 압박"], ["B (1기)", "입장 후 3초", "높은 엄폐 뒤 우회 유도"],
                     ["C (1기)", "A 처치 후", "측면에서 위험 요소 쪽으로 몰기"]], (1.5, 1.9, 2.8), 12, .5)
tb(s, 6.7, 4.1, 6.1, 3, ["배치 규칙 [제안]", "·  진입 직후에는 A만 시야에 걸리게 하고, 보이지 않는 적은 소리와 바닥 표식으로 예고합니다.",
                         "·  엄폐 간 간격은 대시 4m의 1.5배 이상으로 두어 대시 후 위치를 선택하게 합니다.",
                         "·  안전지대가 없도록 모든 엄폐는 최소 두 방향에서 공격을 받습니다."], 12.5)

# 6 분기
s = slide(6, "05  선택 구간", "정보를 일부만 보여 줘서 보상과 위험을 저울질하게 합니다")
s.shapes.add_picture(str(IMG / "fork.png"), Inches(.5), Inches(1.7), width=Inches(7.3))
table(s, 8.1, 1.9, [["", "A 위험", "B 안정"], ["적", "엘리트 1 + 소형 4", "일반 6"], ["보상", "상위 등급 1 선택", "중간 등급 + 회복"],
                    ["특징", "R5까지 회복 없음", "상점 입장"]], (.9, 1.95, 1.85), 11.5, .55)
tb(s, 8.1, 4.5, 4.7, 2.4, ["의도: 어느 쪽이 정답이 아니라 취향이 갈리게 합니다.",
                           "목표 선택 비율 40~60%, 한쪽이 70%를 넘으면 보상·시야를 조정합니다. [제안]"], 12.5, False, GRY)

# 7 UE5 그레이박스 R2
s = slide(7, "06  UE5 그레이박스 (1/2)", "R2 전투룸을 UE 5.7 에디터에 20m 규격 그대로 세웠습니다")
top, r1 = crop("Camera_Top_R2"); iso, r2 = crop("Camera_Iso_R2")
h = 4.2
s.shapes.add_picture(str(top), Inches(.6), Inches(1.7), height=Inches(h))
x2 = .6 + h * r1 + .3
w2 = min(13.0 - x2, h * r2)
s.shapes.add_picture(str(iso), Inches(x2), Inches(1.7), width=Inches(w2))
tb(s, x2, 1.7 + w2 / r2 + .15, w2, 1.6,
   ["진입(흰 원)에서 A 스폰 2기만 가장자리에 걸리고, 정면 C는 중앙 높은 엄폐(검정)에 가려집니다.",
    "낮은 엄폐 4개(청록)·높은 엄폐 1개·증기 분출(주황)을 도면 좌표 그대로 배치했습니다."], 11.5)
tb(s, .6, 6.95, 10.5, .4, "UE 5.7 레벨 에디터에서 캡처. 기본 도형(Cube·Cylinder)만 쓴 그레이박스이며 라벨·색은 배치 확인용입니다.", 11, False, GRY)

# 8 UE5 그레이박스 R3
s = slide(8, "06  UE5 그레이박스 (2/2)", "R3 분기룸과 R2를 복도로 이어 선택 구간의 구조를 확인했습니다")
allv, r3 = crop("Camera_Top_All"); iso3, r4 = crop("Camera_Iso_R3")
h = 5.0
s.shapes.add_picture(str(allv), Inches(.6), Inches(1.6), height=Inches(h))
w = min(13.0 - (.6 + h * r3 + .3), 5.0 * r4)
s.shapes.add_picture(str(iso3), Inches(.6 + h * r3 + .3), Inches(1.6), width=Inches(w))
tb(s, .6 + h * r3 + .3, 1.6 + w / r4 + .15, w, 1.6,
   ["R2 북문에서 4m 폭 복도를 지나 R3 남문으로 진입합니다.", "A 위험 문(주황)과 B 안정 문(청록)은 서로 반대편이며, 문 너머 스텁에 엘리트 실루엣과 상점 카운터를 먼저 노출합니다."], 11.5)
tb(s, .6, 6.65, 12.2, .4, "UE 5.7 그레이박스, 액터 65개. 문 개폐·스폰·충돌 보행은 구현·검증하지 않았습니다.", 11, False, GRY)

# 9 쿼터뷰 플레이
s = slide(9, "07  쿼터뷰 플레이", "고정 쿼터뷰 시점으로 룸을 직접 걸어 볼 수 있게 했습니다")
q1, a1 = crop("Quarter_R2"); q2, a2 = crop("Quarter_R3")
w = 6.0
s.shapes.add_picture(str(q1), Inches(.6), Inches(1.7), width=Inches(w))
s.shapes.add_picture(str(q2), Inches(.6 + w + .3), Inches(1.7), width=Inches(w))
tb(s, .6, 1.7 + w / a1 + .15, 12.2, 1.8,
   ["카메라: 고정 쿼터뷰(피치 -55°, 요 45°, 암 길이 18m, FOV 55). 마우스로 회전하지 않고 클릭한 지점으로 이동합니다.",
    "구성: UE 탑다운 템플릿의 캐릭터·컨트롤러·게임 모드를 가져와 R2 진입점에 PlayerStart를 두고 내비 볼륨을 깔았습니다. 템플릿 블루프린트는 제가 만든 것이 아니라 엔진 제공본이며, 맵 구성과 카메라 조정만 제 작업입니다."], 12)
tb(s, .6, 6.95, 10.5, .4, "UE 5.7 에디터 캡처, 캐릭터는 엔진 기본 마네킹. 이동 구현과 클릭 이동의 실제 플레이 검증은 하지 않았습니다.", 11, False, GRY)

# 10 모듈
s = slide(10, "08  모듈러 키트", "같은 문 규격을 쓰는 룸 변형으로 반복 플레이를 만듭니다")
table(s, .6, 1.8, [["룸 크기", "규격 [제안]", "변형 수", "용도"], ["S", "12 × 12 m", "3", "진입·분기·휴식"], ["M", "20 × 20 m", "6", "일반 전투"],
                   ["L", "30 × 30 m", "4", "엘리트·웨이브"], ["XL", "40 × 40 m", "1", "보스"], ["복도", "폭 4 m", "2", "룸 연결"]],
      (1.2, 1.9, 1.4, 2.5), 12, .55)
tb(s, 7.9, 1.8, 4.9, 4.9, ["표준 규칙 [제안]", "·  그리드 100cm, 문 폭 4m·높이 3.5m, 소켓은 변 중앙 하나로 고정",
                           "·  변형은 엄폐 배치 3종과 스폰 세트 2종의 곱으로 만들어 같은 크기에서도 시야 구조가 달라지게 합니다.",
                           "·  장식 테마 3종(공정·용광로·관제)은 블록아웃 위에 얹어 아트가 교체합니다."], 12.5)
tb(s, .6, 5.5, 7.0, 1.2, "합계 16변형(S3·M6·L4·XL1·복도2)이 최소 제작 범위입니다. 8룸 구역을 이 조합으로 매번 다르게 구성합니다.", 12, False, GRY)

# 8 UE5
s = slide(11, "09  UE5 구현 계획", "그레이박스 다음 단계로 만들 요소와 데이터를 정의했습니다")
table(s, .6, 1.8, [["요소", "구현 방식", "설정값"], ["룸", "Level Instance", "룸 ID, 크기, 소켓"], ["스폰", "BP_SpawnPoint", "그룹, 지연, 웨이브"],
                   ["문", "BP_Door", "전투 종료 시 해제"], ["상호작용", "BP_Interact", "단말·제단·레버"], ["위험", "BP_Hazard", "주기, 피해, 예고"]],
      (1.4, 2.4, 2.8), 12, .52)
table(s, 7.5, 1.8, [["Room", "Wave", "Group", "Enemy", "Cnt", "Delay"], ["R2", "1", "A", "Grunt", "2", "0"], ["R2", "1", "B", "Shooter", "1", "3"],
                    ["R2", "2", "C", "Charger", "1", "0*"], ["R4a", "1", "E", "Elite", "1", "0"]], (.8, .8, .9, 1.2, .7, .9), 11, .5)
tb(s, 7.5, 4.45, 5.3, .5, "DT_Encounter 예시 (*A 처치 후)", 10.5, False, GRY)
tb(s, .6, 5.3, 12.2, 1.6, ["작업 순서: 회색 박스 블록아웃 → 스폰·문 배치 → 혼자 플레이 → 팀 플레이 테스트 → 아트 협업 전환.",
                           "현재 범위: R2·R3 지오메트리와 스폰·문 위치 마커까지 UE 5.7에 구성했습니다(배치 스크립트는 AI 도구 보조, 설계·좌표·규칙은 본인). 플레이어는 엔진 탑다운 템플릿의 클릭 이동 캐릭터를 그대로 썼고, BP_SpawnPoint·BP_Door 같은 블루프린트는 직접 만들지 않았습니다. 실무 UE5 블루프린트 경험도 없습니다. 거상M에서는 Unity·FBX로 같은 순서(블록아웃, 포털·스폰, 빌드 검증)를 반복했습니다."], 12.5)

# 9 검증
s = slide(12, "10  플레이 테스트와 이터레이션", "느낌 대신 같은 지표로 세 번 돌립니다")
table(s, .6, 1.8, [["지표", "목표 [제안]", "벗어날 때의 조치"], ["첫 2초 판단", "스폰 위치를 못 찾았다는 응답 20% 이하", "엄폐 높이·진입 각도 조정"],
                   ["룸 클리어 시간", "M 60~90초 · L 90~150초", "스폰 수·지연 조정"], ["피격·사망 위치", "한 곳에 40% 이상 몰리지 않기", "그 지점 엄폐 또는 위험 요소 이동"],
                   ["분기 선택 비율", "A:B 40~60%", "보상·시야 정보 조정"], ["길 잃음", "R1~R3에서 5초 이상 정지 0회", "조명·표식 보강"]],
      (2.3, 5.0, 4.8), 12.5, .6)
tb(s, .6, 5.7, 12.1, 1.2, ["3라운드: ① 회색 박스 혼자 ② 회색 박스 동료 5명 ③ 아트 반영 후 외부 3명",
                           "각 라운드 결과를 같은 표에 기록하고, 수정은 한 번에 하나만 바꿔 원인을 분리합니다."], 13)

# 10 한계
s = slide(13, "11  한계와 확인할 것", "이 제안에서 아직 정하지 않았거나 확인하지 못한 것")
tb(s, .6, 1.8, 12.1, 4.8, ["·  실제 프로젝트의 전투 규칙, 대시 거리, 적 종류, 카메라는 모릅니다. 입사 후 가장 먼저 확인하고 위 수치를 맞춥니다.",
                           "·  모든 수치는 시작값입니다. 플레이 테스트 없이 확정하지 않았습니다.",
                           "·  UE5에는 R2·R3 그레이박스와 쿼터뷰 카메라만 구성했고 이동(엔진 템플릿)·충돌·스폰·문 동작의 플레이 검증은 하지 않았습니다. 나머지 룸은 설계 단계입니다.",
                           "·  적 AI, 성장 보상, 아이템 구성은 레벨 구조 설명에 필요한 범위만 가정했습니다.",
                           "·  세계관과 이름(공명 주조소)은 설명용 임시안이며 프로젝트 IP와 무관합니다."], 15)
prs.save(OUT); print(OUT)
