from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor


ROOT = Path(r"C:\Git_portfolio")
OUT = ROOT / "deliverables" / "안성찬_토스_Business_Analyst_이력서_경력기술서.docx"

FONT = "맑은 고딕"
INK = "16181D"
MUTED = "6B7280"
LIGHT = "F3F5F7"
LINE = "DDE2E8"
ACCENT = "0064FF"
ACCENT_DARK = "114CA8"


def set_run(run, size=9.2, bold=False, color=INK, italic=False):
    run.font.name = FONT
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    run._element.rPr.rFonts.set(qn("w:ascii"), FONT)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor.from_string(color)
    return run


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=70, start=90, bottom=70, end=90):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_cell_width(cell, width_twips):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    if tc_w is None:
        tc_w = OxmlElement("w:tcW")
        tc_pr.append(tc_w)
    tc_w.set(qn("w:w"), str(width_twips))
    tc_w.set(qn("w:type"), "dxa")


def set_table_width(table, widths, indent=0):
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")
    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), str(indent))
    tbl_ind.set(qn("w:type"), "dxa")
    tbl_layout = tbl_pr.find(qn("w:tblLayout"))
    if tbl_layout is None:
        tbl_layout = OxmlElement("w:tblLayout")
        tbl_pr.append(tbl_layout)
    tbl_layout.set(qn("w:type"), "fixed")
    grid = table._tbl.tblGrid
    for child in list(grid):
        grid.remove(child)
    for width in widths:
        col = OxmlElement("w:gridCol")
        col.set(qn("w:w"), str(width))
        grid.append(col)
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            set_cell_width(cell, width)


def set_table_borders(table, color=LINE, size=4):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = borders.find(qn(f"w:{edge}"))
        if tag is None:
            tag = OxmlElement(f"w:{edge}")
            borders.append(tag)
        tag.set(qn("w:val"), "single")
        tag.set(qn("w:sz"), str(size))
        tag.set(qn("w:color"), color)


def no_table_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = tbl_pr.find(qn("w:tblBorders"))
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        tag = OxmlElement(f"w:{edge}")
        tag.set(qn("w:val"), "nil")
        borders.append(tag)


def keep_with_next(paragraph):
    paragraph.paragraph_format.keep_with_next = True


def add_para(doc, text="", size=9.2, bold=False, color=INK, before=0, after=3,
             align=WD_ALIGN_PARAGRAPH.LEFT, italic=False, keep=False):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.12
    if keep:
        keep_with_next(p)
    set_run(p.add_run(text), size=size, bold=bold, color=color, italic=italic)
    return p


def add_bullet(doc, text, size=8.9, after=2.2, level=0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.10
    p.paragraph_format.left_indent = Mm(5.5 if level == 0 else 10)
    p.paragraph_format.first_line_indent = Mm(-3)
    set_run(p.add_run(text), size=size)
    return p


def add_section_title(doc, text, before=8, after=4):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    set_run(p.add_run(text), size=12.8, bold=True, color=ACCENT)
    return p


def add_subhead(doc, title, meta=None, before=5, after=2):
    p = doc.add_paragraph(style="Heading 2")
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.keep_with_next = True
    set_run(p.add_run(title), size=10.2, bold=True, color=INK)
    if meta:
        set_run(p.add_run(f"  |  {meta}"), size=8.8, color=MUTED)
    return p


def add_label_value_table(doc, rows, widths=(1800, 7340), font_size=8.7):
    table = doc.add_table(rows=len(rows), cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(table, list(widths), indent=90)
    set_table_borders(table, color=LINE, size=4)
    for i, (label, value) in enumerate(rows):
        left, right = table.rows[i].cells
        left.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        right.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        shade(left, LIGHT)
        for cell in (left, right):
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
        set_run(left.paragraphs[0].add_run(label), size=font_size, bold=True, color=ACCENT_DARK)
        set_run(right.paragraphs[0].add_run(value), size=font_size, color=INK)
    return table


def add_project_block(doc, title, subtitle, bullets, boundary=None):
    add_subhead(doc, title, subtitle, before=5, after=2)
    for item in bullets:
        add_bullet(doc, item, size=8.7, after=1.7)
    if boundary:
        add_para(doc, boundary, size=8.0, color=MUTED, italic=True, before=0, after=3)


def add_field(run_parent, instruction):
    fld_char1 = OxmlElement("w:fldChar")
    fld_char1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = instruction
    fld_char2 = OxmlElement("w:fldChar")
    fld_char2.set(qn("w:fldCharType"), "end")
    run_parent._r.append(fld_char1)
    run_parent._r.append(instr_text)
    run_parent._r.append(fld_char2)


def configure_doc(doc):
    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(13)
    section.bottom_margin = Mm(13)
    section.left_margin = Mm(15)
    section.right_margin = Mm(15)
    section.header_distance = Mm(7)
    section.footer_distance = Mm(7)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    normal.font.size = Pt(9.2)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.line_spacing = 1.12

    for name in ("Title", "Heading 1", "Heading 2", "List Bullet", "List Bullet 2"):
        style = doc.styles[name]
        style.font.name = FONT
        style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.paragraph_format.space_after = Pt(0)
    set_run(hp.add_run("안성찬  |  Business Analyst"), size=7.5, color=MUTED)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp.paragraph_format.space_before = Pt(0)
    r = fp.add_run()
    set_run(r, size=7.5, color=MUTED)
    add_field(r, "PAGE")


def build():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    configure_doc(doc)
    section = doc.sections[0]

    # Page 1: résumé summary
    p = doc.add_paragraph(style="Title")
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(1)
    set_run(p.add_run("안성찬"), size=23, bold=True, color=INK)
    set_run(p.add_run("  BUSINESS ANALYST"), size=10.5, bold=True, color=ACCENT)

    add_para(doc, "이력서 · 경력기술서", size=10, color=MUTED, after=4)
    contact = doc.add_table(rows=1, cols=3)
    contact.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_width(contact, [2450, 3000, 3690])
    no_table_borders(contact)
    contact_values = ["010-6391-5699", "as_j560@naver.com", "github.com/RaphaelAhn/data-portfolio"]
    for cell, value in zip(contact.rows[0].cells, contact_values):
        set_cell_margins(cell, top=30, bottom=30, start=0, end=60)
        pp = cell.paragraphs[0]
        pp.paragraph_format.space_after = Pt(0)
        set_run(pp.add_run(value), size=8.2, color=ACCENT_DARK)

    add_section_title(doc, "지원 요약", before=7, after=3)
    add_para(
        doc,
        "모바일 MMORPG 기획팀에서 5년간 공간·콘텐츠 데이터·퀘스트 조건을 문서와 Excel로 구조화하고, Unity 구현과 빌드 검증까지 연결하였음. 개발·아트·사운드 조직과 요구사항·완료 조건·후속 수정 항목을 조율한 경험을 바탕으로, SQL·Python 공개 분석 및 합성 데이터 기반 Sales Ops·AI Copilot 포트폴리오를 구축하며 Business Analyst로의 전환을 준비하고 있음.",
        size=9.1,
        after=4,
    )

    add_section_title(doc, "핵심 역량", before=5, after=3)
    add_label_value_table(doc, [
        ("문제 구조화", "복잡한 공간·기능·조건 문제를 위치, 제작 항목, 담당 조직, 완료 조건으로 분해하였음"),
        ("데이터·검증", "Excel 기반 콘텐츠 데이터를 관리하고 에디터 값·노드·공간 조건·빌드 결과를 대조하였음"),
        ("협업 실행", "개발·아트·사운드 요청사항을 구현 단위로 문서화하고 반영 결과와 후속 수정을 관리하였음"),
        ("분석·AX", "SQL 데이터 마트, 품질 테스트, 설명 가능한 우선순위 규칙, 사람 확인 기반 AI 업무 흐름을 구현·설계하였음"),
    ])

    add_section_title(doc, "경력", before=6, after=2)
    add_subhead(doc, "KATKIT · 모바일 MMORPG 기획팀 / 레벨 디자인", "2021.03–2026.03", before=2)
    add_bullet(doc, "5개 지역 필드, 층·구역·세부 맵 기준 약 40개 던전, 필드 배틀맵 33개 스폰 수정 범위에 참여하였음", size=8.7)
    add_bullet(doc, "공간 설계 → Unity·Excel 구현 → 유관 부서 제작 요청 → 빌드 검증의 전체 흐름을 수행하였음", size=8.7)
    add_subhead(doc, "이포커스 · 산업부 기자", "2020.09–2021.02", before=3)
    add_bullet(doc, "이해관계자 인터뷰와 사실관계 교차 확인을 통해 복잡한 산업 정보를 마감 내 기사 구조로 정리하였음", size=8.7)

    add_section_title(doc, "지원 직무 연계 프로젝트", before=5, after=2)
    add_bullet(doc, "Sales & Marketing Analytics + AI Copilot — 합성 데이터로 dbt/SQL 데이터 마트, 데이터 품질 테스트, 리드 우선순위 큐, 근거·권한·사람 확인이 포함된 Copilot 흐름을 구현하였음", size=8.55)
    add_bullet(doc, "공개 클릭스트림 행동 분석 — 165,474건·24,026세션을 SQL·Node.js로 집계하고 탐색 깊이를 기술 통계 범위에서 해석하였음", size=8.55)
    add_bullet(doc, "이상거래 리스크 스코어링 — 시뮬레이션 데이터에 시간 분할 검증과 우선순위 평가를 적용한 오프라인 프로토타입을 구현하였음", size=8.55)

    add_section_title(doc, "학력 · 기술", before=5, after=2)
    add_label_value_table(doc, [
        ("학력", "한국방송통신대학교 졸업 예정 · 컴퓨터과학 전공, 통계·데이터과학 복수전공"),
        ("기술", "SQL(중) · Python(중) · Excel(상) · dbt(프로젝트 사용) · Node.js(프로젝트 사용) · Git(기초)"),
        ("교육", "Google AI for Research and Insights · AI for Brainstorming and Planning · AI Fundamentals"),
    ], font_size=8.5)

    # Page 2: detailed career history
    doc.add_page_break()
    p = doc.add_paragraph(style="Title")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    set_run(p.add_run("경력기술서"), size=18, bold=True, color=INK)
    p.paragraph_format.keep_with_next = True
    add_para(doc, "실무 범위와 개인 기여를 중심으로 작성하였으며, 내부 프로젝트명과 미공개 수치는 제외하였음.", size=8.4, color=MUTED, italic=True, after=5)

    add_section_title(doc, "1. KATKIT | 모바일 MMORPG 기획팀 · 레벨 디자인", before=3, after=3)
    add_label_value_table(doc, [
        ("기간 / 단계", "2021.03–2026.03 / 개발·통합·테스트·폴리싱, 클로즈 베타 직전까지 참여"),
        ("제작 범위", "5개 지역 필드 · 층·구역·세부 맵 기준 약 40개 던전 · 필드 배틀맵 33개 스폰 수정"),
        ("직접 수행", "콘셉트·공간 구조 문서, FBX 블록아웃, Unity 배치, Excel 데이터, 퀘스트 노드, 제작 요청, 빌드 검증"),
        ("협업 범위", "개발 기능, 아트 최종 리소스, 사운드 제작 결과를 전달 기준에 따라 확인하고 후속 수정 요청"),
        ("도구", "Unity · Excel · FBX 블록아웃 · 사내 퀘스트 노드 도구"),
    ], font_size=8.5)

    add_subhead(doc, "주요 책임과 개인 기여", before=6, after=2)
    for text in [
        "필드·던전·배틀맵의 플레이 목적, 이동·전투 동선, 오브젝트·포털·NPC 배치 기준을 문서와 목업으로 구체화하였음",
        "월드·맵·날씨·사운드·퀘스트·스폰 계열 데이터를 Excel과 에디터에서 입력·관리하고 연결 상태를 대조하였음",
        "퀘스트 선행 조건, NPC, 대화 키, 보상, 종료 노드를 연결하고 수락부터 완료까지의 흐름을 빌드에서 검증하였음",
        "개발·아트·사운드 수정 요청서를 작성하고 미니맵·내비메시·충돌·이동·표시·스폰·사운드 반영 결과를 재검증하였음",
        "요구사항을 재사용·수정·신규 제작, 담당 직군, 우선순위, 완료 조건으로 분리해 후속 수정 항목을 관리하였음",
    ]:
        add_bullet(doc, text)

    add_subhead(doc, "대표 사례 A — 상업 거점 공간 개편", "문제 정의 → 실행 기준 → 반영 검수", before=6, after=2)
    for text in [
        "어두운 인상, 기능성 NPC 분산, 반복 오브젝트, 구역별 역할 불명확 문제를 중앙 기준 4개 구역으로 분해하였음",
        "건물·NPC·프랍·연출 항목을 삭제·이동·추가로 분류하고, 리소스 재사용·베리에이션·신규 제작 범위를 구분하였음",
        "기능 접근성, 입구 시인성, 반복 오브젝트 밀도, 구역 전환 가독성을 검수 기준으로 작성하였음",
        "변경 요청 항목을 실제 구현 화면과 대조하고 누락·위치·가독성 문제를 후속 수정 항목으로 관리하였음",
    ]:
        add_bullet(doc, text)

    add_subhead(doc, "대표 사례 B — 필드·던전 반복 제작과 품질 관리", "설계 기준의 재사용과 데이터 연결", before=6, after=2)
    for text in [
        "입구–탐색–전투–출구 흐름과 구역별 폭·길이·오브젝트 배치 여유를 FBX 블록아웃으로 먼저 검토하였음",
        "콘셉트 → 동선 → 블록아웃 → 오브젝트 요구 → 포털·스폰 → 미니맵·내비메시 → 빌드 검증 순서를 반복 적용하였음",
        "스폰 수정 후 몬스터 위치와 전투 진입 상태를 확인하고, Excel 데이터의 현재 맵·이동 대상·입출구 조건을 에디터와 대조하였음",
    ]:
        add_bullet(doc, text)

    add_subhead(doc, "대표 사례 C — 퀘스트·대사·데이터 구현", "데이터–노드–공간 3축 검증", before=6, after=2)
    for text in [
        "선행 퀘스트, 시작·종료 NPC, 목표 유형, 대화·텍스트 키, 보상 코드를 노드 및 Excel 데이터와 연결하였음",
        "코드 불일치, 선행 조건 누락, NPC 위치, 종료 노드 누락을 점검하고 수락·대화·목표·보상·완료 흐름을 확인하였음",
    ]:
        add_bullet(doc, text)

    # Page 3: BA/data projects and final details
    doc.add_page_break()
    add_section_title(doc, "2. Business Analyst · 데이터 프로젝트", before=1, after=3)
    add_para(doc, "아래 프로젝트는 실제 회사의 고객·매출·운영 성과가 아닌 공개 또는 합성 데이터 기반 개인 포트폴리오임.", size=8.4, color=MUTED, italic=True, after=4)

    add_project_block(
        doc,
        "Sales & Marketing Analytics + AI Copilot",
        "합성 데이터 기반 개인 프로젝트 · dbt / SQL / HTML·JavaScript",
        [
            "CRM 리드, 활동 로그, 영업 기회, 매출을 공통 키로 연결하는 staging 및 분석 마트를 설계하였음",
            "기본 키 고유성, 필수 필드, 허용 상태값, 참조 무결성에 대한 dbt 데이터 품질 테스트를 구성하였음",
            "구매 의도·고객 적합도·예상 가치를 설명 가능한 규칙으로 결합해 P0/P1/P2 실행 큐를 구현하였음",
            "Copilot은 승인된 마트 필드만 사용하고 출처·갱신 시각·미확인 정보를 제시하며, 외부 실행 전 사람 확인을 요구하도록 설계하였음",
            "실제 도입 시 첫 접촉 시간, 추천 수용률, 단계 전환율, 데이터 품질 실패, 근거 일치율을 검증 지표로 정의하였음",
        ],
        "범위: 포트폴리오용 합성 데이터 및 로컬 데모이며, 운영 배포·실제 성과를 주장하지 않음.",
    )

    add_project_block(
        doc,
        "공개 클릭스트림 기반 사용자 탐색 행동 분석",
        "공개 데이터 · SQL / Node.js",
        [
            "UCI 공개 클릭 165,474건을 세션 ID와 클릭 순서 기준으로 정리하여 24,026세션 단위로 집계하였음",
            "세션당 평균 클릭 6.89회와 첫 상품 카테고리별 탐색 깊이를 비교하였음",
            "구매·매출·리텐션 정보가 없는 데이터 특성을 고려해 결과를 기술 통계 범위로 제한하였음",
        ],
        "범위: 관찰된 탐색 행동의 기술 통계이며, 구매 효과나 인과관계를 주장하지 않음.",
    )

    add_project_block(
        doc,
        "이상거래 리스크 스코어링 프로토타입",
        "시뮬레이션 데이터 · Python",
        [
            "시간 순서 기반 학습·평가 분리, 기준선 비교, 제한된 검토 용량을 반영한 상위 우선순위 평가를 수행하였음",
            "테스트 5,600건에서 PR-AUC 0.209, 상위 100건 Precision 35%, Recall 13%를 확인하였음",
            "레이블 품질, 특징 시점, 오탐 고객 영향, 운영·규제 검증이 추가로 필요함을 명시하였음",
        ],
        "범위: 재현 가능한 시뮬레이션 데이터의 오프라인 결과이며, 운영 모델 성과를 주장하지 않음.",
    )

    add_section_title(doc, "3. 이포커스 | 산업부 기자", before=7, after=2)
    add_subhead(doc, "산업부 기자", "2020.09–2021.02", before=1, after=2)
    add_bullet(doc, "기업·산업 이해관계자를 인터뷰하고 복수 출처의 사실관계를 교차 확인하였음")
    add_bullet(doc, "복잡한 산업 정보를 독자가 이해할 수 있는 질문·근거·결론 구조로 정리하고 마감 내 전달하였음")

    add_section_title(doc, "4. 학력 · 교육 · 기타", before=6, after=3)
    add_label_value_table(doc, [
        ("학력", "한국방송통신대학교 졸업 예정 · 컴퓨터과학 전공, 통계·데이터과학 복수전공 / 서인천고등학교 졸업"),
        ("교육", "Epic Games Game Design · Google AI Essentials · Google AI for Research and Insights · AI for Brainstorming and Planning · AI Fundamentals"),
        ("병역", "보충역 제대"),
        ("포트폴리오", "github.com/RaphaelAhn/data-portfolio"),
    ], font_size=8.4)

    add_para(doc, "작성 원칙  |  확인 가능한 경력·산출물·실행 결과만 기재하였으며, 합성·공개 데이터 프로젝트는 실무 경력과 분리하였음.", size=7.8, color=MUTED, italic=True, before=5, after=0)

    # Core metadata and save.
    doc.core_properties.title = "안성찬 토스 Business Analyst 이력서 및 경력기술서"
    doc.core_properties.subject = "Toss Business Analyst application"
    doc.core_properties.author = "안성찬"
    doc.core_properties.keywords = "Business Analyst, SQL, dbt, AI Copilot, Sales Ops"
    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
