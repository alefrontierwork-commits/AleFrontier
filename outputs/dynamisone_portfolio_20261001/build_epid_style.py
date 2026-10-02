"""Rebuild the Dynamis One draft in the supplied EpiD portfolio's body style.

The source deck is used only as a visual reference. No source slides, images,
internal data, or project-specific claims are copied into this deliverable.
"""

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

HERE = Path(__file__).resolve().parent
OUT = HERE / "안성찬_포트폴리오_디나미스원_에피드양식.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333333)
prs.slide_height = Inches(7.5)

BG = RGBColor(10, 16, 19)
BG2 = RGBColor(17, 25, 29)
WHITE = RGBColor(243, 246, 247)
MUTED = RGBColor(167, 178, 186)
FAINT = RGBColor(112, 128, 138)
LINE = RGBColor(37, 51, 58)
TEAL = RGBColor(50, 211, 177)
ORANGE = RGBColor(255, 138, 61)
RED = RGBColor(240, 90, 87)


def rect(slide, x, y, w, h, fill=BG2, stroke=None, radius=False):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if stroke is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = stroke; sh.line.width = Pt(1)
    return sh


def line(slide, x1, y1, x2, y2, color=LINE, width=1):
    sh = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
        Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    sh.line.color.rgb = color; sh.line.width = Pt(width)
    return sh


def text(slide, x, y, w, h, value, size=15, color=WHITE, bold=False,
         align=PP_ALIGN.LEFT, vertical=MSO_ANCHOR.MIDDLE):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(.01)
    tf.margin_top = tf.margin_bottom = Inches(.01)
    tf.vertical_anchor = vertical
    for i, val in enumerate(value.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = val; p.alignment = align; p.space_after = Pt(3)
        for r in p.runs:
            r.font.name = "Malgun Gothic"; r.font.size = Pt(size)
            r.font.bold = bold; r.font.color.rgb = color
    return box


def base(section, page, title, subtitle=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    text(s, .58, .27, 9.0, .24, section, 9.75, TEAL, True)
    text(s, 12.28, .27, .50, .24, f"{page:02}", 9.75, FAINT, False, PP_ALIGN.RIGHT)
    text(s, .58, 7.15, 5.0, .18, "AHN SEONGCHAN · SYSTEM & CONTENT DESIGNER", 7.5, FAINT)
    text(s, 11.14, 7.15, 1.60, .18, "PORTFOLIO 2026", 7.5, FAINT, False, PP_ALIGN.RIGHT)
    line(s, .58, 7.02, 12.75, 7.02)
    text(s, .58, .80, 12.0, .69, title, 28.5, WHITE, True)
    if subtitle:
        text(s, .59, 1.52, 11.9, .32, subtitle, 12.5, MUTED)
    return s


def foot(slide, left, right):
    line(slide, .58, 6.30, 12.75, 6.30)
    text(slide, .60, 6.42, 5.72, .42, left, 16.2, TEAL, True)
    text(slide, 6.48, 6.41, 6.10, .44, right, 12.0, MUTED)


def row(slide, y, num, name, cells, accent=TEAL, widths=(3.38, 3.33, 3.14)):
    text(slide, .60, y+.10, .46, .30, num, 12, accent, True)
    text(slide, 1.17, y+.05, 1.53, .47, name, 16, WHITE, True)
    xs = [2.81, 6.45, 10.04]
    for x, w, c in zip(xs, widths, cells):
        text(slide, x, y+.04, w, .55, c, 13.3,
             accent if x == xs[-1] else (WHITE if x == xs[1] else MUTED),
             x == xs[-1])
    line(slide, .59, y+.75, 12.63, y+.75)


def circle(slide, x, y, d, num, en, ko, accent, caption):
    c = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = BG2
    c.line.color.rgb = accent; c.line.width = Pt(1.5)
    text(slide, x+.20, y+.34, d-.40, .30, num, 11.5, accent, True, PP_ALIGN.CENTER)
    text(slide, x+.12, y+.76, d-.24, .43, en, 19, WHITE, True, PP_ALIGN.CENTER)
    text(slide, x+.12, y+1.22, d-.24, .30, ko, 12.5, accent, True, PP_ALIGN.CENTER)
    text(slide, x-.21, y+d+.30, d+.42, .76, caption, 12.2, MUTED, False, PP_ALIGN.CENTER)


# 1: intentionally distinct from the image-backed reference cover.
s = prs.slides.add_slide(prs.slide_layouts[6])
s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
rect(s, .58, .53, 12.16, .025, TEAL)
text(s, .69, .82, 8.4, .29, "DYNAMIS ONE  ·  SYSTEM & CONTENT DESIGN", 10.5, TEAL, True)
text(s, .66, 1.47, 8.75, 1.50, "상태를 정의하고,\n플레이로 연결합니다", 42, WHITE, True)
text(s, .69, 3.33, 7.8, .47, "안성찬  |  시스템·콘텐츠 기획 포트폴리오", 17.5, WHITE, True)
line(s, .69, 4.15, 8.80, 4.15, LINE, 1)
text(s, .69, 4.49, 7.75, 1.03,
     "모바일 RPG 기획 5년의 경험을 바탕으로\n수집형 RPG의 메타 시스템과 화면을 재해석했습니다.",
     15, MUTED)
line(s, 9.21, 1.12, 9.21, 6.44, LINE, 1.2)
for i,(num,head,body,color) in enumerate([
    ("01","UI RULES","필드 HUD 동작 규칙",TEAL),
    ("02","GAME DATA","JSON·테이블·Unity",ORANGE),
    ("03","META SYSTEM","합성·육성 구조·UI·데이터",TEAL),
]):
    y=1.54+i*1.59
    text(s,9.58,y,.48,.31,num,11.5,color,True)
    text(s,10.10,y-.05,2.56,.42,head,18.5,WHITE,True)
    text(s,10.10,y+.42,2.56,.44,body,11.5,MUTED)
    if i<2:line(s,9.58,y+1.13,12.65,y+1.13)
text(s,.69,6.68,9.5,.28,"모든 사례는 재해석한 가상 데이터입니다",10.5,FAINT)

# 2: source's WHO I AM hierarchy.
s=base("WHO I AM",2,"화면의 동작과 데이터 조건을 함께 정리하는 기획자입니다")
text(s,.60,1.70,11.55,.47,"모바일 MMORPG 레벨·콘텐츠 기획 5년, 화면과 데이터를 함께 설계해 왔습니다.",15.6,TEAL,True)
intro=[
    ("01","UI 조작 규칙을 구체화합니다","초상화·상태창·조이패드 전환 조건을 명세했습니다.",TEAL),
    ("02","게임 데이터를 장면에 연결합니다","스폰 JSON, 엑셀→XML 테이블, Unity 씬 작업을 했습니다.",ORANGE),
    ("03","메타 시스템을 데이터로 정의합니다","합성·육성 규칙과 화면, 실패 상태까지 가상 예시로 설계했습니다.",TEAL),
]
for i,(n,h,b,c) in enumerate(intro):
    y=2.72+i*1.13
    text(s,.62,y,.78,.48,n,25,c,True)
    text(s,1.71,y+.03,5.06,.45,h,18,WHITE,True)
    text(s,7.13,y,5.24,.72,b,12.7,MUTED)
    line(s,.61,y+.87,12.59,y+.87)

# 3: source's issue/action/result rows for HUD.
s=base("FIELD HUD · DIRECTLY AUTHORED DESIGN DRAFT",3,
       "필드 HUD에서 정보 확인과 이동 입력의 충돌을 다뤘습니다",
       "모바일 RPG 필드 HUD 개선안 · 가상 데이터로 재해석")
for x,h in [(2.81,"설계 과제"),(6.45,"정의한 동작"),(10.04,"확인 기준")]:
    text(s,x,2.10,2.30,.27,h,10.5,FAINT)
row(s,2.45,"01","초상화",("정보 접근","터치 시 상태창 표시","필드 주인공 가림 방지"),TEAL)
row(s,3.67,"02","조이패드",("정보창과 입력 충돌","정보창을 열면 숨김","동시 이동 입력 차단"),ORANGE)
row(s,4.89,"03","닫기",("상태 복원 필요","상태창 축소·조이패드 복귀","이동 가능 상태로 복원"),TEAL)
foot(s,"행동 → 화면 상태 → 입력 조건","조작 중 정보 확인과 이동 입력이 겹치지 않도록 규칙을 정했습니다.")

# 4: source's ring flow layout.
s=base("FIELD HUD · INTERACTION FLOW",4,
       "터치 전후에 보이는 요소와 입력 가능 여부를 함께 정의했습니다",
       "동작을 화면 상태 흐름으로 재구성 · 가상 화면")
circle(s,.87,2.28,2.05,"01","FIELD","기본 필드",TEAL,"초상화 축소\n조이패드 표시·이동 가능")
circle(s,4.13,2.28,2.05,"02","OPEN","정보 열림",ORANGE,"초상화 확대\n상태창 표시·이동 차단")
circle(s,7.39,2.28,2.05,"03","CLOSE","정보 닫힘",TEAL,"상태창 축소\n조이패드·이동 복원")
line(s,2.92,3.30,4.13,3.30,FAINT,1.5)
line(s,6.18,3.30,7.39,3.30,FAINT,1.5)
rect(s,10.46,2.31,1.91,2.01,BG2,LINE,True)
text(s,10.65,2.56,1.52,.39,"EXCEPTION",11.2,RED,True,PP_ALIGN.CENTER)
text(s,10.63,3.10,1.56,.86,"자동 이동과\n수동 조작의\n터치 조건 구분",12.5,WHITE,False,PP_ALIGN.CENTER)
foot(s,"열기 → 확인 → 복원","조작 중 정보창을 열었을 때 입력 상태가 남지 않도록 전환을 명세했습니다.")

# 5: source's broad table layout.
s=base("FIELD HUD · STATE RULES",5,
       "UI 명세는 정상 동작과 예외 상황을 같은 표에서 설명합니다")
for x,h in [(2.81,"상태"),(6.45,"표시 변화"),(10.04,"입력·검수 기준")]:
    text(s,x,1.91,2.4,.27,h,10.5,FAINT)
row(s,2.29,"01","기본 필드",("정보창 닫힘","초상화 축소·조이패드 표시","이동 입력 유지"),TEAL)
row(s,3.29,"02","초상화 터치",("정보창 열림","초상화 확대·상태창 표시","캐릭터 가림 방지"),ORANGE)
row(s,4.29,"03","수동 조작",("정보창 열린 상태","조이패드 숨김","동시 이동 입력 차단"),TEAL)
row(s,5.29,"04","닫기",("정보창 종료","상태창 축소·조이패드 복귀","입력 상태 복원"),ORANGE)
text(s,.60,6.55,11.95,.30,"검수 질문: 정보창을 연 뒤 닫으면 화면 요소와 이동 입력이 이전 상태로 돌아오는가?",13.3,TEAL,True)

# 6: source's circles for the implementation path.
s=base("GAME DATA · PROJECT CONTRIBUTION",6,
       "테이블과 JSON이 Unity 장면에 이어지도록 작업했습니다",
       "MMORPG 개발 경험을 바탕으로 한 가상 예시 · 실제 값 미수록")
circle(s,.87,2.25,2.12,"01","TABLE","엑셀",TEAL,"MAP·PORTAL 등\n기획 데이터 입력·수정")
circle(s,4.15,2.25,2.12,"02","DATA","XML·JSON",ORANGE,"참조·스폰 정보\n작성·수정")
circle(s,7.43,2.25,2.12,"03","UNITY","장면",TEAL,"씬·프리팹 작업\n진행·배치 확인")
line(s,2.99,3.31,4.15,3.31,FAINT,1.5);line(s,6.27,3.31,7.43,3.31,FAINT,1.5)
rect(s,10.50,2.30,1.83,2.13,BG2,LINE,True)
text(s,10.69,2.58,1.45,.35,"SCOPE",11.5,ORANGE,True,PP_ALIGN.CENTER)
text(s,10.67,3.07,1.48,1.03,"데이터 작성·수정\n씬·프리팹 구성\n배치 확인",12,WHITE,False,PP_ALIGN.CENTER)
foot(s,"입력 → 변환 → 적용","테이블에서 데이터, 데이터에서 장면까지 한 흐름으로 관리했습니다.")

# 7: meta system reinterpretation (synthetic).
s=base("META SYSTEM · SYNTHETIC REINTERPRETATION",7,
       "합성과 육성은 쟁점 단위로 규칙을 정해 데이터로 옮깁니다",
       "수집형 RPG 가상 시스템 · 재해석 데이터")
for x,h in [(2.81,"설계 쟁점"),(6.45,"규칙"),(10.04,"의도")]:
    text(s,x,2.03,2.38,.27,h,10.5,FAINT)
row(s,2.38,"01","합성",("상위 등급의 가치","동일 등급 2기 → 상위 1기","합성 전보다 높은 고점"),TEAL)
row(s,3.58,"02","육성 슬롯",("성장 방식의 차이","12슬롯 · 주인공은 레벨 / 동료는 합성","역할별 성장 경로 구분"),ORANGE)
row(s,4.78,"03","승급",("캐릭터 정체성","등급이 올라도 캐릭터 얼굴 유지","합성 후 불쾌감 방지"),TEAL)
foot(s,"쟁점 → 규칙 → 의도","실제 서비스 수치가 아닌 재해석한 가상 구조입니다.")

# 8: source's image-left/text-right composition, but fully editable wireframe.
s=base("META UI · PERSONAL DESIGN PROPOSAL",8,
       "육성 화면은 가능한 행동과 부족한 조건을 먼저 알려줍니다",
       "가상의 수집형 RPG · 합성 데이터 예시")
rect(s,.63,2.10,6.12,3.86,BG2,LINE,False)
text(s,.91,2.30,5.57,.32,"CHARACTER GROWTH · WIREFRAME",11.5,TEAL,True)
rect(s,.92,2.83,1.77,2.08,BG,TEAL,False)
text(s,1.10,3.49,1.41,.70,"캐릭터\n초상 영역",15,WHITE,True,PP_ALIGN.CENTER)
text(s,3.04,2.83,3.32,.44,"레벨 24 → 25",21,WHITE,True)
line(s,3.05,3.48,6.42,3.48)
text(s,3.04,3.68,3.34,.42,"필요 재료 3  /  보유 2",15.2,MUTED)
text(s,3.04,4.14,3.28,.38,"부족 재료 1",15.5,ORANGE,True)
rect(s,3.05,4.70,3.06,.63,RGBColor(39,51,56),None,True)
text(s,3.15,4.79,2.86,.46,"육성 불가 · 획득처",14.2,WHITE,True,PP_ALIGN.CENTER)
text(s,.91,5.54,5.73,.28,"예시 값과 화면 요소는 설명용입니다.",11.5,FAINT)
for i,(head,body,c) in enumerate([
    ("판정 전","재료와 재화의 필요량을 보유량 옆에 표시",TEAL),
    ("부족할 때","실행 버튼을 막고 부족한 항목을 설명",ORANGE),
    ("다시 돌아올 때","선택한 캐릭터와 목표 레벨을 유지",TEAL),
]):
    y=2.23+i*1.18
    text(s,7.16,y,.53,.31,f"0{i+1}",11.5,c,True)
    text(s,7.70,y-.05,4.72,.43,head,18,WHITE,True)
    text(s,7.70,y+.42,4.67,.49,body,12.7,MUTED)
    line(s,7.16,y+.91,12.56,y+.91)
foot(s,"보유 → 부족 → 다음 행동","부족한 조건을 먼저 보여주면 다음 행동이 막히지 않습니다.")

# 9: source's structured rows and take-away.
s=base("META DATA · PERSONAL DESIGN PROPOSAL",9,
       "화면 상태는 데이터 조건과 실패 응답까지 이어져야 합니다",
       "합성 모델 · 구현 전 명세")
for x,h in [(2.81,"데이터 키"),(6.45,"판정"),(10.04,"화면 응답")]:
    text(s,x,1.96,2.37,.27,h,10.5,FAINT)
row(s,2.34,"01","레벨 상한",("GrowthRule.rule_id, cap","현재 레벨 < 상한","상한이면 버튼 비활성"),TEAL)
row(s,3.49,"02","육성 비용",("GrowthCost.level, item_id, qty","재료·재화 잔액 ≥ 비용","부족 항목·획득처 표시"),ORANGE)
row(s,4.64,"03","실행 결과",("GrowthRequest.request_id, status","중복·차감 실패 확인","중복 차감 없음·재시도"),TEAL)
foot(s,"조건 → 상태 → 오류 응답","검증 시나리오: 재료 부족 · 레벨 상한 · 중복 요청 · 차감 실패")

OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(OUT)
print(OUT)
