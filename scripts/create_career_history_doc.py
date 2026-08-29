from pathlib import Path
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r"C:\AleFrontier")
OUT = ROOT / "outputs" / "안성찬_경력기술서_재작성.docx"
IMAGES = ROOT / "outputs" / "career_history_source_images"

NAVY = "173F66"
BLUE = "2E6FA8"
INK = "20262D"
MUTED = "58636F"
PALE = "EAF2F8"
LINE = "C7D4DF"
WHITE = "FFFFFF"
FONT = "맑은 고딕"

def el(tag):
    return OxmlElement(tag)

def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = el("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)

def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    mar = tc_pr.first_child_found_in("w:tcMar")
    if mar is None:
        mar = el("w:tcMar")
        tc_pr.append(mar)
    for side, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = mar.find(qn(f"w:{side}"))
        if node is None:
            node = el(f"w:{side}")
            mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")

def set_cell_border(cell, **kwargs):
    tc_pr = cell._tc.get_or_add_tcPr()
    borders = tc_pr.first_child_found_in("w:tcBorders")
    if borders is None:
        borders = el("w:tcBorders")
        tc_pr.append(borders)
    for edge, data in kwargs.items():
        tag = f"w:{edge}"
        node = borders.find(qn(tag))
        if node is None:
            node = el(tag)
            borders.append(node)
        for key, value in data.items():
            node.set(qn(f"w:{key}"), str(value))

def set_width(cell, width_cm):
    cell.width = Cm(width_cm)
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_w = tc_pr.find(qn("w:tcW"))
    tc_w.set(qn("w:w"), str(int(width_cm * 567)))
    tc_w.set(qn("w:type"), "dxa")

def font(run, size=10, color=INK, bold=False):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:ascii"), FONT)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)

def paragraph(container, text="", size=10, color=INK, bold=False, space_after=3, align=None, line=1.25):
    p = container.add_paragraph() if hasattr(container, "add_paragraph") else container.paragraphs[0]
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line
    if align is not None:
        p.alignment = align
    if text:
        font(p.add_run(text), size, color, bold)
    return p

def add_label(container, label, text):
    p = paragraph(container, "", size=9.1, space_after=2, line=1.15)
    font(p.add_run(label + "  "), 9.1, NAVY, True)
    font(p.add_run(text), 9.1, INK)
    return p

def clear(cell):
    cell.text = ""
    return cell.paragraphs[0]

def title(doc, kicker, main, sub=None):
    p = paragraph(doc, kicker.upper(), size=9.5, color=BLUE, bold=True, space_after=3)
    p.paragraph_format.letter_spacing = Pt(1.2) if hasattr(p.paragraph_format, 'letter_spacing') else None
    p = paragraph(doc, main, size=25, color=NAVY, bold=True, space_after=3, line=1.0)
    if sub:
        paragraph(doc, sub, size=10.5, color=MUTED, space_after=12)

def section_heading(doc, text):
    p = paragraph(doc, text, size=13.5, color=NAVY, bold=True, space_after=6)
    p.paragraph_format.space_before = Pt(4)
    return p

def callout(doc, title_text, body):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.cell(0, 0)
    set_width(cell, 17.0)
    set_cell_shading(cell, PALE)
    set_cell_margins(cell, 150, 200, 150, 200)
    set_cell_border(cell, top={"val":"single","sz":"10","color":BLUE}, bottom={"val":"single","sz":"10","color":BLUE})
    clear(cell)
    paragraph(cell, title_text, size=10.5, color=NAVY, bold=True, space_after=2)
    paragraph(cell, body, size=9.6, color=INK, space_after=0, line=1.25)
    return table

def two_col(doc, left_cm=8.25, right_cm=8.25):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for cell, w in zip(table.rows[0].cells, (left_cm, right_cm)):
        set_width(cell, w)
        set_cell_margins(cell, 0, 80, 0, 80)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
        clear(cell)
    return table.rows[0].cells

def body_card(cell, heading, lines):
    set_cell_shading(cell, "F7FAFC")
    set_cell_margins(cell, 130, 160, 130, 160)
    set_cell_border(cell, top={"val":"single","sz":"6","color":LINE}, bottom={"val":"single","sz":"6","color":LINE}, left={"val":"single","sz":"6","color":LINE}, right={"val":"single","sz":"6","color":LINE})
    paragraph(cell, heading, size=10.5, color=NAVY, bold=True, space_after=4)
    for label, text in lines:
        add_label(cell, label, text)

def add_image(cell, filename, width_cm):
    p = cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4)
    p.add_run().add_picture(str(IMAGES / filename), width=Cm(width_cm))

def footer(section, number):
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(0)
    font(p.add_run("안성찬  |  경력기술서  |  "), 8, MUTED)
    fld = el("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    p._p.append(fld)

def page_break(doc):
    doc.add_page_break()

def setup(doc):
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(1.45)
    sec.bottom_margin = Cm(1.35)
    sec.left_margin = Cm(1.75)
    sec.right_margin = Cm(1.75)
    footer(sec, "01")
    styles = doc.styles
    styles["Normal"].font.name = FONT
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    styles["Normal"].font.size = Pt(10)

def page_one(doc):
    title(doc, "CAREER HISTORY", "안성찬", "시스템과 콘텐츠를 연결하는 게임 기획자")
    callout(doc, "한 문장 소개", "콘텐츠·레벨 기획 경험을 바탕으로 공간, 퀘스트, 스폰·포털 데이터를 플레이 가능한 결과로 연결하고 빌드에서 검증해 온 기획자입니다.")
    section_heading(doc, "경력 개요")
    l, r = two_col(doc)
    body_card(l, "KATKIT | 모바일 MMORPG", [("기간", "2021.03 — 2026.03  |  5년"), ("역할", "레벨·콘텐츠 기획"), ("핵심", "월드·던전·퀘스트·스폰·포털 구성과 구현 검증")])
    body_card(r, "직접 증명 가능한 작업 범위", [("공간", "지역 필드 5개, 던전 유닛 약 40개"), ("전투", "필드 전투 맵 스폰 수정 33건"), ("연결", "퀘스트 조건·NPC·대사키·보상·종료노드, 맵·스폰·포털")])
    section_heading(doc, "일하는 방식")
    l, r = two_col(doc)
    body_card(l, "01  공간을 시스템으로 해석", [("입력", "지형·오브젝트·NPC·동선"), ("변환", "스폰·포털·퀘스트 데이터와 구현 요청"), ("확인", "플레이 동선과 진입·이탈 흐름")])
    body_card(r, "02  문서를 실행 기준으로 정리", [("문서", "목적·범위·담당·완료 기준을 분리"), ("협업", "개발·아트·사운드에 변경 맥락 전달"), ("검증", "반영 후 빌드에서 재확인")])
    section_heading(doc, "핵심 강점")
    callout(doc, "문서·공간·빌드를 잇는 검증", "콘텐츠를 단독 산출물로 두지 않고 데이터 구조, 공간 구성, 구현 상태, 플레이 검증까지 하나의 흐름으로 관리했습니다. 상세 작업 이미지는 4페이지에 별도로 정리했습니다.")

def page_two(doc):
    page_break(doc)
    title(doc, "IMPLEMENTATION EVIDENCE", "구현으로 연결한 기획", "기획 문서의 목적은 설명이 아니라, 각 직군이 같은 결과를 만들 수 있게 하는 기준입니다.")
    section_heading(doc, "퀘스트·맵·스폰·포털 데이터 연결")
    callout(doc, "작업 흐름", "퀘스트 조건·목표·보상·종료노드를 분리해 정리하고, NPC·대사키·맵·스폰·포털 데이터가 서로 맞물리는지 확인했습니다. 변경 사항은 빌드에서 실제 진입과 진행 흐름으로 재검증했습니다.")
    l, r = two_col(doc)
    body_card(l, "문서에서 정리한 기준", [("퀘스트", "조건 / 목표 / 보상 / 종료노드"), ("연결", "NPC / 대사키 / 맵 / 스폰 / 포털"), ("변경", "무엇을·왜·누가 반영하는지 명시")])
    body_card(r, "빌드에서 확인한 기준", [("진입", "포털과 스폰을 통한 시작 위치"), ("진행", "NPC 대화와 퀘스트 상태 변화"), ("완료", "보상·종료 처리와 후속 동선")])
    section_heading(doc, "반복 제작 환경에서의 공간·스폰 검수")
    l, r = two_col(doc)
    add_image(l, "image2.jpg", 7.75)
    paragraph(l, "완성 환경 이미지", 10, NAVY, True, 2)
    paragraph(l, "공간의 형태와 접근 경로가 기획 의도에 맞게 구현됐는지 확인하는 데 활용했습니다.", 8.8, MUTED, False, 0, line=1.15)
    body_card(r, "검수의 관점", [("공간", "지형·건물·오브젝트로 구분해 변경 요청"), ("전투", "스폰 위치와 전투 영역의 연결 점검"), ("경험", "이동 흐름·시야·접근성 중심으로 확인")])

def page_three(doc):
    page_break(doc)
    title(doc, "COLLABORATION", "협업에서 맡은 역할", "각 직군이 작업할 수 있는 단위로 나누고, 반영 결과를 다시 확인하는 방식으로 진행했습니다.")
    section_heading(doc, "직군별 협업 방식")
    table = doc.add_table(rows=4, cols=2)
    table.autofit = False
    rows = [
        ("개발", "퀘스트 노드·NPC·대사키·보상·포털·스폰 등 구현 기준을 전달하고, 빌드에서 진행 흐름을 확인"),
        ("아트", "지형·건물·오브젝트·이펙트 변경을 목적과 범위 기준으로 구분해 요청하고 반영 상태를 점검"),
        ("사운드", "공간·상호작용 상황에 필요한 사운드 요소를 문서화해 연동 여부를 확인"),
        ("기획", "퀘스트·전투·지역 기획의 접점을 정리하고, 변경 시 다른 데이터에 미치는 영향 확인"),
    ]
    for idx, (team, desc) in enumerate(rows):
        a, b = table.rows[idx].cells
        for cell, width in ((a, 2.5), (b, 14.0)):
            set_width(cell, width); set_cell_margins(cell, 120, 140, 120, 140); clear(cell)
            set_cell_border(cell, top={"val":"single","sz":"5","color":LINE}, bottom={"val":"single","sz":"5","color":LINE}, left={"val":"single","sz":"5","color":LINE}, right={"val":"single","sz":"5","color":LINE})
        set_cell_shading(a, PALE)
        paragraph(a, team, 10, NAVY, True, 0, WD_ALIGN_PARAGRAPH.CENTER)
        paragraph(b, desc, 9.2, INK, False, 0, line=1.18)
    section_heading(doc, "지원 직무와의 접점")
    l, r = two_col(doc)
    body_card(l, "시스템 인접 콘텐츠 기획", [("연결 경험", "콘텐츠 구조를 데이터와 구현 단위로 세분화"), ("검증 습관", "문서 확인에 그치지 않고 빌드에서 실제 흐름 점검"), ("협업 방식", "직군별 완료 기준을 명확히 전달")])
    body_card(r, "현재 경험의 경계", [("직접 경험", "MMORPG 레벨·콘텐츠 기획과 구현 검증"), ("확장 방향", "시스템 기획 영역에서 콘텐츠·데이터 연결 경험 활용"), ("표기 원칙", "검증되지 않은 리드·지표·밸런스 성과는 기재하지 않음")])
    section_heading(doc, "업무 흐름")
    callout(doc, "공간·콘텐츠 설계  →  데이터·구현 요청  →  직군별 반영  →  빌드 검증  →  수정 사항 재확인", "이 흐름을 통해 문서와 실제 플레이 결과 사이의 차이를 줄이는 데 집중했습니다.")

def image_card(cell, filename, heading, what, criterion, verify):
    set_cell_shading(cell, "F8FAFC")
    set_cell_margins(cell, 100, 100, 100, 100)
    set_cell_border(cell, top={"val":"single","sz":"5","color":LINE}, bottom={"val":"single","sz":"5","color":LINE}, left={"val":"single","sz":"5","color":LINE}, right={"val":"single","sz":"5","color":LINE})
    clear(cell)
    add_image(cell, filename, 7.45)
    paragraph(cell, heading, 10.4, NAVY, True, 3)
    add_label(cell, "무엇을", what)
    add_label(cell, "판단", criterion)
    add_label(cell, "검증", verify)

def page_four(doc):
    title(doc, "WORK SAMPLES", "작업 이미지와 설명", "원본 경력기술서에 포함된 작업 이미지를 바탕으로, 각 이미지가 보여 주는 기획·검수 관점을 명확히 정리했습니다.")
    table = doc.add_table(rows=2, cols=2)
    table.autofit = False
    cards = [
        ("image1.jpg", "01  환경 블록아웃", "오브젝트와 공간의 기본 구성", "이동·상호작용 동선과 기능 접근성", "Unity 빌드에서 이동 흐름 확인"),
        ("image2.jpg", "02  완성 환경", "공간 레이아웃 의도와 환경 요소", "플레이 영역의 형태와 접근 경로", "구현 후 진입·이동 결과 확인"),
        ("image3.jpg", "03  전투 공간 블록아웃", "경로·장애물·전투 영역의 구성", "스폰과 전투 공간의 연결", "포털·스폰을 포함한 흐름 점검"),
        ("image4.png", "04  완성 지형·경로", "지형 높낮이와 길의 연결", "이동 경로의 명확성·공간 가독성", "아트·구현 반영 후 재확인"),
    ]
    for cell, data in zip([table.cell(0,0), table.cell(0,1), table.cell(1,0), table.cell(1,1)], cards):
        set_width(cell, 8.25)
        image_card(cell, *data)

def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = Document()
    setup(doc)
    page_one(doc)
    page_two(doc)
    page_three(doc)
    page_four(doc)
    doc.save(OUT)
    print(OUT)

if __name__ == "__main__":
    main()
