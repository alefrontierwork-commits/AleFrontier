from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

OUT = Path(r"C:\Git_portfolio\deliverables\안성찬_딜리버리_데이터엔지니어_경력기술서.docx")
FONT = "맑은 고딕"
INK = "173B45"
TEAL = "0B7A75"
MUTED = "5E6E76"
PALE = "EAF5F3"


def set_cell_shading(cell, color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), color)
    tc_pr.append(shd)


def set_cell_border(cell, color="D8E5E3"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        node = OxmlElement(f"w:{edge}")
        node.set(qn("w:val"), "single")
        node.set(qn("w:sz"), "4")
        node.set(qn("w:color"), color)
        borders.append(node)
    tc_pr.append(borders)


def set_run_font(run, size=10.5, bold=False, color=INK):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run._element.rPr.rFonts.set(qn("w:ascii"), FONT)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def para(doc, text="", style=None, size=10.5, bold=False, color=INK, after=4, before=0, indent=0):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.left_indent = Cm(indent)
    r = p.add_run(text)
    set_run_font(r, size, bold, color)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.55)
    p.paragraph_format.first_line_indent = Cm(-0.28)
    r = p.add_run(text)
    set_run_font(r, 10.2, False, INK)
    return p


def add_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    set_run_font(r, 14, True, TEAL)
    return p


def add_project(doc, title, period_role, context, contributions, stack, evidence):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(title)
    set_run_font(r, 12, True, INK)
    p = para(doc, period_role, size=9.5, bold=True, color=TEAL, after=5)
    p = para(doc, context, size=10.2, color=MUTED, after=4)
    for item in contributions:
        bullet(doc, item)
    p = para(doc, f"기술: {stack}", size=9.5, bold=True, color=TEAL, after=2)
    p = para(doc, f"근거: {evidence}", size=9.2, color=MUTED, after=2)


doc = Document()
section = doc.sections[0]
section.top_margin = Cm(1.55)
section.bottom_margin = Cm(1.45)
section.left_margin = Cm(1.7)
section.right_margin = Cm(1.7)

styles = doc.styles
styles["Normal"].font.name = FONT
styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
styles["Normal"].font.size = Pt(10.5)
styles["List Bullet"].font.name = FONT
styles["List Bullet"]._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

# Title block
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("경력기술서")
set_run_font(r, 23, True, INK)
p = para(doc, "데이터 엔지니어링 지원용", size=11, bold=True, color=TEAL, after=10)

contact = doc.add_table(rows=1, cols=2)
contact.alignment = WD_TABLE_ALIGNMENT.CENTER
contact.autofit = False
contact.columns[0].width = Cm(8.8)
contact.columns[1].width = Cm(8.0)
for cell in contact.rows[0].cells:
    set_cell_shading(cell, PALE)
    set_cell_border(cell)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
left, right = contact.rows[0].cells
left.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
right.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
set_run_font(left.paragraphs[0].add_run("안성찬"), 13, True, INK)
set_run_font(right.paragraphs[0].add_run("010-6391-5699  |  as_j560@naver.com"), 9.5, False, MUTED)
para(doc, "지원 직무: 데이터 엔지니어링 (딜리버리 데이터)", size=10, bold=True, color=TEAL, after=8)

add_heading(doc, "지원 요약")
para(doc, "게임 기획 실무에서 사용자 흐름과 콘텐츠 구조를 설계하고, Excel 데이터·퀘스트 노드·Unity 구현 결과를 교차 검수하며 조건과 상태 전이를 관리하였음. 이후 SQL·Python·dbt·DuckDB 기반의 개인 프로젝트로 데이터 모델링, 데이터 품질 검증, 지연 데이터 재처리와 분석용 마트 설계를 구현하였음. 복잡한 운영 데이터를 신뢰 가능한 구조와 검증 기준으로 정리하는 데이터 엔지니어링 직무로 전환하고자 함.", size=10.4, after=7)

add_heading(doc, "핵심 역량")
skills = doc.add_table(rows=2, cols=3)
skills.alignment = WD_TABLE_ALIGNMENT.CENTER
skills.autofit = False
for row in skills.rows:
    for cell in row.cells:
        set_cell_border(cell)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
for i, (head, body) in enumerate([
    ("데이터 모델링", "원천-정제-마트 계층과 grain·키·지표 정의를 설계하였음"),
    ("데이터 품질", "중복·참조 무결성·허용값·금액 대사·재실행 검증을 구성하였음"),
    ("요구사항 조율", "여러 직군의 요청과 완료 조건을 구조화하고 빌드 결과를 검수하였음"),
]):
    cell = skills.cell(0, i)
    set_cell_shading(cell, TEAL)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run_font(p.add_run(head), 10.5, True, "FFFFFF")
    p = skills.cell(1, i).paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    set_run_font(p.add_run(body), 9.3, False, MUTED)

add_heading(doc, "경력")
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
set_run_font(p.add_run("KATKIT | 모바일 MMORPG 기획팀 · 레벨 디자이너"), 12, True, INK)
para(doc, "2021.03–2026.03 | 정규직", size=9.5, bold=True, color=TEAL, after=5)
para(doc, "모바일 MMORPG의 개발·통합·테스트·폴리싱 단계에서 필드·던전·도시·배틀맵의 사용자 플레이 흐름과 콘텐츠 구조를 설계하였음.", size=10.2, color=MUTED, after=4)
for item in [
    "기후와 식생이 다른 5개 지역 필드의 이동 동선, 거점·랜드마크·포털·NPC·오브젝트 배치 기준을 설계하였음.",
    "층·구역·세부 맵 기준 약 40개 던전의 콘셉트, 동선, 공간 규모와 FBX 블록아웃을 제작하였음.",
    "필드 배틀맵 33개의 몬스터 스폰을 수정하고, 변경 후 전투 진입 상태와 위치를 다시 검증하였음.",
    "포털·스폰·퀘스트·월드·날씨·사운드 계열 Excel 데이터를 입력하고 에디터 값 및 실제 빌드 결과와 대조하였음.",
    "선행 퀘스트, NPC, 목표, 대화 키, 보상, 종료 노드를 연결하고 수락부터 완료까지 정상 진행 여부를 확인하였음.",
    "개발·아트·사운드 제작 요청을 재사용·수정·신규 항목으로 구분하고 반영 여부와 후속 수정 사항을 관리하였음.",
]:
    bullet(doc, item)
para(doc, "직무 연결: 데이터·노드·공간 사이의 조건과 결과를 교차 확인하고, 반복 제작 대상에 공통 완료 기준을 적용한 경험을 데이터 요구사항 구조화와 품질 검증 역량으로 확장하였음.", size=9.7, color=TEAL, after=4)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(2)
set_run_font(p.add_run("이포커스 | 산업부 기자"), 12, True, INK)
para(doc, "2020.09–2021.02", size=9.5, bold=True, color=TEAL, after=4)
bullet(doc, "산업 관계자를 인터뷰하고 서로 다른 이해관계자의 설명과 공개 자료를 교차 확인하였음.")
bullet(doc, "복잡한 사실관계를 독자가 이해할 수 있는 구조로 정리하고 마감 일정에 맞춰 기사로 작성하였음.")

add_heading(doc, "데이터 엔지니어링 프로젝트")
add_project(
    doc,
    "딜리버리 데이터 플랫폼",
    "2026.09 | 개인 프로젝트 | 합성 데이터 기반 로컬 프로토타입",
    "주문·배차·라이더·배달 완료 이벤트를 공통 키로 연결하고, 배차 품질과 정책 실험 분석을 위한 데이터 구조를 설계하였음.",
    [
        "`event_id`, `order_id`, `event_time`, `ingested_at`, `experiment_variant`를 중심으로 이벤트 계약과 주문 단위 lineage 규칙을 정의하였음.",
        "중복 이벤트, 참조 무결성, 시간 순서, 실험군 값 규칙을 검증하는 표준 Python 기반 로컬 검사기를 구현하였음.",
        "일자·지역·실험군 기준 배차 성공률, 배차 소요 시간, ETA 오차를 계산하는 Trino 지향 마트 SQL을 작성하였음.",
        "지연 이벤트 발생 시 영향 주문과 파티션을 재계산하고, 전후 지표 차이를 기록하는 운영 Runbook을 설계하였음.",
        "실험 배정과 실제 노출을 분리하고 SRM·지역·시간대 구성 차이·가드레일을 점검하는 A/B 테스트 데이터 설계를 문서화하였음.",
    ],
    "Python, SQL, 이벤트 모델링, 데이터 품질, Trino 지향 SQL",
    "GitHub RaphaelAhn/data-portfolio/projects/delivery-data-platform",
)
add_project(
    doc,
    "Commerce Analytics Engineering Lab",
    "2026.09 | 개인 프로젝트 | 합성 데이터 기반 로컬 프로토타입",
    "분리된 주문·결제·환불·상품·고객·재고 데이터를 일관된 분석 모델로 변환하고, 데이터 품질과 재실행 일관성을 검증하였음.",
    [
        "합성 원천 데이터 7개 seed, 17개 dbt 모델, 5개 핵심 mart를 raw–staging–intermediate–mart 계층으로 구성하였음.",
        "주문 상태 이력과 결제·환불의 최신 레코드를 선택하고 완료 결제에서 완료 환불을 차감하는 순매출 정의를 구현하였음.",
        "기본 키, 참조 무결성, 상태 허용값, 금액 범위, 주문-결제 대사, 지연 환불 반영을 포함한 47개 데이터 테스트를 구성하였음.",
        "`dbt build`를 두 번 실행해 총 71개 작업 통과와 핵심 mart의 행 수·SHA-256 해시 일치를 확인하였음.",
    ],
    "dbt, DuckDB, SQL, Python, Git",
    "GitHub RaphaelAhn/data-portfolio/projects/commerce-analytics-engineering-lab",
)

add_heading(doc, "기술")
tech = doc.add_table(rows=4, cols=2)
tech.alignment = WD_TABLE_ALIGNMENT.CENTER
tech.autofit = False
tech_data = [
    ("데이터 모델링", "dbt, DuckDB, 데이터 grain 정의, staging–intermediate–mart 계층, 지표 정의"),
    ("품질 및 재현", "키·참조 무결성·허용값·범위·대사 테스트, 지연 데이터 재처리 설계, 재실행 검증"),
    ("분석 및 개발", "SQL(중), Python(중), Excel(상), Node.js(프로젝트 사용)"),
    ("협업 및 도구", "Git(하), Unity, FBX 블록아웃, 사내 퀘스트 노드 도구"),
]
for i, (label, value) in enumerate(tech_data):
    for cell in tech.rows[i].cells:
        set_cell_border(cell)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    set_cell_shading(tech.cell(i,0), PALE)
    set_run_font(tech.cell(i,0).paragraphs[0].add_run(label), 9.5, True, TEAL)
    set_run_font(tech.cell(i,1).paragraphs[0].add_run(value), 9.5, False, INK)

add_heading(doc, "학력 및 교육")
bullet(doc, "한국방송통신대학교 컴퓨터과학 전공, 통계·데이터과학 복수전공 과정 재학 중임. [근거 필요: 졸업 예정 연월]")
bullet(doc, "Google AI for Research and Insights, AI for Brainstorming and Planning, AI Fundamentals 이수. [근거 필요: 이수 연월·수료증 링크]")

add_heading(doc, "제출 전 확인 사항")
para(doc, "본 문서는 확인 가능한 실무·프로젝트 근거만으로 구성하였음. 데이터 엔지니어링 6년 경력, AWS·Kafka·Spark·Airflow의 상용 운영, 대규모 분산 처리, ML 서빙 경험은 현재 근거가 없어 기재하지 않았음. 해당 경험이 실제로 있다면 기간·역할·운영 규모·성과를 증빙 가능한 범위에서 추가해야 함.", size=9.5, color=MUTED, after=0)

for section in doc.sections:
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run_font(footer.add_run("안성찬 | 데이터 엔지니어링 경력기술서"), 8.5, False, MUTED)

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print(OUT)
