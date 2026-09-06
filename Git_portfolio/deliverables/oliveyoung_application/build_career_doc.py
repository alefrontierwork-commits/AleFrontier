from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(r"C:\Git_portfolio")
OUT = ROOT / "deliverables" / "oliveyoung_application"
FINAL = OUT / "안성찬_CJ올리브영_Data_Analytics_Engineer_경력기술서.docx"

NAVY = "16324F"
BLUE = "2E74B5"
INK = "1F2933"
MUTED = "5B6573"
LIGHT = "F2F4F7"
RULE = "D8DEE6"
WHITE = "FFFFFF"
FONT = "Malgun Gothic"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for edge, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{edge}"))
        if node is None:
            node = OxmlElement(f"w:{edge}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths):
    total = sum(widths)
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.first_child_found_in("w:tblW")
    tbl_w.set(qn("w:w"), str(total))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.first_child_found_in("w:tblInd")
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.first_child_found_in("w:tcW")
            tc_w.set(qn("w:w"), str(widths[idx]))
            tc_w.set(qn("w:type"), "dxa")
            cell.width = Inches(widths[idx] / 1440)
            set_cell_margins(cell)


def set_font(run, size=11, color=INK, bold=False, italic=False):
    run.font.name = FONT
    run._element.get_or_add_rPr().rFonts.set(qn("w:ascii"), FONT)
    run._element.get_or_add_rPr().rFonts.set(qn("w:hAnsi"), FONT)
    run._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold
    run.italic = italic


def shade_paragraph(paragraph, fill=LIGHT):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    p_pr.append(shd)
    p_pr.append(OxmlElement("w:keepNext"))


def add_hyperlink(paragraph, text, url, color=BLUE):
    part = paragraph.part
    rel_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), rel_id)
    run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    r_fonts = OxmlElement("w:rFonts")
    for attr in ("ascii", "hAnsi", "eastAsia"):
        r_fonts.set(qn(f"w:{attr}"), FONT)
    color_el = OxmlElement("w:color")
    color_el.set(qn("w:val"), color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.extend([r_fonts, color_el, underline])
    text_el = OxmlElement("w:t")
    text_el.text = text
    run.extend([r_pr, text_el])
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_bullet_numbering(doc):
    numbering = doc.part.numbering_part.element
    abstract_id = max([int(x.get(qn("w:abstractNumId"))) for x in numbering.findall(qn("w:abstractNum"))] + [-1]) + 1
    num_id = max([int(x.get(qn("w:numId"))) for x in numbering.findall(qn("w:num"))] + [0]) + 1
    abstract = OxmlElement("w:abstractNum")
    abstract.set(qn("w:abstractNumId"), str(abstract_id))
    lvl = OxmlElement("w:lvl")
    lvl.set(qn("w:ilvl"), "0")
    start = OxmlElement("w:start")
    start.set(qn("w:val"), "1")
    num_fmt = OxmlElement("w:numFmt")
    num_fmt.set(qn("w:val"), "bullet")
    lvl_text = OxmlElement("w:lvlText")
    lvl_text.set(qn("w:val"), "•")
    suff = OxmlElement("w:suff")
    suff.set(qn("w:val"), "tab")
    p_pr = OxmlElement("w:pPr")
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "num")
    tab.set(qn("w:pos"), "720")
    tabs.append(tab)
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), "720")
    ind.set(qn("w:hanging"), "360")
    spacing = OxmlElement("w:spacing")
    spacing.set(qn("w:after"), "120")
    spacing.set(qn("w:line"), "264")
    spacing.set(qn("w:lineRule"), "auto")
    p_pr.extend([tabs, ind, spacing])
    r_pr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), FONT)
    fonts.set(qn("w:hAnsi"), FONT)
    r_pr.append(fonts)
    lvl.extend([start, num_fmt, lvl_text, suff, p_pr, r_pr])
    abstract.append(lvl)
    numbering.append(abstract)
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(num_id))
    abstract_ref = OxmlElement("w:abstractNumId")
    abstract_ref.set(qn("w:val"), str(abstract_id))
    num.append(abstract_ref)
    numbering.append(num)
    return num_id


def add_bullet(doc, num_id, text, bold_prefix=None):
    p = doc.add_paragraph()
    p_pr = p._p.get_or_add_pPr()
    num_pr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    num_id_el = OxmlElement("w:numId")
    num_id_el.set(qn("w:val"), str(num_id))
    num_pr.extend([ilvl, num_id_el])
    p_pr.append(num_pr)
    if bold_prefix and text.startswith(bold_prefix):
        r = p.add_run(bold_prefix)
        set_font(r, bold=True)
        r = p.add_run(text[len(bold_prefix):])
        set_font(r)
    else:
        set_font(p.add_run(text))
    return p


def add_section_title(doc, text):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.keep_with_next = True
    set_font(p.add_run(text), size=16, color=BLUE, bold=True)
    return p


def add_subtitle(doc, text):
    p = doc.add_paragraph(style="Heading 2")
    p.paragraph_format.keep_with_next = True
    set_font(p.add_run(text), size=13, color=NAVY, bold=True)
    return p


def add_body(doc, text, bold_prefix=None, italic=False):
    p = doc.add_paragraph()
    if bold_prefix and text.startswith(bold_prefix):
        set_font(p.add_run(bold_prefix), bold=True)
        set_font(p.add_run(text[len(bold_prefix):]), italic=italic)
    else:
        set_font(p.add_run(text), italic=italic)
    return p


def page_break(doc):
    doc.add_page_break()


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    doc = Document()
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(0.72)
    section.bottom_margin = Inches(0.72)
    section.left_margin = Inches(0.82)
    section.right_margin = Inches(0.82)
    section.header_distance = Inches(0.35)
    section.footer_distance = Inches(0.35)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = FONT
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10
    for style_name, size, color, before, after in (
        ("Heading 1", 16, BLUE, 12, 6),
        ("Heading 2", 13, NAVY, 9, 4),
        ("Heading 3", 11.5, NAVY, 7, 3),
    ):
        style = styles[style_name]
        style.font.name = FONT
        style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_font(header.add_run("CJ올리브영 Data Analytics Engineer 지원 | 안성찬"), size=8.5, color=MUTED)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(footer.add_run("Career Description  •  "), size=8.5, color=MUTED)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    footer._p.append(fld)

    bullet_id = add_bullet_numbering(doc)

    kicker = doc.add_paragraph()
    kicker.paragraph_format.space_after = Pt(4)
    set_font(kicker.add_run("CAREER DESCRIPTION"), size=9, color=BLUE, bold=True)
    title = doc.add_paragraph()
    title.paragraph_format.space_after = Pt(5)
    set_font(title.add_run("데이터 구조와 검증 기준을 설계하는 지원자"), size=24, color=NAVY, bold=True)
    sub = doc.add_paragraph()
    sub.paragraph_format.space_after = Pt(12)
    set_font(sub.add_run("CJ올리브영 Data Analytics Engineer 지원 | 안성찬"), size=12, color=MUTED)

    meta = doc.add_table(rows=2, cols=2)
    meta.style = "Table Grid"
    set_table_geometry(meta, [4680, 4680])
    header_flag = OxmlElement("w:tblHeader")
    header_flag.set(qn("w:val"), "true")
    meta.rows[0]._tr.get_or_add_trPr().append(header_flag)
    values = [
        ("Email", "as_j560@naver.com", "GitHub", "github.com/RaphaelAhn/data-portfolio"),
        ("경력", "게임 콘텐츠 기획·레벨 디자인 | 2021.03–2026.03", "지원 직무", "Data Analytics Engineer"),
    ]
    for row, vals in zip(meta.rows, values):
        left_label, left_val, right_label, right_val = vals
        row.cells[0].text = f"{left_label}\n{left_val}"
        row.cells[1].text = f"{right_label}\n{right_val}"
        for cell in row.cells:
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_shading(cell, LIGHT)
            for idx, p in enumerate(cell.paragraphs):
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    set_font(run, size=9.2, color=INK, bold=False)
            if cell.paragraphs and cell.paragraphs[0].runs:
                set_font(cell.paragraphs[0].runs[0], size=9.2, color=INK)

    callout = doc.add_paragraph()
    callout.paragraph_format.space_before = Pt(10)
    callout.paragraph_format.space_after = Pt(8)
    callout.paragraph_format.left_indent = Inches(0.15)
    callout.paragraph_format.right_indent = Inches(0.15)
    shade_paragraph(callout)
    set_font(callout.add_run("지원 요약  "), size=10.5, color=NAVY, bold=True)
    set_font(callout.add_run("게임 기획 실무에서 복잡한 사용자 흐름과 구현 조건을 구조화하였고, 공개·합성 데이터 프로젝트에서는 SQL 모델링, 지표 정의, 데이터 품질 테스트와 재처리 검증을 구현하였음."), size=10.5)

    add_section_title(doc, "핵심 역량")
    add_bullet(doc, bullet_id, "데이터 모델링: 주문·결제·환불·상품·고객·재고 데이터를 staging → intermediate → mart 계층으로 분리하여 모델링하였음.", "데이터 모델링:")
    add_bullet(doc, bullet_id, "지표 표준화: 완료 주문, 결제 금액, 환불 금액, 순매출, 객단가의 포함·제외 조건을 문서화하였음.", "지표 표준화:")
    add_bullet(doc, bullet_id, "품질 검증: 키 고유성, 참조 무결성, 금액 대사, 상태 허용값, 늦게 도착한 환불 반영 여부를 자동 테스트하였음.", "품질 검증:")
    add_bullet(doc, bullet_id, "재현성: 동일 입력으로 dbt build를 두 번 실행하고 핵심 마트의 행 수와 SHA-256 해시가 일치함을 확인하였음.", "재현성:")
    add_bullet(doc, bullet_id, "요구사항 구조화: 기획·아트·개발이 같은 기준으로 구현할 수 있도록 사용자 흐름, 예외 조건, 완료 기준을 문서화하였음.", "요구사항 구조화:")

    add_section_title(doc, "기술 요약")
    add_body(doc, "SQL·Python 중급, Excel 상급, Tableau / Power BI·Git 기초 수준임. dbt와 DuckDB를 사용해 로컬 배치 분석 모델 및 테스트를 구현하였음. 수준 표기는 기존 이력서의 자기평가 기준임.")

    page_break(doc)
    add_section_title(doc, "경력기술")
    add_subtitle(doc, "[확인 필요: 회사명] | 게임 콘텐츠 기획·레벨 디자인")
    add_body(doc, "근무 기간: 2021.03–2026.03 | 고용 형태·직급: [근거 필요]", italic=True)

    add_subtitle(doc, "프로젝트·업무 맥락")
    add_body(doc, "게임 콘텐츠의 필드·던전·배틀맵, 퀘스트 진행 흐름, 사운드 요구사항을 설계하고 기획·아트·개발 직군과 구현 조건을 조율하였음. 보안상 프로젝트명, 내부 수치, 미공개 기능 상세는 제외하였음.")

    add_subtitle(doc, "개인 기여")
    add_bullet(doc, bullet_id, "필드·던전·배틀맵의 플레이 구조와 레벨 구성 기준을 설계하였음.")
    add_bullet(doc, bullet_id, "퀘스트 진행 흐름, 조건, 보상 구조와 관련 콘텐츠 요소를 기획하였음.")
    add_bullet(doc, bullet_id, "상황별 사운드 요구사항을 정리하고 구현 협업을 위한 기준 문서를 작성하였음.")
    add_bullet(doc, bullet_id, "기획·아트·개발과 구현 단위, 요구사항, 일정상 의존 관계를 조율하였음.")
    add_bullet(doc, bullet_id, "데이터·퀘스트 노드·Unity 구현 결과를 대조해 연결 누락과 진행 오류를 확인하였음.")
    add_bullet(doc, bullet_id, "요청을 재사용·수정·신규 범위로 구분하고 확인 기준과 수정 사항을 관계자에게 전달하였음.")

    add_subtitle(doc, "팀 결과")
    add_body(doc, "[근거 필요: 프로젝트명, 출시·운영 범위, 팀 성과 또는 품질 개선 결과]")

    add_subtitle(doc, "Data Analytics Engineer 직무와의 연결")
    add_bullet(doc, bullet_id, "복잡한 플레이 흐름을 단계와 조건으로 분해한 경험을 데이터 모델의 grain·키·상태 정의 사고로 확장하였음.")
    add_bullet(doc, bullet_id, "여러 직군이 같은 기준으로 구현하도록 요구사항을 문서화한 경험을 지표 계약과 데이터 품질 기준 설계로 연결하였음.")
    add_bullet(doc, bullet_id, "구현 결과를 반복 대조한 경험을 원천–중간 모델–마트 간 정합성 테스트와 재처리 검증으로 구체화하였음.")

    page_break(doc)
    add_section_title(doc, "학력·교육")
    add_bullet(doc, bullet_id, "한국방송통신대학교 컴퓨터과학 전공, 통계·데이터과학 복수전공, 졸업 예정 [근거 필요: YYYY.MM]임.")
    add_bullet(doc, bullet_id, "Google AI for Research and Insights, AI for Brainstorming and Planning, AI Fundamentals 과정을 이수하였음.")

    add_section_title(doc, "대표 프로젝트")
    add_subtitle(doc, "Commerce Analytics Engineering Lab | 개인 프로젝트")
    add_body(doc, "기간: [근거 필요: YYYY.MM–YYYY.MM] | 역할: 데이터 모델링·품질 검증·문서화")
    add_bullet(doc, bullet_id, "합성 주문·주문상품·결제·환불·상품·고객·재고 데이터를 7개 seed, 17개 모델로 변환하였음.")
    add_bullet(doc, bullet_id, "주문–결제–부분 환불 대사, 늦게 도착한 환불 재계산, 재고 이벤트 중복 제거와 품절 판정의 세 가지 시나리오를 구현하였음.")
    add_bullet(doc, bullet_id, "키·관계·상태·금액·재고·지표 대사를 포함한 47개 데이터 테스트를 구성하였음.")
    add_bullet(doc, bullet_id, "dbt build 71개 항목을 두 번 실행하여 모두 통과하였고, 5개 핵심 마트의 행 수와 SHA-256 해시가 동일함을 확인하였음.")
    add_bullet(doc, bullet_id, "Stack: SQL, dbt Core 1.9.8, dbt-duckdb 1.9.6, DuckDB, Python, Git")
    p = doc.add_paragraph()
    set_font(p.add_run("Evidence: "), size=9.5, color=MUTED, bold=True)
    add_hyperlink(p, "github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab", "https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/commerce-analytics-engineering-lab")

    add_subtitle(doc, "공개 클릭스트림 기반 사용자 탐색 행동 분석 | 개인 프로젝트")
    add_bullet(doc, bullet_id, "UCI 공개 클릭스트림 165,474건을 24,026개 세션으로 집계하였음.")
    add_bullet(doc, bullet_id, "첫 상품 카테고리별 평균 탐색 깊이를 비교하고 구매·매출·리텐션 정보가 없는 데이터의 해석 범위를 기술 통계로 제한하였음.")
    add_bullet(doc, bullet_id, "SQL과 Node.js 분석 스크립트로 집계 기준과 결과를 재현 가능하게 구성하였음.")
    p = doc.add_paragraph()
    set_font(p.add_run("Evidence: "), size=9.5, color=MUTED, bold=True)
    add_hyperlink(p, "github.com/RaphaelAhn/data-portfolio/tree/main/projects/clickstream-behavior-analysis", "https://github.com/RaphaelAhn/data-portfolio/tree/main/projects/clickstream-behavior-analysis")

    page_break(doc)
    add_section_title(doc, "증거 범위와 보완 항목")
    add_subtitle(doc, "현재 자료로 확인 가능한 범위")
    add_bullet(doc, bullet_id, "Commerce 프로젝트는 합성 데이터 기반 로컬 배치 프로토타입이며, 실제 CJ올리브영 데이터나 시스템을 사용하지 않았음.")
    add_bullet(doc, bullet_id, "클라우드 규모 처리, CDC, Kafka, Flink, 실시간 파이프라인 운영 또는 실제 매출 영향은 현재 증명 범위가 아님.")

    add_subtitle(doc, "지원 직무에 제시할 수 있는 증거")
    add_bullet(doc, bullet_id, "SQL 기반 계층형 데이터 모델과 모델별 grain·키를 정의한 구현 코드가 있음.")
    add_bullet(doc, bullet_id, "주문·결제·환불·재고 정합성을 실패 조건으로 표현한 자동 테스트가 있음.")
    add_bullet(doc, bullet_id, "동일 입력 재실행 결과가 변하지 않음을 행 수와 해시로 검증한 실행 스크립트가 있음.")

    add_subtitle(doc, "제출 전 확인 항목")
    add_bullet(doc, bullet_id, "지원 전 회사명, 고용 형태·직급, 학력 완료 시점, 프로젝트 수행 기간, 팀 성과 근거를 보완해야 함.")
    add_bullet(doc, bullet_id, "공고의 경력 요건과 실제 데이터 구축·운영 경력 사이의 차이를 숨기지 않고 직무 전환 지원임을 유지해야 함.")

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    shade_paragraph(p)
    set_font(p.add_run("Portfolio  "), size=10.5, color=NAVY, bold=True)
    add_hyperlink(p, "github.com/RaphaelAhn/data-portfolio", "https://github.com/RaphaelAhn/data-portfolio")

    doc.core_properties.title = "안성찬 CJ올리브영 Data Analytics Engineer 경력기술서"
    doc.core_properties.subject = "Career description and evidence-based project record"
    doc.core_properties.author = "안성찬"
    doc.core_properties.keywords = "Data Analytics Engineer, SQL, dbt, DuckDB, data quality"
    doc.save(FINAL)
    print(FINAL)


if __name__ == "__main__":
    build()
