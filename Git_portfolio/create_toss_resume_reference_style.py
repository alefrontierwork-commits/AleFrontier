from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r"C:\Git_portfolio\안성찬_토스증권_Data_Analyst_이력서_경력기술서.docx"
NAVY, BLUE, TEXT, MUTED, PALE, LINE = "162C4C", "2D5E87", "20242A", "667085", "EAF1F7", "B7C7D6"

def set_font(run, size=10.2, bold=False, color=TEXT):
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

def cell_margin(cell, top=115, start=140, bottom=115, end=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for key, val in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        element = OxmlElement(f"w:{key}")
        element.set(qn("w:w"), str(val))
        element.set(qn("w:type"), "dxa")
        tc_mar.append(element)
    tc_pr.append(tc_mar)

def cell_border(cell, color="AAB8C6"):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        tag = OxmlElement(f"w:{side}")
        tag.set(qn("w:val"), "single")
        tag.set(qn("w:sz"), "5")
        tag.set(qn("w:color"), color)
        borders.append(tag)
    tc_pr.append(borders)

def para(doc, text="", size=10.2, bold=False, color=TEXT, before=0, after=4, line=1.26):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if text:
        set_font(p.add_run(text), size, bold, color)
    return p

def heading(doc, text):
    return para(doc, text, 15.5, True, BLUE, before=11, after=5)

def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.18
    set_font(p.add_run(text), 9.8, False, TEXT)
    return p

def info_table(doc, rows, left_width=3.7, right_width=13.8):
    table = doc.add_table(rows=0, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    for label, value in rows:
        cells = table.add_row().cells
        for i, (cell, width, text) in enumerate(zip(cells, (left_width, right_width), (label, value))):
            cell.width = Cm(width)
            cell_margin(cell)
            cell_border(cell)
            if i == 0:
                shade(cell, PALE)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            set_font(p.add_run(text), 9.6, i == 0, BLUE if i == 0 else TEXT)
    return table

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(1.45), Cm(1.45)
sec.left_margin, sec.right_margin = Cm(1.75), Cm(1.75)
doc.styles["Normal"].font.name = "Malgun Gothic"
doc.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
doc.styles["Normal"].font.size = Pt(10.2)

# Resume page
header = doc.add_table(rows=1, cols=2)
header.alignment = WD_TABLE_ALIGNMENT.LEFT
header.autofit = False
left, photo = header.rows[0].cells
left.width, photo.width = Cm(13.2), Cm(4.3)
for cell in (left, photo):
    cell_margin(cell, 130, 150, 130, 150)
    cell_border(cell, "9EB3C5")

p = left.paragraphs[0]
p.paragraph_format.space_after = Pt(2)
set_font(p.add_run("안성찬"), 23, True, NAVY)
p = left.add_paragraph()
p.paragraph_format.space_after = Pt(6)
set_font(p.add_run("DATA ANALYST 지원"), 11, True, BLUE)
for text in [
    "생년월일  1993.02.03   |   성별  남성",
    "연락처  010-6391-5699   |   이메일  as_j560@naver.com",
    "GitHub  github.com/RaphaelAhn/data-portfolio",
]:
    p = left.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    set_font(p.add_run(text), 9.5, False, MUTED)

photo.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
p = photo.paragraphs[0]
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 1.25
set_font(p.add_run("증명사진\n3 × 4 cm\n(사진 삽입)"), 10, False, MUTED)

para(doc, "데이터 분석가 지원 이력서", 20, True, NAVY, before=9, after=1)
para(doc, "공개 데이터 분석 프로젝트로 SQL·Python 기반 분석 역량을 쌓는 직무 전환 지원자", 10.7, True, BLUE, after=7)

box = doc.add_table(rows=1, cols=1)
box.alignment = WD_TABLE_ALIGNMENT.LEFT
box.autofit = False
cell = box.cell(0, 0)
cell.width = Cm(17.5)
cell_margin(cell, 125, 170, 125, 170)
shade(cell, PALE)
p = cell.paragraphs[0]
p.paragraph_format.line_spacing = 1.27
set_font(p.add_run("게임 기획 실무에서 콘텐츠 구조와 사용자 플레이 흐름을 설계해 왔습니다. 컴퓨터과학과 통계·데이터과학 학습을 바탕으로 공개 데이터를 세션 단위로 분석하고, SQL·Python으로 결과를 재현하는 개인 프로젝트를 수행하고 있습니다."), 9.8, True, TEXT)

heading(doc, "지원 직무에서 확인할 세 가지")
info_table(doc, [
    ("재현 가능한 분석", "SQL과 Node.js 분석 스크립트로 세션 집계 기준과 결과를 다시 확인할 수 있도록 구성"),
    ("분석 범위 명시", "구매·매출·리텐션 데이터가 없는 공개 데이터의 한계를 문서와 결과 해석에 함께 기재"),
    ("구조화와 협업", "복잡한 사용자 흐름을 단계별로 분해하고, 다른 직군이 이해할 수 있는 기준으로 정리한 경험"),
])

heading(doc, "주요 경험")
para(doc, "공개 데이터 분석 프로젝트", 11.2, True, NAVY, after=2)
for item in [
    "UCI 공개 클릭스트림 165,474건·24,026세션을 세션 단위로 집계하고 탐색 깊이 분포 분석",
    "첫 상품 카테고리별 평균 클릭 수를 비교하고, 원인·효과가 아닌 기술 통계 범위로 해석 제한",
    "공개 시뮬레이션 데이터 기반 이상거래 리스크 스코어링 프로토타입: 시간 분할 검증·모델 비교·오류 분석",
]:
    bullet(doc, item)

heading(doc, "학력 및 기술")
info_table(doc, [
    ("학력", "한국방송통신대학교 졸업 예정 | 컴퓨터과학 전공, 통계·데이터과학 복수전공"),
    ("기술", "SQL(중) · Python(중) · Excel(상) · Tableau / Power BI(하) · Git(하) · Figma(하)"),
    ("교육", "Google: AI for Research and Insights · AI for Brainstorming and Planning · AI Fundamentals"),
])

# Career description page
doc.add_page_break()
para(doc, "경력기술서", 24, True, NAVY, after=1)
para(doc, "외부 공개 가능한 역할 범위와 협업 방식 중심", 11, True, BLUE, after=8)

box = doc.add_table(rows=1, cols=1)
box.alignment = WD_TABLE_ALIGNMENT.LEFT
box.autofit = False
cell = box.cell(0, 0)
cell.width = Cm(17.5)
cell_margin(cell, 145, 170, 145, 170)
shade(cell, PALE)
p = cell.paragraphs[0]
p.paragraph_format.line_spacing = 1.3
set_font(p.add_run("보안상 게임 프로젝트명, 내부 수치, 미공개 산출물과 기능 세부 사항은 제외했습니다. 아래 내용은 외부에 공개 가능한 역할 범위와 일반화된 업무 방식만 담았습니다."), 9.9, False, TEXT)

heading(doc, "경력 요약")
info_table(doc, [
    ("근무 기간", "2021.03 - 2026.03"),
    ("직무", "게임 콘텐츠 기획 | 레벨 디자인"),
    ("공개 가능 범위", "필드·던전·배틀맵 레벨 구성, 퀘스트 시스템, 사운드 기획, 유관 부서 협업"),
    ("핵심 강점", "사용자 흐름 구조화 · 요구사항 문서화 · 구현 단계 협업"),
])

heading(doc, "책임 범위")
for item in [
    "필드·던전·배틀맵의 플레이 구조와 레벨 구성 기준 설계",
    "퀘스트의 진행 흐름, 조건, 보상 구조와 관련 콘텐츠 요소 기획",
    "상황별 사운드 요구사항을 정리하고 구현 협업을 위한 기준 문서 작성",
    "기획·아트·개발과 구현 단위, 요구사항, 일정상 의존 관계 조율",
    "콘텐츠 구조와 사용자 플레이 흐름을 검토하고 기획 산출물의 일관성 관리",
]:
    bullet(doc, item)

heading(doc, "데이터 분석 직무와의 연결")
info_table(doc, [
    ("문제 정의", "복잡한 사용자 흐름을 단계로 나누고, 검토가 필요한 지점을 구체적인 질문으로 정리"),
    ("구조화", "여러 직군이 같은 기준으로 구현할 수 있도록 요구사항과 예외 조건을 문서화"),
    ("협업 전달", "기획 결과를 구현 단위로 나누고, 확인 기준과 수정 사항을 관계자에게 명확하게 전달"),
])

heading(doc, "제출 포트폴리오")
para(doc, "공개 클릭스트림 기반 사용자 탐색 행동 분석 | 10페이지 PDF", 10.7, True, NAVY, after=2)
para(doc, "공개 데이터의 세션 탐색 행동을 분석한 개인 프로젝트입니다. 분석 코드·SQL·출처와 한계를 GitHub에 정리했으며, 실제 고객 데이터나 게임사의 내부 자료는 포함하지 않았습니다.", 9.8, False, TEXT, after=0)

doc.save(OUT)
print(OUT)
