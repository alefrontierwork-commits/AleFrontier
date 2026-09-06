from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION

OUT = r"C:\Git_portfolio\안성찬_토스증권_Data_Analyst_이력서_경력기술서_초안.docx"

NAVY = "1F365E"
TEAL = "147D7E"
GRAY = "5F6B7A"
LIGHT = "EAF2F5"

def set_font(run, size=10.5, bold=False, color="000000"):
    run.font.name = "Malgun Gothic"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)

def set_cell_margins(cell, top=100, start=130, bottom=100, end=130):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")

def border_bottom(paragraph, color=TEAL):
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "10")
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), color)
    borders.append(bottom)
    p_pr.append(borders)

def add_text(doc, text, size=10.5, bold=False, color="000000", after=60, before=0, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before / 20)
    p.paragraph_format.space_after = Pt(after / 20)
    p.paragraph_format.line_spacing = 1.28
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    set_font(r, size, bold, color)
    return p

def add_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    set_font(r, 12, True, NAVY)
    border_bottom(p)
    return p

def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.22
    for run in p.runs:
        set_font(run, 10.3, False, "202938")
    r = p.add_run(text)
    set_font(r, 10.3, False, "202938")
    return p

doc = Document()
sec = doc.sections[0]
sec.page_width = Cm(21)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(1.55)
sec.bottom_margin = Cm(1.45)
sec.left_margin = Cm(1.65)
sec.right_margin = Cm(1.65)

styles = doc.styles
styles["Normal"].font.name = "Malgun Gothic"
styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
styles["Normal"].font.size = Pt(10.5)

# Page 1: resume
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
r = p.add_run("안성찬")
set_font(r, 24, True, NAVY)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)
r = p.add_run("Data Analyst 지원 | 이력서 및 경력기술서")
set_font(r, 11.5, True, TEAL)

contact = doc.add_table(rows=1, cols=2)
contact.alignment = WD_TABLE_ALIGNMENT.LEFT
contact.autofit = False
contact.columns[0].width = Cm(8.5)
contact.columns[1].width = Cm(8.5)
for cell, text in zip(contact.rows[0].cells, ["연락처  |  지원서 등록 정보 참조", "GitHub  |  github.com/RaphaelAhn/data-portfolio"]):
    set_cell_margins(cell)
    shade(cell, LIGHT)
    p = cell.paragraphs[0]
    r = p.add_run(text)
    set_font(r, 9.3, False, GRAY)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

add_heading(doc, "지원 요약")
add_text(doc, "게임 기획 실무에서 필드·던전·배틀맵 레벨 디자인과 퀘스트 시스템, 사운드 기획을 담당했습니다. 컴퓨터과학 및 통계·데이터과학 학습을 바탕으로 SQL과 Python을 활용한 공개 데이터 분석 프로젝트를 수행하고 있습니다. 업무 경험을 데이터 분석 경력으로 과장하지 않으며, 문제를 구조화하고 협업 산출물을 명확히 만드는 강점을 데이터 분석 직무에 연결하고자 합니다.", 10.3, False, "202938", after=80)

add_heading(doc, "핵심 역량")
skills = doc.add_table(rows=3, cols=2)
skills.alignment = WD_TABLE_ALIGNMENT.LEFT
skills.autofit = False
widths = [Cm(4.0), Cm(13.0)]
for row, (left, right) in zip(skills.rows, [
    ("데이터 분석", "SQL(중) · Python(중) · Excel(상)"),
    ("협업 도구", "Tableau / Power BI(하) · Git(하) · Figma(하)"),
    ("관심 방법론", "세션 분석 · 퍼널 · 코호트 · 데이터 검증 · 시각화"),
]):
    for i, (cell, text) in enumerate(zip(row.cells, [left, right])):
        cell.width = widths[i]
        set_cell_margins(cell, 85, 120, 85, 120)
        if i == 0:
            shade(cell, "D8ECEC")
        p = cell.paragraphs[0]
        r = p.add_run(text)
        set_font(r, 10, i == 0, NAVY if i == 0 else "202938")

add_heading(doc, "프로젝트")
add_text(doc, "공개 클릭스트림 기반 사용자 탐색 행동 분석", 11, True, NAVY, after=20)
add_text(doc, "UCI 공개 클릭스트림 데이터 165,474건·24,026세션을 세션 단위로 집계했습니다. 세션 탐색 깊이 분포와 첫 상품 카테고리별 평균 클릭 수를 SQL·Node.js로 재현했습니다. 구매·매출·리텐션 데이터가 없다는 한계를 명시하고 기술 통계 범위로 해석을 제한했습니다.", 10.1, False, "202938", after=35)
add_text(doc, "이상거래 리스크 스코어링 프로토타입", 11, True, NAVY, after=20)
add_text(doc, "공개 시뮬레이션 데이터를 활용해 시간 분할 검증, 모델 비교, 오류·세그먼트 분석을 수행한 오프라인 분석 프로젝트입니다. 실제 금융 운영 사례나 고객 데이터가 아님을 문서에 명시했습니다.", 10.1, False, "202938", after=45)

add_heading(doc, "학력 및 교육")
edu = doc.add_table(rows=2, cols=2)
edu.alignment = WD_TABLE_ALIGNMENT.LEFT
edu.autofit = False
for row, (left, right) in zip(edu.rows, [
    ("학력", "한국방송통신대학교 졸업 예정 | 컴퓨터과학 전공, 통계·데이터과학 복수전공"),
    ("교육", "Google: AI for Research and Insights · AI for Brainstorming and Planning · AI Fundamentals"),
]):
    for i, (cell, text) in enumerate(zip(row.cells, [left, right])):
        cell.width = widths[i]
        set_cell_margins(cell, 85, 120, 85, 120)
        if i == 0:
            shade(cell, "D8ECEC")
        p = cell.paragraphs[0]
        r = p.add_run(text)
        set_font(r, 9.8, i == 0, NAVY if i == 0 else "202938")

# Page 2: career description
doc.add_page_break()
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(8)
r = p.add_run("경력기술서")
set_font(r, 20, True, NAVY)
add_text(doc, "경력은 게임 기획 실무 기준으로 기술했으며, 데이터 분석 직무 경력으로 표기하지 않았습니다.", 9.6, False, GRAY, after=110)

add_heading(doc, "캐럿 | 기획팀 | 레벨 디자이너")
add_text(doc, "2021.03 - 2026.03 | 정규직", 10, True, TEAL, after=55)
add_text(doc, "담당 범위", 10.6, True, NAVY, after=30)
for item in [
    "필드, 던전, 배틀맵의 플레이 구조와 레벨 구성 설계",
    "퀘스트 시스템 작업: 진행 흐름, 조건, 보상 구조 및 관련 콘텐츠 요소 기획",
    "게임 내 사운드 기획: 상황별 사운드 요구사항을 정리하고 구현 협업에 필요한 기준 문서화",
    "기획·아트·개발 등 유관 부서와 협업하며 구현 단위와 요구사항을 조율",
    "콘텐츠 구조와 사용자 플레이 흐름을 검토하고, 기획 산출물의 일관성을 관리",
]:
    add_bullet(doc, item)

add_text(doc, "데이터 분석 직무와의 연결", 10.6, True, NAVY, after=30, before=80)
add_text(doc, "복잡한 사용자 흐름을 단계별로 분해하고, 팀이 공통으로 이해할 수 있는 기획 기준으로 정리해 온 경험이 있습니다. 데이터 분석 직무에서는 이 강점을 문제 정의, 이벤트·지표 구조 이해, 분석 결과의 명확한 전달에 활용하고자 합니다. 실제 분석 프로젝트는 공개 데이터 기반 개인 프로젝트로 별도 구분했습니다.", 10.1, False, "202938", after=70)

add_heading(doc, "지원 전 최종 확인 항목")
for item in [
    "졸업 예정 연월 입력",
    "캐럿 재직 기간 및 회사·직무 표기 확인",
    "경력 내 실제 프로젝트명, 출시 여부, 담당 콘텐츠 수 등 검증 가능한 수치 추가",
    "지원서에 등록한 연락처와 문서의 연락처 일치 여부 확인",
    "제출 전 PDF 변환 후 2페이지 이내인지, 줄바꿈이 깨지지 않는지 확인",
]:
    add_bullet(doc, item)

add_text(doc, "초안 작성일: 2026.09.01", 8.8, False, GRAY, after=0, before=120)
doc.save(OUT)
print(OUT)
