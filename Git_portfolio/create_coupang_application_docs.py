from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT_DIR = Path(r"C:\Git_portfolio\coupang_application")
RESUME = OUT_DIR / "안성찬_쿠팡_Business_Analyst_Retail_Finance_이력서.docx"
LETTER = OUT_DIR / "안성찬_쿠팡_Business_Analyst_Retail_Finance_커버레터.docx"

INK = "172B4D"
ACCENT = "2E74B5"
MUTED = "595959"


def set_font(run, size, bold=False, color="000000", italic=False):
    run.font.name = "Arial"
    run._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    run._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)


def setup(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Arial")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Arial")
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.12

    for style_name, size, color, before, after in [
        ("Heading 1", 13, ACCENT, 11, 4),
        ("Heading 2", 11, INK, 7, 3),
    ]:
        style = doc.styles[style_name]
        style.font.name = "Arial"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Malgun Gothic")
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.0

    bullet = doc.styles.add_style("ApplicationBullet", WD_STYLE_TYPE.PARAGRAPH)
    bullet.base_style = normal
    bullet.paragraph_format.left_indent = Inches(0.32)
    bullet.paragraph_format.first_line_indent = Inches(-0.18)
    bullet.paragraph_format.space_after = Pt(3)
    bullet.paragraph_format.line_spacing = 1.1


def para(doc, text="", size=10.5, bold=False, color="000000", after=4, before=0, align=None, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.12
    if align is not None:
        p.alignment = align
    if text:
        set_font(p.add_run(text), size, bold, color, italic)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="ApplicationBullet")
    set_font(p.add_run("• "), 10.5, True, ACCENT)
    set_font(p.add_run(text), 10.5)
    return p


def heading(doc, text):
    p = doc.add_paragraph(style="Heading 1")
    set_font(p.add_run(text), 13, True, ACCENT)
    return p


def subheading(doc, left, right=None):
    p = doc.add_paragraph(style="Heading 2")
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.8), WD_ALIGN_PARAGRAPH.RIGHT)
    set_font(p.add_run(left), 11, True, INK)
    if right:
        set_font(p.add_run("\t" + right), 9.5, False, MUTED)
    return p


def build_resume():
    doc = Document()
    setup(doc)

    para(doc, "안성찬", 21, True, INK, after=1)
    para(doc, "BUSINESS ANALYST | RETAIL FINANCE 지원", 10, True, ACCENT, after=5)
    para(doc, "010-6391-5699 | as_j560@naver.com | github.com/RaphaelAhn/data-portfolio", 9.5, False, MUTED, after=8)

    heading(doc, "PROFILE")
    para(doc, "5년간 게임 기획 실무에서 사용자 흐름, 콘텐츠 구조, 요구사항을 설계하고 기획·아트·개발 간 구현 기준을 조율했습니다. 컴퓨터과학 및 통계·데이터과학 학습을 바탕으로 SQL·Python 기반 공개 데이터 분석 프로젝트를 수행하며, 대규모 이벤트 데이터를 세션 단위로 집계하고 분석 범위와 한계를 명확히 문서화해 왔습니다. 비즈니스 지표를 신뢰할 수 있는 데이터 구조와 실행 가능한 인사이트로 연결하는 Business Analyst 직무에 지원합니다.")

    heading(doc, "CORE SKILLS")
    para(doc, "SQL (중) | Python (중) | Excel (상) | Tableau / Power BI (기초) | Git (기초)", after=2)
    para(doc, "분석 역량: 세션 단위 데이터 모델링 | 지표 정의 | 세그먼트 분석 | 데이터 검증 | 재현 가능한 분석 문서화", after=2)
    para(doc, "도메인 관심: 이커머스 사용자 행동 | 비즈니스 KPI | 금융 리스크 데이터 | 분석 자동화", after=2)

    heading(doc, "RELEVANT PROJECTS")
    subheading(doc, "공개 클릭스트림 기반 사용자 탐색 행동 분석", "개인 프로젝트")
    bullet(doc, "UCI 공개 클릭스트림 165,474건을 24,026개 세션 단위로 집계하여 세션별 탐색 깊이와 첫 상품 카테고리별 평균 클릭 수를 분석했습니다.")
    bullet(doc, "SQL·Node.js로 세션 ID, 클릭 순서, 상품 카테고리를 기준으로 집계 로직을 재현하고, 1회·2~3회·4~6회·7회 이상 탐색 세그먼트로 분류했습니다.")
    bullet(doc, "원천 데이터에 구매·매출·리텐션 정보가 없음을 명시하고, 결과 해석을 기술 통계 범위로 제한했습니다.")

    subheading(doc, "이상거래 리스크 스코어링 프로토타입", "개인 프로젝트")
    bullet(doc, "시뮬레이션 거래 5,600건을 대상으로 시간 분할 검증, 기준선 모델 비교, 오류·세그먼트 분석을 수행했습니다.")
    bullet(doc, "검토 역량이 하루 100건이라는 가정 아래 위험 점수 상위 거래를 우선순위화했으며, 오프라인 결과는 PR-AUC 0.209, Precision@100 35%, Recall@100 13%였습니다.")
    bullet(doc, "실제 고객·거래 데이터나 운영 성과가 아닌 재현 가능한 오프라인 프로토타입임을 결과 문서에 명시했습니다.")

    doc.add_page_break()
    heading(doc, "WORK EXPERIENCE")
    subheading(doc, "캐럿 | 기획팀 | 레벨 디자이너", "2021.03 - 2026.03 | 정규직")
    bullet(doc, "필드·던전·배틀맵의 사용자 플레이 흐름과 콘텐츠 구조를 설계하고, 기획 산출물의 일관성을 관리했습니다.")
    bullet(doc, "퀘스트 진행 흐름, 조건, 보상 구조를 정의하고 구현에 필요한 요구사항과 기준 문서를 작성했습니다.")
    bullet(doc, "기획·아트·개발 부서와 구현 단위, 요구사항, 일정상 의존 관계를 조율했습니다.")
    bullet(doc, "복잡한 사용자 흐름을 단계별로 구조화하고 공통 기준으로 전달한 경험을 문제 정의와 분석 결과 커뮤니케이션 역량으로 확장하고 있습니다.")

    heading(doc, "EDUCATION & TRAINING")
    subheading(doc, "한국방송통신대학교 | 컴퓨터과학 전공, 통계·데이터과학 복수전공", "졸업 예정")
    para(doc, "Google 교육: AI for Research and Insights | AI for Brainstorming and Planning | AI Fundamentals", 9.8, after=2)

    heading(doc, "PORTFOLIO")
    para(doc, "GitHub: github.com/RaphaelAhn/data-portfolio", 10, True, INK, after=2)
    para(doc, "제출 포트폴리오: 공개 클릭스트림 기반 사용자 탐색 행동 분석 | 이상거래 리스크 스코어링 프로토타입", 10, after=0)

    doc.save(RESUME)


def build_letter():
    doc = Document()
    setup(doc)

    para(doc, "안성찬", 20, True, INK, after=1)
    para(doc, "Business Analyst (Retail Finance) 지원 커버레터", 10, True, ACCENT, after=5)
    para(doc, "2026년 9월 3일", 9.5, False, MUTED, after=13)

    para(doc, "쿠팡 채용팀 귀중", 10.5, bold=True, after=10)
    para(doc, "안녕하세요. 쿠팡 Retail FP&A팀 Business Analyst 포지션에 지원하는 안성찬입니다.", after=8)
    para(doc, "저는 5년간 게임 기획 실무에서 복잡한 사용자 흐름과 콘텐츠 구조를 설계하고, 기획·아트·개발 조직이 같은 구현 기준으로 움직일 수 있도록 요구사항과 의존 관계를 정리해 왔습니다. 문제를 구조화하고 여러 이해관계자에게 실행 가능한 형태로 전달하는 이 경험을 데이터 분석 역량과 결합해, 비즈니스 의사결정을 지원하는 역할로 확장하고자 합니다.", after=8)
    para(doc, "이를 위해 SQL·Python 기반의 공개 데이터 분석 프로젝트를 수행했습니다. 공개 이커머스 클릭스트림 165,474건을 24,026개 세션 단위로 집계해 탐색 깊이와 카테고리별 행동 차이를 분석했습니다. 또한 시뮬레이션 거래 데이터를 이용한 이상거래 리스크 스코어링 프로토타입에서는 시간 분할 검증과 우선순위 큐 설계를 통해 제한된 검토 역량에서의 판단 기준을 재현했습니다. 두 프로젝트 모두 원천 데이터의 범위와 결과 해석의 한계를 명확히 기록해, 의사결정에 쓰이는 지표의 전제와 신뢰성을 함께 설명하는 습관을 갖추고 있습니다.", after=8)
    para(doc, "쿠팡 Retail FP&A팀이 요구하는 역할은 단순한 데이터 추출을 넘어, 복잡한 비즈니스 로직을 데이터 모델과 정기적인 지표 체계로 구현하고 유관 부서의 실행을 돕는 일이라고 이해했습니다. 저는 SQL 기반 집계 로직을 재현하고, 지표 정의와 데이터 한계를 문서화하며, 다양한 직군과 공통의 실행 기준을 만드는 경험을 바탕으로 Retail Finance 도메인을 빠르게 학습하고 신뢰할 수 있는 분석 기반을 만드는 데 기여하겠습니다.", after=8)
    para(doc, "쿠팡 Retail 비즈니스의 수익성·KPI 분석 환경을 고도화하는 과정에서, 정확한 데이터 구조와 명확한 문제 정의를 바탕으로 실무자가 활용할 수 있는 인사이트를 만드는 Business Analyst로 성장하고 싶습니다. 검토 기회를 주셔서 감사합니다.", after=13)
    para(doc, "감사합니다.", after=2)
    para(doc, "안성찬 드림", bold=True, after=0)
    doc.save(LETTER)


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    build_resume()
    build_letter()
    print(RESUME)
    print(LETTER)
