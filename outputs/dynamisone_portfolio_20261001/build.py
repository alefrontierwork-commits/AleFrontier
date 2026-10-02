"""Build a sanitized, editable draft for the Dynamis One application."""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "안성찬_포트폴리오_디나미스원_검토본.pptx"
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(19, 38, 58)
INK = RGBColor(38, 53, 68)
TEAL = RGBColor(0, 119, 128)
PALE = RGBColor(232, 245, 245)
LIGHT = RGBColor(246, 248, 249)
GRAY = RGBColor(104, 118, 130)
LINE = RGBColor(205, 215, 221)
WHITE = RGBColor(255, 255, 255)
AMBER = RGBColor(171, 102, 30)


def shape(slide, x, y, w, h, fill=WHITE, stroke=LINE, radius=False):
    typ = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(typ, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = fill
    s.line.color.rgb = stroke
    s.line.width = Pt(1)
    return s


def txt(slide, x, y, w, h, value, size=18, bold=False, color=INK,
        align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE):
    t = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = t.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(.02)
    tf.margin_right = Inches(.02)
    tf.margin_top = Inches(.01)
    tf.margin_bottom = Inches(.01)
    tf.vertical_anchor = valign
    for i, line in enumerate(value.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.space_after = Pt(4)
        for r in p.runs:
            r.font.name = "맑은 고딕"
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
    return t


def base(title, number, tag, source=""):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = WHITE
    shape(s, 0, 0, .13, 7.5, TEAL, TEAL)
    txt(s, .58, .30, 11.9, .34, tag, 11, True, TEAL)
    txt(s, .58, .72, 11.95, .64, title, 27, True, NAVY)
    shape(s, .58, 1.48, 12.0, .018, TEAL, TEAL)
    txt(s, .58, 7.05, 10.85, .22, source, 9, False, GRAY)
    txt(s, 11.92, 7.03, .68, .24, f"{number:02}", 10, True, GRAY, PP_ALIGN.RIGHT)
    return s


def label(slide, x, y, w, text, fill=PALE, color=TEAL):
    shape(slide, x, y, w, .37, fill, fill, True)
    txt(slide, x+.10, y, w-.20, .37, text, 11, True, color)


def block(slide, x, y, w, h, title, body, accent=TEAL):
    shape(slide, x, y, w, h, LIGHT, LINE, True)
    shape(slide, x, y, .055, h, accent, accent)
    txt(slide, x+.22, y+.17, w-.42, .40, title, 18, True, NAVY)
    txt(slide, x+.22, y+.65, w-.42, h-.80, body, 14, False, INK, valign=MSO_ANCHOR.TOP)


# 1 — identity
s = prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid(); s.background.fill.fore_color.rgb = NAVY
shape(s, .62, .71, .10, 5.92, TEAL, TEAL)
txt(s, 1.02, .83, 10.8, .38, "SYSTEM & CONTENT DESIGN PORTFOLIO", 14, True, RGBColor(113, 213, 211))
txt(s, 1.02, 1.66, 11.15, 1.60, "조작 규칙을 명확히 쓰고\n데이터를 플레이까지 연결합니다", 33, True, WHITE)
txt(s, 1.04, 3.85, 10.95, .70, "안성찬  |  디나미스원 시스템/컨텐츠 기획자 지원", 19, False, WHITE)
txt(s, 1.04, 5.04, 10.95, .76, "거상M 실무 기획안·데이터 작업  +  수집형 RPG 메타 UI 개인 설계 제안", 15, False, RGBColor(212, 229, 233))
txt(s, 1.04, 6.84, 8.6, .28, "검토본  |  2026.10.01", 10, False, RGBColor(176, 198, 204))

# 2 — role fit
s = base("한 가지 규칙을 화면과 데이터 양쪽에서 설명합니다", 2, "PORTFOLIO MAP",
         "공고: GameJob GI_No=284934  |  실무·개인 제안의 범위는 각 사례에 표시")
block(s, .64, 1.79, 3.78, 3.62, "UI 조작 규칙", "거상M 필드 HUD 개선 3안\n직접 작성한 기획안\n초상화·상태창·조이패드의 상태 전환 명세")
block(s, 4.77, 1.79, 3.78, 3.62, "게임 데이터 연결", "거상M 프로젝트 참여\n스폰 JSON·엑셀→XML 테이블·Unity 씬/프리팹 작업\n기여 범위를 구분해 제시")
block(s, 8.90, 1.79, 3.78, 3.62, "메타 UI 설계 제안", "캐릭터 육성 화면 개인 제안\n사용 흐름·데이터 키·검증 조건을 한 세트로 작성\n합성 예시만 사용", AMBER)
txt(s, .66, 5.84, 12.0, .64, "설계 의도 → 사용자가 보는 상태 → 데이터 조건 → 검증 기준", 20, True, TEAL, PP_ALIGN.CENTER)

# 3 — HUD problem and scope
s = base("필드 HUD에서 이동과 정보 확인이 충돌하는 지점을 다뤘습니다", 3,
         "CASE 01 · 거상M 필드 HUD 개선 3안 · 직접 작성한 기획안",
         "근거: 거상M_필드 HUD 개선_1안3.pptx (2023.09.22, 작성자 안성찬)  |  실제 구현·출시 여부 미확인")
block(s, .70, 1.89, 5.71, 3.66, "설계 과제", "캐릭터 정보를 열어도 필드 주인공이 가려지지 않아야 합니다.\n초상화 확대, 상태창 표시, 조이패드 표시를 함께 정의해야 합니다.")
block(s, 6.81, 1.89, 5.71, 3.66, "판단 기준", "초상화 터치로 정보를 엽니다.\n수동 조작 중 정보창을 열면 이동 입력을 막습니다.\n창을 닫으면 상태창을 줄이고 조이패드를 다시 표시합니다.")
txt(s, .74, 5.88, 11.70, .59, "기획안에서 확인되는 것은 ‘동작 규칙’입니다. 사용자 테스트나 출시 성과는 주장하지 않습니다.", 17, True, AMBER)

# 4 — HUD state model
s = base("터치 상태가 바뀔 때 보이는 요소와 입력 가능 여부를 함께 정의했습니다", 4,
         "CASE 01 · 상호작용 흐름 재구성",
         "원본 기획안의 문구를 비식별 와이어프레임으로 재구성  |  실제 게임 화면 아님")
states = [
    ("A · 기본 필드", "초상화 축소\n조이패드 표시\n캐릭터 이동 가능"),
    ("B · 정보 열림", "초상화 확대\n상태창·장비창 표시\n조이패드 가림"),
    ("C · 정보 닫힘", "상태창 축소\n조이패드 복귀\n이동 입력 복구"),
]
for i, (head, body) in enumerate(states):
    x = .80 + i*4.20
    shape(s, x, 1.92, 3.63, 3.98, LIGHT, LINE, True)
    txt(s, x+.22, 2.15, 3.18, .44, head, 18, True, NAVY)
    shape(s, x+.24, 2.78, 3.15, 1.27, WHITE, LINE, True)
    if i == 1:
        shape(s, x+.37, 3.06, 1.03, .87, PALE, TEAL, True)
        txt(s, x+.50, 3.27, .77, .40, "상태창", 10, True, TEAL, PP_ALIGN.CENTER)
    else:
        shape(s, x+.40, 3.67, .49, .28, PALE, TEAL, True)
        shape(s, x+2.76, 3.55, .41, .41, PALE, TEAL, True)
    txt(s, x+.22, 4.30, 3.18, 1.23, body, 15, False, INK, valign=MSO_ANCHOR.TOP)
    if i < 2:
        txt(s, x+3.71, 3.35, .42, .42, "→", 22, True, TEAL, PP_ALIGN.CENTER)
txt(s, .84, 6.20, 11.95, .34, "원본에는 자동 이동·수동 조작 시 초상화 터치의 허용 조건도 구분돼 있습니다.", 15, False, GRAY)

# 5 — HUD rules
s = base("UI 명세는 화면보다 먼저 예외 상황을 설명해야 합니다", 5,
         "CASE 01 · 원본 기획안의 동작 규칙 요약",
         "원본 기획안 기반 요약  |  수치·아트·미확인 구현 결과 제외")
rows = [
    ("기본 필드", "초상화 축소, 조이패드 표시", "이동 입력 유지"),
    ("초상화 선택", "초상화 확대, 캐릭터 상태창 표시", "주인공 가림 방지"),
    ("수동 조작 중 정보창", "조이패드 숨김", "동시 이동 입력 차단"),
    ("정보창 닫기", "상태창 축소, 조이패드 복귀", "이동 가능 상태로 복원"),
]
headers = ["상태 / 행동", "표시 변화", "입력·검수 기준"]
xs = [.75, 4.11, 8.18]; ws = [3.28, 3.99, 4.20]
for x,w,h in zip(xs,ws,headers):
    shape(s, x, 1.86, w, .58, NAVY, NAVY)
    txt(s, x+.12, 1.88, w-.23, .52, h, 14, True, WHITE)
for i,row in enumerate(rows):
    y = 2.44 + i*.89
    for j,(x,w,v) in enumerate(zip(xs,ws,row)):
        shape(s, x, y, w, .86, WHITE if i%2 else LIGHT, LINE)
        txt(s, x+.12, y+.08, w-.22, .69, v, 14, j==0, INK)
txt(s, .76, 6.35, 11.95, .30, "검수 질문: 정보창을 열고 닫은 뒤, 이동 입력과 화면 요소가 같은 상태로 복원되는가?", 15, True, TEAL)

# 6 — data work
s = base("스폰·퀘스트 데이터가 Unity 장면에서 이어지도록 작업했습니다", 6,
         "CASE 02 · 거상M 프로젝트 참여 · 데이터 구조 및 적용",
         "근거: PROJECT_STATUS.md의 저장소 커밋·사용자 확인 기록 (2026.09.28)  |  원본 값 미수록")
for i,(a,b,c) in enumerate([
    ("01", "엑셀 테이블", "MAP·PORTAL·QUEST·SPAWN 등\n기획 데이터 입력·수정"),
    ("02", "변환 데이터", "엑셀→XML 구조로 전달\n키·참조 관계를 맞춤"),
    ("03", "Unity 장면", "씬·프리팹에 반영\n진행과 배치를 확인"),
]):
    x=.75+i*4.16
    shape(s,x,2.03,3.64,3.41,LIGHT,LINE,True)
    label(s,x+.20,2.28,.61,a)
    txt(s,x+.20,2.85,3.25,.55,b,20,True,NAVY)
    txt(s,x+.20,3.66,3.25,1.36,c,15,False,INK,valign=MSO_ANCHOR.TOP)
    if i<2: txt(s,x+3.69,3.35,.41,.4,"→",22,True,TEAL,PP_ALIGN.CENTER)
txt(s,.79,5.88,11.84,.51,"기여 범위: 스폰 JSON·테이블 데이터·Unity 씬/프리팹 작업. 별도 스크립트 시스템 개발로 표기하지 않습니다.",16,True,AMBER)

# 7 — contribution and limit
s = base("데이터 작업의 범위와 판단 근거를 분리해 제시합니다", 7,
         "CASE 02 · 역할과 증거의 경계",
         "거상M 저장소 커밋 확인 기록  |  실무 참여 범위와 별도 도구 개발 주장을 혼동하지 않음")
block(s,.73,1.91,5.78,3.84,"확인된 작업","맵별 스폰 JSON 작성·수정\nMAP·PORTAL 중심의 테이블 작업\nQUEST·SPAWN·NPC·TALK 데이터 참여\nUnity 씬·프리팹 작업")
block(s,6.82,1.91,5.78,3.84,"문서에서 지킬 표현","프로젝트 참여와 직접 작성 항목을 구분\n원본 데이터·내부 수치를 공개하지 않음\n상용 결과에 대한 성과 수치를 임의로 넣지 않음\nC# 전면 구현으로 확대하지 않음",AMBER)
txt(s,.76,6.18,11.78,.34,"이 사례가 증명하는 역량: 문서의 값이 데이터와 장면을 거쳐 실제 플레이 조건으로 연결되는 과정을 다뤘습니다.",15,True,TEAL)

# 8 — personal meta proposal UI
s = base("캐릭터 육성은 ‘가능한 행동’을 먼저 알려주는 화면으로 설계했습니다", 8,
         "CASE 03 · 수집형 RPG 메타 UI · 개인 설계 제안",
         "가상의 수집형 RPG·합성 데이터 기반  |  아스트라에 오라티오의 실제 시스템·UI 아님")
shape(s,.69,1.84,6.16,4.58,LIGHT,LINE,True)
txt(s,.93,2.03,5.72,.39,"캐릭터 육성 화면 · 와이어프레임",18,True,NAVY)
shape(s,1.02,2.61,2.14,2.25,PALE,TEAL,True)
txt(s,1.21,3.27,1.74,.55,"캐릭터\n초상 영역",15,True,TEAL,PP_ALIGN.CENTER)
txt(s,3.39,2.66,3.08,.45,"레벨 24 → 25",19,True,NAVY)
txt(s,3.39,3.24,3.02,.58,"필요 재료  3 / 보유  2",15,False,INK)
txt(s,3.39,3.90,3.02,.47,"부족 재료 1",15,True,AMBER)
shape(s,3.40,4.63,2.84,.60,RGBColor(226,231,233),LINE,True)
txt(s,3.58,4.68,2.49,.47,"육성 불가",15,True,GRAY,PP_ALIGN.CENTER)
block(s,7.16,1.86,5.44,2.02,"사용자 판단","필요 재료와 보유 수량을 한눈에 비교합니다. 부족하면 실행 버튼을 비활성화하고 이유를 표시합니다.")
block(s,7.16,4.08,5.44,2.02,"다음 행동","부족 재료의 획득처로 이동할 수 있게 합니다. 돌아오면 이전 캐릭터와 선택 목표를 유지합니다.")

# 9 — proposed data contract
s = base("화면 상태는 데이터 조건과 오류 응답까지 이어져야 합니다", 9,
         "CASE 03 · 개인 설계 제안 · 합성 데이터 명세",
         "가상 모델·예시 값  |  구현·사용자 테스트 전 단계  |  상용 게임의 실제 테이블 아님")
cols=[(.72,3.65,"데이터","GrowthRule(rule_id, cap)\nGrowthCost(rule_id, level, item_id, qty)\nInventory(account_id, item_id, qty)\nGrowthRequest(request_id, status)"),
      (4.84,3.64,"판정","현재 레벨 < 상한\n재료 수량 ≥ 필요 수량\n재화 잔액 ≥ 비용"),
      (8.96,3.64,"화면 응답","가능: 예상 결과·확인\n부족: 항목·획득처\n오류: 차감 없음·재시도")]
for x,w,h,b in cols: block(s,x,1.94,w,3.37,h,b)
txt(s,.76,5.70,11.83,.72,"검증 시나리오  |  재료 부족  ·  레벨 상한  ·  중복 요청  ·  차감 실패",17,True,TEAL)
txt(s,.76,6.43,11.83,.35,"실무 HUD 규칙과 데이터 경험을 바탕으로, 메타 화면에서도 같은 수준의 상태·조건 명세를 제안합니다.",13,False,INK)

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(OUT)
