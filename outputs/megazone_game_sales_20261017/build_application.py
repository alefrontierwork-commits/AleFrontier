"""Build a local, editable MegazoneCloud application draft."""

from pathlib import Path
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Inches, Pt, RGBColor

OUT = Path(__file__).with_name("안성찬_메가존클라우드_Game_Sales_이력서_자기소개서_연락처입력란.docx")
FONT = "Noto Sans KR"
BLACK = RGBColor(0, 0, 0)
GRAY = RGBColor(78, 78, 78)
NAVY = RGBColor(45, 56, 66)
PORTFOLIO_URL = "https://app.notion.com/p/3e7ae94086248150bb3bd92c5f2640b7"

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
sec.left_margin = sec.right_margin = Inches(0.78)
sec.top_margin = sec.bottom_margin = Inches(0.68)

normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(10)
normal.font.bold = False
normal.font.color.rgb = BLACK
normal._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.line_spacing = 1.19

list_style = doc.styles["List Bullet"]
list_style.font.name = FONT
list_style.font.size = Pt(10)
list_style.font.bold = False
list_style.font.color.rgb = BLACK
list_style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)

title_style = doc.styles["Title"]
title_style.font.name = FONT
title_style.font.size = Pt(20)
title_style.font.bold = True
title_style.font.color.rgb = BLACK
title_style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
title_style.paragraph_format.space_after = Pt(3)
title_ppr = title_style._element.get_or_add_pPr()
for border in title_ppr.findall(qn("w:pBdr")):
    title_ppr.remove(border)
no_border = OxmlElement("w:pBdr")
bottom = OxmlElement("w:bottom")
bottom.set(qn("w:val"), "nil")
no_border.append(bottom)
title_ppr.append(no_border)

for name, size, before, after in (("Heading 1", 11.5, 14, 5), ("Heading 2", 10.5, 9, 4)):
    style = doc.styles[name]
    style.font.name = FONT
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = NAVY
    style._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.keep_with_next = True


def shade_paragraph(p, fill):
    properties = p._p.get_or_add_pPr()
    shade = OxmlElement("w:shd")
    shade.set(qn("w:fill"), fill)
    properties.append(shade)


def bottom_rule(p, color="A9AEB3"):
    properties = p._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:color"), color)
    bottom.set(qn("w:space"), "3")
    borders.append(bottom)
    properties.append(borders)


def paragraph(text="", *, style=None, after=None):
    p = doc.add_paragraph(style=style)
    run = p.add_run(text)
    if style not in ("Title", "Heading 1", "Heading 2"):
        run.bold = False
    if after is not None:
        p.paragraph_format.space_after = Pt(after)
    if style == "Heading 1":
        bottom_rule(p)
    elif style == "Heading 2":
        shade_paragraph(p, "F1F2F3")
    return p


def bullet(text):
    p = paragraph(text, style="List Bullet")
    p.paragraph_format.left_indent = Inches(0.22)
    p.paragraph_format.first_line_indent = Inches(-0.13)
    p.paragraph_format.space_after = Pt(3)
    return p


def hyperlink(paragraph, label, url):
    relationship_id = paragraph.part.relate_to(url, RT.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), relationship_id)
    run = OxmlElement("w:r")
    properties = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "224F74")
    properties.append(color)
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    properties.append(underline)
    run.append(properties)
    text = OxmlElement("w:t")
    text.text = label
    run.append(text)
    link.append(run)
    paragraph._p.append(link)


def contact_item(paragraph, icon, label, placeholder):
    symbol = paragraph.add_run(icon + "  ")
    symbol.font.name = "Segoe UI Symbol"
    symbol.font.size = Pt(11)
    symbol.font.color.rgb = NAVY
    title = paragraph.add_run(label + "  ")
    title.bold = True
    paragraph.add_run(placeholder)


paragraph("안성찬 이력서", style="Title")
p = paragraph("메가존클라우드 AWS Cloud Game Sales 지원", after=4)
p.runs[0].font.color.rgb = NAVY
p.runs[0].bold = True
p = paragraph("모바일 MMORPG 레벨·콘텐츠 기획 5년  |  게임 분야 기술영업 직무 전환", after=4)
p.runs[0].font.color.rgb = GRAY
p = doc.add_paragraph()
contact_item(p, "☎", "전화", "[전화번호 입력]")
p.add_run("      ")
contact_item(p, "✉", "이메일", "[이메일 주소 입력]")
shade_paragraph(p, "F1F2F3")
p.paragraph_format.left_indent = Inches(0.1)
p.paragraph_format.right_indent = Inches(0.1)
p.paragraph_format.space_after = Pt(14)

paragraph("지원 요약", style="Heading 1")
p = paragraph(
    "모바일 MMORPG에서 5년간 레벨·콘텐츠를 기획했습니다. 요구사항을 문서와 Excel 데이터로 정리하고 "
    "개발·아트·사운드 담당자와 수정 범위를 맞춘 뒤 Unity 빌드에서 반영 결과를 확인했습니다. "
    "게임 개발 현장 경험을 바탕으로 클라우드 및 MSP 서비스를 학습하며 게임 분야 IT 기술영업으로 전환하고자 합니다.",
    after=11,
)
shade_paragraph(p, "F1F2F3")
p.paragraph_format.left_indent = Inches(0.1)
p.paragraph_format.right_indent = Inches(0.1)

paragraph("주요 경력", style="Heading 1")
paragraph("KATKIT  |  모바일 MMORPG 레벨·콘텐츠 기획  |  2021.03–2026.03", style="Heading 2")
bullet("5개 지역의 필드와 기능성 도시 공간에서 동선, 랜드마크, 포털, NPC·오브젝트 배치를 설계했습니다.")
bullet("층·구역·세부 맵 기준 약 40개 던전 레벨의 콘셉트와 동선을 설계하고 FBX 블록아웃과 Unity 목업으로 규모와 이동 흐름을 확인했습니다.")
bullet("필드 배틀맵 33개의 몬스터 스폰을 수정하고 전투 진입 위치와 이동 결과를 빌드에서 재검증했습니다.")
bullet("포털·스폰·월드·퀘스트 관련 Excel 데이터와 에디터 값, 빌드 결과를 대조했습니다.")
bullet("개발·아트·사운드 요청을 재사용·수정·신규 작업으로 구분하고 완료 조건과 반영 상태를 확인했습니다.")

paragraph("이포커스  |  산업부 기자  |  2020.09–2021.02", style="Heading 2")
bullet("이해관계자 인터뷰와 공개 자료의 교차 확인을 통해 사실관계를 기사로 구조화했습니다.")

paragraph("직무와 연결되는 역량", style="Heading 1")
bullet("게임 산업 이해: 모바일 MMORPG의 콘텐츠 제작·통합·검증 단계 경험")
bullet("협업과 요구사항 정리: 개발·아트·사운드 담당자별 작업 범위와 확인 기준 조율")
bullet("자료와 결과 검증: Excel 데이터, 에디터 설정, Unity 빌드 결과 대조")

paragraph("포트폴리오 및 검증 자료", style="Heading 1")
p = paragraph("게임 기획 사례와 구현 결과  ", after=3)
hyperlink(p, PORTFOLIO_URL, PORTFOLIO_URL)

doc.add_page_break()
paragraph("안성찬 자기소개서", style="Title")
p = paragraph("메가존클라우드 AWS Cloud Game Sales 지원", after=5)
p.runs[0].font.color.rgb = NAVY
p.runs[0].bold = True
p = paragraph("필수 질문  Trinity Values 중 하나를 선택하여 경험과 함께 기술", after=15)
p.runs[0].font.color.rgb = GRAY

paragraph("TOGETHER  Trust & Growth", style="Heading 1")
paragraph(
    "제가 선택한 Trinity Value는 TOGETHER의 Trust & Growth입니다. "
    "저는 협업의 신뢰가 요청을 전달하는 데서 끝나지 않고, 서로 같은 기준으로 결과를 확인할 때 쌓인다고 생각합니다."
)
paragraph(
    "모바일 MMORPG 레벨·콘텐츠 기획자로 일하며 필드 배틀맵 33개의 몬스터 스폰을 수정했습니다. "
    "스폰 데이터를 정리한 뒤 전투 진입 위치와 이동 결과를 Unity 빌드에서 다시 확인했습니다. "
    "개발·아트·사운드 담당자와 협업할 때에는 요청을 재사용, 수정, 신규 작업으로 구분하고 반영 상태를 확인했습니다. "
    "이 경험을 통해 각자의 업무 범위가 달라도 확인 기준을 함께 맞추는 일이 중요하다는 것을 배웠습니다."
)
paragraph(
    "클라우드 영업은 저에게 새로운 직무입니다. 게임 개발 현장에서 쌓은 이해를 바탕으로 게임사의 과제를 먼저 듣고, "
    "AWS 클라우드와 MSP 서비스 지식을 꾸준히 학습하겠습니다. 기술 조직과 제안 범위 및 확인할 내용을 정확히 맞추며 신뢰를 쌓겠습니다."
)

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(OUT)
print(OUT)
