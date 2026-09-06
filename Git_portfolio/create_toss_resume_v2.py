from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = r"C:\Git_portfolio\안성찬_토스증권_Data_Analyst_이력서_경력기술서_v3.docx"
NAVY, TEAL, TEXT, MUTED, LINE = "172B4D", "117A7A", "202938", "667085", "D9E1E8"

def font(run, size=10.2, bold=False, color=TEXT):
    run.font.name = "Malgun Gothic"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)

def bottom_border(p, color=LINE, size="6"):
    ppr = p._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), size)
    bottom.set(qn("w:space"), "5")
    bottom.set(qn("w:color"), color)
    p_bdr.append(bottom)

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)

def cell_margin(cell, top=120, start=140, bottom=120, end=140):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = OxmlElement("w:tcMar")
    for key, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        tag = OxmlElement(f"w:{key}")
        tag.set(qn("w:w"), str(value))
        tag.set(qn("w:type"), "dxa")
        tc_mar.append(tag)
    tc_pr.append(tc_mar)

def add_para(doc, text="", size=10.2, bold=False, color=TEXT, before=0, after=4, line=1.28, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if align:
        p.alignment = align
    if text:
        font(p.add_run(text), size, bold, color)
    return p

def section(doc, title):
    p = add_para(doc, title, 11.2, True, NAVY, before=13, after=5)
    bottom_border(p, TEAL, "10")
    return p

def subhead(doc, left, right=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.tab_stops.add_tab_stop(Cm(16.6), WD_ALIGN_PARAGRAPH.RIGHT)
    font(p.add_run(left), 10.8, True, NAVY)
    if right:
        font(p.add_run("\t" + right), 9.6, False, MUTED)
    return p

def bullet(doc, text):
    p = doc.add_paragraph(style="ResumeBullet")
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.2
    font(p.add_run(text), 9.9, False, TEXT)
    return p

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(1.55), Cm(1.5)
sec.left_margin, sec.right_margin = Cm(1.75), Cm(1.75)

normal = doc.styles["Normal"]
normal.font.name = "Malgun Gothic"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
normal.font.size = Pt(10.2)

style = doc.styles.add_style("ResumeBullet", WD_STYLE_TYPE.PARAGRAPH)
style.base_style = doc.styles["Normal"]
style.paragraph_format.left_indent = Cm(0.5)
style.paragraph_format.first_line_indent = Cm(-0.35)

# Page 1
p = add_para(doc, "안성찬", 20, True, NAVY, after=1)
p = add_para(doc, "DATA ANALYST 지원", 9.7, True, TEAL, after=7)
bottom_border(p, LINE, "8")
add_para(doc, "010-6391-5699  |  as_j560@naver.com  |  github.com/RaphaelAhn/data-portfolio", 9.4, False, MUTED, after=10)

section(doc, "PROFILE")
add_para(doc, "게임 기획 실무에서 플레이 흐름과 콘텐츠 구조를 설계해 왔습니다. 컴퓨터과학과 통계·데이터과학 학습을 바탕으로 SQL·Python 기반의 공개 데이터 분석 프로젝트를 수행하고 있습니다. 문제를 단계로 나누고, 분석 범위와 한계를 명확히 문서화하는 방식으로 데이터 분석 직무에 지원합니다.", 10.2, False, TEXT, after=5)

section(doc, "SKILLS")
add_para(doc, "데이터 분석  SQL(중) · Python(중) · Excel(상)", 10.1, False, TEXT, after=2)
add_para(doc, "도구  Tableau / Power BI(하) · Git(하) · Figma(하)", 10.1, False, TEXT, after=2)
add_para(doc, "분석 관심  세션 분석 · 퍼널 · 코호트 · 데이터 검증 · 시각화", 10.1, False, TEXT, after=5)

section(doc, "PROJECTS")
subhead(doc, "공개 클릭스트림 기반 사용자 탐색 행동 분석", "개인 프로젝트")
add_para(doc, "UCI 공개 클릭스트림 165,474건·24,026세션을 세션 단위로 집계했습니다. 세션 탐색 깊이와 첫 상품 카테고리별 평균 클릭 수를 SQL·Node.js로 재현했고, 구매·매출·리텐션 데이터가 없다는 한계를 명시해 기술 통계 범위로 해석을 제한했습니다.", 9.9, False, TEXT, after=5)
subhead(doc, "이상거래 리스크 스코어링 프로토타입", "개인 프로젝트")
add_para(doc, "공개 시뮬레이션 데이터를 사용해 시간 분할 검증, 모델 비교, 오류·세그먼트 분석을 수행했습니다. 실제 금융 운영 사례나 고객 데이터가 아닌 오프라인 프로토타입임을 결과 문서에 명시했습니다.", 9.9, False, TEXT, after=5)

section(doc, "EDUCATION & TRAINING")
subhead(doc, "한국방송통신대학교 | 컴퓨터과학 전공, 통계·데이터과학 복수전공", "졸업 예정")
add_para(doc, "Google 교육: AI for Research and Insights · AI for Brainstorming and Planning · AI Fundamentals", 9.8, False, TEXT, after=3)

# Page 2
doc.add_page_break()
p = add_para(doc, "CAREER PROFILE", 9.7, True, TEAL, after=1)
p = add_para(doc, "경력기술서", 18, True, NAVY, after=6)
bottom_border(p, LINE, "8")

section(doc, "WORK EXPERIENCE")
subhead(doc, "캐럿 | 기획팀 | 레벨 디자이너", "2021.03 - 2026.03 | 정규직")
add_para(doc, "필드·던전·배틀맵의 사용자 플레이 흐름과 콘텐츠 구조를 설계하고, 퀘스트 시스템 및 사운드 기획 업무를 수행했습니다. 기획·아트·개발 부서와 구현 단위와 요구사항을 조율했습니다.", 10.0, False, TEXT, after=5)

section(doc, "ROLE SCOPE")
cards = doc.add_table(rows=1, cols=3)
cards.alignment = WD_TABLE_ALIGNMENT.LEFT
cards.autofit = False
cards.width = Cm(17.5)
for cell, heading, body, fill in zip(cards.rows[0].cells, ["LEVEL DESIGN", "SYSTEM DESIGN", "COLLABORATION"], ["필드·던전·배틀맵의\n플레이 구조 설계", "퀘스트 진행 흐름·조건·보상과\n관련 콘텐츠 요소 기획", "기획·아트·개발 간\n요구사항과 구현 기준 조율"], ["EAF4F4", "F2F5FA", "EAF4F4"]):
    cell.width = Cm(5.83)
    cell_margin(cell)
    shade(cell, fill)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(4)
    font(p.add_run(heading), 8.6, True, TEAL)
    p = cell.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    for line in body.split("\n"):
        font(p.add_run(line), 9.3, False, NAVY)
        p.add_run().add_break()

section(doc, "RESPONSIBILITIES")
for item in [
    "필드, 던전, 배틀맵의 플레이 구조 및 레벨 구성 설계",
    "퀘스트 시스템의 진행 흐름, 조건, 보상 구조와 관련 콘텐츠 요소 기획",
    "상황별 사운드 요구사항을 정리하고 구현 협업에 필요한 기준 문서 작성",
    "기획·아트·개발 등 유관 부서와 구현 단위, 요구사항, 일정상 의존 관계 조율",
    "콘텐츠 구조와 사용자 플레이 흐름을 검토하고 기획 산출물의 일관성 관리",
]:
    bullet(doc, item)

section(doc, "TRANSFERABLE STRENGTHS")
add_para(doc, "게임 기획 업무에서 복잡한 사용자 흐름을 단계별로 나누고, 다양한 직군이 같은 기준으로 구현할 수 있도록 요구사항을 정리했습니다. 데이터 분석에서는 이 경험을 문제 정의, 이벤트·지표 구조 이해, 그리고 분석 결과를 실행 가능한 언어로 전달하는 역량으로 확장하고자 합니다.", 10.0, False, TEXT, after=5)

section(doc, "PORTFOLIO")
add_para(doc, "GitHub  github.com/RaphaelAhn/data-portfolio", 10.0, True, NAVY, after=2)
add_para(doc, "제출 포트폴리오  공개 클릭스트림 기반 사용자 탐색 행동 분석 (10페이지 PDF)", 10.0, False, TEXT, after=2)
add_para(doc, "포트폴리오에는 공개 데이터 기반 분석 범위와 재현 방법을 기재했으며, 원천 데이터 및 실제 고객 정보는 포함하지 않았습니다.", 9.7, False, MUTED, after=0)

doc.save(OUT)
print(OUT)
