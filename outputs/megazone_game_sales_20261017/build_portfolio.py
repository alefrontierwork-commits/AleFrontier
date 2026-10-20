"""Build the six-page, evidence-bounded Game Sales portfolio review draft."""

from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "안성찬_메가존클라우드_Game_Sales_포트폴리오_검토초안.pdf"
ASSET = ROOT / "outputs/77st_ld_20261012/doc_images/dungeon_blockout.jpg"

pdfmetrics.registerFont(TTFont("NotoKR", r"C:\Windows\Fonts\NotoSansKR-Regular.ttf"))
pdfmetrics.registerFont(TTFont("NotoKRB", r"C:\Windows\Fonts\NotoSansKR-Bold.ttf"))

W, H = 842, 595
NAVY = "#173455"
BLUE = "#2870B8"
PALE = "#EAF3FA"
INK = "#1B2733"
MUTED = "#5C6B78"
LINE = "#D7E1E9"
WHITE = "#FFFFFF"
BG = "#FAFCFE"

c = canvas.Canvas(str(OUT), pagesize=(W, H), pageCompression=1)
c.setTitle("안성찬 | AWS Cloud Game Sales 포트폴리오 검토 초안")
c.setAuthor("안성찬")


def color(hexcode):
    from reportlab.lib.colors import HexColor
    return HexColor(hexcode)


def rect(x, y, w, h, fill=WHITE, stroke=None, radius=0):
    c.setFillColor(color(fill))
    if stroke:
        c.setStrokeColor(color(stroke))
    if radius:
        c.roundRect(x, y, w, h, radius, fill=1, stroke=int(bool(stroke)))
    else:
        c.rect(x, y, w, h, fill=1, stroke=int(bool(stroke)))


def txt(x, y, value, size=12, bold=False, fill=INK):
    c.setFont("NotoKRB" if bold else "NotoKR", size)
    c.setFillColor(color(fill))
    c.drawString(x, y, value)


def lines(x, y, value, width, size=11, leading=None, fill=INK, bold=False):
    leading = leading or size * 1.5
    c.setFont("NotoKRB" if bold else "NotoKR", size)
    c.setFillColor(color(fill))
    for paragraph in value.split("\n"):
        if paragraph == "":
            y -= leading * .55
            continue
        for line in simpleSplit(paragraph, "NotoKRB" if bold else "NotoKR", size, width):
            c.drawString(x, y, line)
            y -= leading
    return y


def base(num, label, title, subtitle=None):
    rect(0, 0, W, H, BG)
    rect(0, H-11, W, 11, BLUE)
    txt(42, 550, label.upper(), 9, True, BLUE)
    txt(42, 512, title, 22, True, NAVY)
    if subtitle:
        lines(42, 485, subtitle, 755, 10.5, 15, MUTED)
    rect(42, 42, 758, 1, LINE)
    txt(42, 24, "안성찬  |  AWS Cloud Game Sales 지원 포트폴리오  |  검토 초안", 8.2, False, MUTED)
    txt(777, 24, f"{num:02d} / 06", 8.2, True, MUTED)


def tag(x, y, label, w=None, fill=PALE, ink=BLUE):
    w = w or pdfmetrics.stringWidth(label, "NotoKRB", 9) + 20
    rect(x, y, w, 23, fill, None, 9)
    txt(x+10, y+7, label, 9, True, ink)
    return w


def card(x, y, w, h, heading, body, accent=BLUE):
    rect(x, y, w, h, WHITE, LINE, 9)
    rect(x, y+h-5, w, 5, accent)
    txt(x+17, y+h-34, heading, 13, True, NAVY)
    lines(x+17, y+h-59, body, w-34, 10.4, 16)


def next_page():
    c.showPage()


# 1. Cover — role and honest transition are visible at a glance.
rect(0, 0, W, H, BG)
rect(0, H-12, W, 12, BLUE)
tag(50, 509, "MEGAZONECLOUD · GAME UNIT 지원")
txt(50, 441, "게임 제작 경험을", 33, True, NAVY)
txt(50, 393, "고객 과제 이해로 연결합니다", 33, True, NAVY)
lines(51, 345, "모바일 MMORPG 레벨·콘텐츠 기획 5년을 바탕으로\n게임사의 요구를 듣고 기술 조직과 검증 기준을 맞추는 Game Sales 지원자", 696, 14, 24, MUTED)
rect(50, 147, 742, 128, WHITE, LINE, 10)
txt(71, 240, "안성찬", 21, True, NAVY)
txt(71, 210, "KATKIT · 거상M 레벨/콘텐츠 기획  |  2021.03–2026.03", 11, False, MUTED)
txt(71, 184, "지원 동기", 10, True, BLUE)
lines(139, 184, "게임 개발 현장의 언어를 고객의 사업 과제와 연결하고, AWS·MSP 제안 역량을 익혀 신뢰받는 파트너로 성장하겠습니다.", 615, 10.4, 15)
txt(50, 74, "연락처  ·  [이메일 입력]  |  [전화번호 입력]", 10, False, MUTED)
txt(50, 44, "본 문서의 고객 제안은 가상 시나리오이며, AWS 영업·운영 실적을 의미하지 않습니다.", 8.5, False, MUTED)
txt(777, 24, "01 / 06", 8.2, True, MUTED)
next_page()

# 2. Map role-relevant questions to the public Game Unit scope.
base(2, "CUSTOMER ISSUE MAP", "게임사의 과제를 먼저 묻고, 해법은 함께 검토합니다",
     "메가존클라우드 Game Unit 공고의 지원 범위를 바탕으로 구성한 고객 대화 지도")
rows = [
    ("글로벌 론칭", "목표 국가와 출시 일정, 지연 허용 범위는?", "리전·배포 방식과 운영 범위 검토"),
    ("운영·확장", "피크 트래픽과 장애 대응의 병목은?", "현행 인프라 진단, 확장·관측 설계"),
    ("데이터 활용", "어떤 플레이·운영 의사결정이 늦어지는가?", "분석 데이터 요구와 활용 목적 정리"),
    ("보안·비용", "보호 대상과 월별 비용 기준선은?", "보안 통제·비용 가시화 검토"),
]
for i, (a,b,d) in enumerate(rows):
    y = 350 - i*82
    rect(42, y, 758, 70, WHITE, LINE, 8)
    rect(42, y, 8, 70, BLUE)
    txt(64, y+42, a, 13, True, NAVY)
    lines(220, y+43, b, 287, 10.6, 16)
    lines(538, y+43, d, 237, 10.6, 16, BLUE)
txt(64, 438, "과제", 9, True, MUTED)
txt(220, 438, "확인 질문", 9, True, MUTED)
txt(538, 438, "Game Unit과 검토할 방향", 9, True, MUTED)
next_page()

# 3. A fictional account: discovery before solution selection.
base(3, "FICTIONAL CLIENT · DISCOVERY", "가상 게임사 제안 ①  |  답보다 질문을 먼저 정합니다",
     "가정: 국내 모바일 MMORPG 스튜디오가 일본·동남아시아 출시를 준비 중입니다. 실제 고객·실적 사례가 아닙니다.")
card(42, 260, 237, 162, "고객 상황의 가정", "출시 일정은 정해졌지만 국가별 이용자 수, 기존 시스템 구성, 운영 인력은 확인되지 않았습니다.")
card(293, 260, 237, 162, "현재 알 수 없는 것", "피크 동시접속, 목표 지연, 장애 이력, 월 비용, 데이터 보관·보안 요구가 필요합니다.")
card(544, 260, 256, 162, "첫 대화의 목적", "아키텍처를 단정하기 전에 우선순위와 의사결정자, 기술 검토 일정을 합의합니다.")
txt(42, 226, "디스커버리에서 실제로 묻는 질문", 13, True, NAVY)
questions = [
    "01  어느 국가에서 언제 서비스를 시작하며 성공 기준은 무엇인가요?",
    "02  접속이 몰리는 시점과 이용자가 체감하는 지연 문제는 무엇인가요?",
    "03  현재 운영팀이 가장 자주 대응하는 장애·수작업은 무엇인가요?",
    "04  운영 비용과 보안 기준을 누가, 어떤 자료로 판단하나요?",
]
for i, q in enumerate(questions):
    y=195-i*32
    rect(42,y-10,758,29,WHITE,LINE,5)
    txt(55,y,q,10.7,False,INK)
next_page()

# 4. Conditional AWS framing, proposed sales sequence and non-fabricated measures.
base(4, "FICTIONAL CLIENT · PROPOSAL", "가상 게임사 제안 ②  |  기술 검토와 제안을 연결합니다",
     "아래는 확인 전 가설입니다. 세부 AWS 구성·가격·효과는 고객 데이터와 Tech 검토 후 제안합니다.")
tracks = [
    ("글로벌 출시", "지역별 배포·지연 목표를 정의하고 네트워크·운영 구성을 비교"),
    ("트래픽·안정성", "지속형 MMORPG의 상태 유지와 피크 시 확장·관측 요건을 검토"),
    ("비용·MSP", "현재 비용·운영 업무를 기준선으로 삼아 관리 범위를 협의"),
]
for i,(a,b) in enumerate(tracks):
    x=42+i*254
    card(x,292,244,129,a,b)
txt(42,259,"영업 진행 순서",12.5,True,NAVY)
stages=[("1","과제 확인"),("2","Tech 워크숍"),("3","검증 기준 합의"),("4","제안·MSP 범위")]
for i,(n,label) in enumerate(stages):
    x=42+i*190
    rect(x,207,178,39,PALE,None,7)
    txt(x+13,220,n,11,True,BLUE)
    txt(x+37,220,label,10.6,True,NAVY)
txt(42,178,"성과 확인 지표 예시",11,True,NAVY)
lines(42,155,"유효 과제 발굴 건수 → 공동 기술 검토 진입 → 제안 검토 → MSP 운영 범위 합의",758,10.4,16)
lines(42,126,"기술 측정은 목표 국가 지연, 피크 시 안정성, 장애 대응 시간, 월 비용의 현행 기준선부터 설정합니다.",758,9.8,15,MUTED)
lines(42,93,"참고: AWS Games Industry Lens · AWS Game Backend Infrastructure. GameLift Servers는 세션형 워크로드가 확인될 때만 검토합니다.",758,8,11,MUTED)
next_page()

# 5. Real, bounded experience with one actual work artifact.
base(5, "EXPERIENCE · GAME PRODUCTION", "게임 경력 번역 ①  |  요구를 구현·확인 기준으로 바꿨습니다",
     "실제 경험: KATKIT ‘거상M’ 모바일 MMORPG 레벨·콘텐츠 기획 (2021.03–2026.03, 출시 전 제작 단계)")
card(42,321,360,119,"몬스터 기획·협업","배치 위치와 콘셉트를 정하고 아트팀과 외형·동작, 개발팀과 스킬·사망 효과를 논의했습니다.")
card(415,321,385,119,"스폰 수정·빌드 확인","필드 배틀맵 33개의 스폰 데이터를 수정하고 전투 진입 위치와 이동 결과를 Unity 빌드에서 재확인했습니다.")
if ASSET.exists():
    c.drawImage(ImageReader(str(ASSET)),42,95,width=349,height=197,preserveAspectRatio=True,anchor='c',mask='auto')
    rect(42,83,349,24,WHITE,None)
    txt(50,92,"실제 작업 자료  |  던전 FBX 블록아웃",8.5,True,MUTED)
rect(415,102,385,189,WHITE,LINE,9)
txt(432,262,"제작 범위와 검증 방식",13,True,NAVY)
lines(432,231,"5개 지역의 필드·도시 공간과 약 40개 던전 레벨(층·구역·세부 맵 합산)을 기획했습니다. 동선과 포털·스폰을 데이터로 연결하고, 에디터 값과 빌드 결과를 대조했습니다.",350,10.5,16)
lines(432,153,"요청은 재사용·수정·신규 작업으로 구분하고 개발·아트·사운드 담당자와 반영 상태를 확인했습니다.",350,10.5,16)
next_page()

# 6. Transfer, explicit gap, and next-step commitment.
base(6, "TRANSFER TO GAME SALES", "게임 경력 번역 ②  |  고객과 기술 조직의 기준을 맞추겠습니다",
     "게임 제작 과정에서 익힌 질문·조율·검증의 방식을 신규 기회 발굴과 제안 업무에 적용합니다.")
transfer=[
    ("플레이 맥락을 묻기", "고객 과제 발견", "서비스 일정·이용자 경험·운영 병목을 듣고 우선순위를 정리"),
    ("요구를 작업으로 나누기", "제안 범위 구성", "기술 조직과 검토 항목, 담당, 완료 기준을 문서로 맞춤"),
    ("빌드에서 결과 확인", "제안 후 검증", "약속한 지표와 운영 범위가 실제로 확인되는지 추적"),
]
for i,(experience,job,details) in enumerate(transfer):
    y=352-i*88
    rect(42,y,758,75,WHITE,LINE,8)
    txt(60,y+47,experience,11.3,True,NAVY)
    txt(300,y+47,"→  "+job,11.3,True,BLUE)
    lines(300,y+24,details,475,9.8,14,MUTED)
rect(42,116,758,52,PALE,None,8)
txt(57,147,"현재의 간격과 학습 계획",10.5,True,NAVY)
lines(57,128,"직접적인 클라우드 영업·AWS 운영 경력은 없습니다. AWS 게임 인프라·MSP 운영 범위를 학습하고, 첫 고객 대화부터 Tech와 사실·가설·검증 기준을 구분하겠습니다.",720,9.4,13)
txt(42,85,"기존 게임 기획 포트폴리오  |  https://app.notion.com/p/3e7ae94086248150bb3bd92c5f2640b7",8.3,False,MUTED)
next_page()

c.save()
print(OUT)
