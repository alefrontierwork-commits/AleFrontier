"""Build the verified midterm answer as a Korean A4 PDF."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from reportlab.graphics.shapes import Circle, Drawing, Line, PolyLine, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "output" / "pdf" / "bigdata_understanding_2026_midterm.pdf"
NETWORK_IMAGE = Path(
    r"C:\Users\ahnse\Downloads\export.시각화분석결과_20261010_2110.png"
)

pdfmetrics.registerFont(TTFont("Malgun", r"C:\Windows\Fonts\malgun.ttf"))
pdfmetrics.registerFont(TTFont("MalgunBold", r"C:\Windows\Fonts\malgunbd.ttf"))
pdfmetrics.registerFontFamily(
    "Malgun", normal="Malgun", bold="MalgunBold", italic="Malgun", boldItalic="MalgunBold"
)

INK = colors.HexColor("#17324D")
BLUE = colors.HexColor("#1C6DA4")
MUTED = colors.HexColor("#5D6C78")
PALE = colors.HexColor("#EEF4F7")
RED = colors.HexColor("#D23436")

STYLES = {
    "title": ParagraphStyle(
        "title", fontName="MalgunBold", fontSize=21, leading=30, textColor=INK, spaceAfter=10
    ),
    "subtitle": ParagraphStyle(
        "subtitle", fontName="Malgun", fontSize=10, leading=15, textColor=MUTED, spaceAfter=20
    ),
    "h1": ParagraphStyle(
        "h1", fontName="MalgunBold", fontSize=15, leading=23, textColor=INK, spaceBefore=12, spaceAfter=10
    ),
    "h2": ParagraphStyle(
        "h2", fontName="MalgunBold", fontSize=11, leading=18, textColor=BLUE, spaceBefore=11, spaceAfter=5
    ),
    "body": ParagraphStyle(
        "body", fontName="Malgun", fontSize=9.5, leading=16, textColor=colors.HexColor("#273947"),
        wordWrap="CJK", spaceAfter=7
    ),
    "small": ParagraphStyle(
        "small", fontName="Malgun", fontSize=8, leading=13, textColor=MUTED, wordWrap="CJK", spaceAfter=5
    ),
    "caption": ParagraphStyle(
        "caption", fontName="Malgun", fontSize=8.5, leading=14, textColor=MUTED,
        alignment=TA_CENTER, wordWrap="CJK", spaceBefore=6, spaceAfter=11
    ),
    "table": ParagraphStyle(
        "table", fontName="Malgun", fontSize=9, leading=14, textColor=INK, wordWrap="CJK"
    ),
}


def p(text: str, style: str = "body") -> Paragraph:
    return Paragraph(text, STYLES[style])


def monthly_chart() -> Drawing:
    # Values transcribed from BigKinds' monthly keyword trend on 2026-10-10.
    values = [
        0, 2, 1, 0, 0, 0, 3, 0, 1, 0, 2, 1, 0, 1, 3, 0, 3, 0, 3, 3,
        4, 4, 1, 1, 1, 1, 0, 10, 3, 0, 0, 2, 1, 0, 3, 4, 31, 4, 2, 1,
        2, 4, 4, 3, 11, 2, 11, 3, 3, 4, 6, 4, 3, 4, 2, 2, 4, 8, 6, 6, 0,
    ]
    months = [(2021 + (9 + i) // 12, (9 + i) % 12 + 1) for i in range(len(values))]
    assert len(values) == 61 and months[0] == (2021, 10) and months[-1] == (2026, 10)
    assert values[36] == 31

    width, height = 495, 225
    left, right, bottom, top = 32, 12, 28, 19
    plot_w, plot_h = width - left - right, height - bottom - top
    d = Drawing(width, height)
    d.add(Rect(0, 0, width, height, fillColor=colors.white, strokeColor=colors.HexColor("#CFDCE4")))
    for v in (0, 10, 20, 30):
        y = bottom + v / 35 * plot_h
        d.add(Line(left, y, width - right, y, strokeColor=colors.HexColor("#E1E8EC"), strokeWidth=0.6))
        d.add(String(left - 8, y - 3, str(v), fontName="Malgun", fontSize=7, textAnchor="end", fillColor=MUTED))
    for year in range(2022, 2027):
        i = months.index((year, 1))
        x = left + i / (len(values) - 1) * plot_w
        d.add(String(x, 8, str(year), fontName="Malgun", fontSize=8, textAnchor="middle", fillColor=MUTED))
    points = []
    for i, value in enumerate(values):
        x = left + i / (len(values) - 1) * plot_w
        y = bottom + value / 35 * plot_h
        points.extend((x, y))
    d.add(PolyLine(points, strokeColor=BLUE, strokeWidth=1.9))
    peak_x, peak_y = points[72], points[73]
    d.add(Circle(peak_x, peak_y, 4.3, fillColor=RED, strokeColor=colors.white, strokeWidth=1))
    d.add(String(peak_x + 8, peak_y + 4, "2024.10  31건", fontName="MalgunBold", fontSize=9, fillColor=RED))
    return d


def page_footer(canvas, doc):
    canvas.saveState()
    w, _ = A4
    canvas.setStrokeColor(colors.HexColor("#D3DFE6"))
    canvas.line(50, 43, w - 50, 43)
    canvas.setFont("Malgun", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(50, 28, "빅데이터의 이해와 활용 | 2026학년도 2학기 중간과제")
    canvas.drawRightString(w - 50, 28, str(doc.page))
    canvas.restoreState()


def source(label: str, url: str) -> Paragraph:
    return p(f'<b>{label}</b>  <link href="{url}" color="#1C6DA4">{url}</link>', "small")


def build() -> None:
    if not NETWORK_IMAGE.is_file():
        raise FileNotFoundError(NETWORK_IMAGE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT), pagesize=A4, rightMargin=50, leftMargin=50,
        topMargin=50, bottomMargin=59, title="빅데이터의 이해와 활용 중간과제 답안",
        author="", subject="웹 스크래핑과 오픈 API, 빅카인즈 뉴스 분석",
    )
    story = []
    story += [p("빅데이터의 이해와 활용", "title"), p("2026학년도 2학기 중간과제 답안 | 2026년 10월 10일 분석", "subtitle")]
    story += [p("1. 웹 스크래핑과 오픈 API 설명의 오류 및 수정", "h1")]
    story += [p("제시된 답변은 수집 방식의 안정성, 실시간성, 활용 사례를 지나치게 단정한다. 다음 네 부분을 바로잡는다.")]
    corrections = [
        ("① 스크래핑의 안정성과 적법성", "웹페이지의 HTML 구조가 달라지면 수집 코드도 수정해야 한다. 공개된 웹페이지라도 이용 조건, 저작권, 개인정보, 서버 부하 등을 검토해야 한다. 따라서 ‘반영구적으로 안정적이고 법적·윤리적 문제가 전혀 없다’는 설명은 틀리다."),
        ("② API의 실시간성", "API의 갱신 주기는 제공자가 정한다. 서울시는 지하철 실시간 도착정보를 오픈 API로 제공한다. 모든 API가 실시간인 것은 아니므로 개별 서비스의 갱신 주기와 지연을 확인해야 한다."),
        ("③ 공공기관의 API 활용", "인증키 신청이나 호출 한도는 있을 수 있지만, 그것이 공공기관의 API 활용을 어렵거나 불가능하게 만들지는 않는다. 서울 열린데이터광장은 이용 방법을 안내하고 교통정보 API를 제공한다."),
        ("④ 서울버스·공적 마스크 사례", "서울버스 개발자는 당시 버스정보사이트에 게시된 정보를 앱에 연결했다고 설명했다. 이 근거로 모든 민간 개발자가 밤마다 스크래핑했다고 단정할 수 없다. 2020년 공적 마스크 판매 정보는 정부가 오픈 API로 개방하여 민간 앱·웹에 제공한 사례다."),
    ]
    for heading, body in corrections:
        story.append(p(heading, "h2"))
        story.append(p(body))
    story += [
        p("수정한 답변", "h2"),
        p("웹 스크래핑은 웹페이지에 표시된 내용을 추출하고, 오픈 API는 제공자가 정한 요청 형식에 따라 구조화된 데이터를 받는다. 스크래핑은 페이지 구조 변경과 이용 조건에 영향을 받는다. API는 문서화된 필드와 호출 방식을 제공하며, 실시간 제공 여부는 서비스마다 다르다. 공공 교통정보 API는 이미 활용되고 있다. 서울버스 앱은 당시 버스정보사이트의 정보를 활용했고, 공적 마스크 앱은 정부가 개방한 API를 활용했다. 각 사례의 수집 방식과 주기를 근거 없이 일반화해서는 안 된다."),
        p("근거: 서울 열린데이터광장 API 이용방법·지하철 실시간 도착정보; 서울버스 개발자 인터뷰(K-공감, 2013); 정부 공적 마스크 정보개방 발표(2020). 상세 링크는 3쪽 참고문헌에 제시한다.", "small"),
        PageBreak(),
    ]

    story += [p("2. 빅카인즈 키워드 트렌드", "h1")]
    facts = [
        [p("검색 주제", "table"), p("소속 학과 ‘컴퓨터과학과’ + ‘일자리’", "table")],
        [p("검색식", "table"), p("‘컴퓨터과학과 AND 일자리’ 0건 → 사용자 승인 후 ‘컴퓨터과학 AND 일자리’로 확장", "table")],
        [p("기간 / 결과", "table"), p("2021.10.10~2026.10.10 / 검색 결과 194건", "table")],
    ]
    table = Table(facts, colWidths=[105, 390], hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), PALE),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CFDCE4")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 9),
        ("RIGHTPADDING", (0, 0), (-1, -1), 9),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story += [table, Spacer(1, 18), monthly_chart()]
    story += [p("그림 1. 빅카인즈 [키워드 트렌드] 월간 기사 건수(2026.10.10 조회값을 재시각화). 마지막 달은 진행 중인 달이다.", "caption")]
    story += [
        p("추이와 실제 사건", "h2"),
        p("2024년 10월에는 관련 기사가 31건으로 전후 월(각 4건)보다 크게 늘었다. 해당 월 검색 결과에는 10월 24~25일 열린 ‘2024 경기글로벌대전환포럼’ 기사가 여러 건 포함된다. 경기도 공식 발표에 따르면 이 포럼은 AI와 휴머노믹스를 다뤘고, ‘AI 시대, 산업구조와 일자리의 미래’ 세션이 열렸다. 따라서 포럼은 보도 급증을 설명하는 한 배경으로 볼 수 있다. 다만 31건 전체가 포럼에 관한 기사는 아니다."),
        p("해석의 한계", "h2"),
        p("그래프는 ‘컴퓨터과학과’가 아닌 확장 키워드 ‘컴퓨터과학’과 ‘일자리’가 함께 포함된 <b>뉴스 보도량</b>이다. 졸업생의 취업자 수나 실제 채용 공고 수를 뜻하지 않는다. 여러 언론사가 같은 사건을 보도한 기사도 각각 집계될 수 있다."),
        PageBreak(),
    ]

    story += [p("3. 관계도 분석과 의사결정 의견", "h1")]
    image = Image(str(NETWORK_IMAGE), width=495, height=495 * 420 / 697)
    story += [image, p("그림 2. 빅카인즈 [관계도 분석] 다운로드 원본 이미지(2026.10.10). 검색 결과 중 정확도 상위 100건, 기본 화면·가중치 7 이상.", "caption")]
    story += [
        p("노드와 연결 해석", "h2"),
        p("기본 화면에는 인물 1개, 장소 12개, 기관 11개, 키워드 14개가 표시되었다. 청록색은 장소, 파란색은 기관, 빨간색은 키워드다. ‘인공지능’, ‘미국’, ‘ChatGPT’, ‘오픈AI’, ‘구글’, ‘마이크로소프트’, ‘MIT’ 등이 보이며, 중심부의 여러 연결선은 이 개체명들이 검색 기사에서 함께 언급됐음을 보여준다. 연결은 기사 안의 동시 출현으로 해석해야 하며, 인과관계나 채용 규모를 증명하지 않는다."),
        p("주관적 비즈니스 의견", "h2"),
        p("컴퓨터과학 전공자가 일자리 관련 서비스를 기획한다면 AI 도구 사용 자체보다 결과 검증, 소프트웨어 설계, 데이터·보안 역량을 실제 프로젝트로 보여주는 방향을 우선하겠다. 이는 네트워크를 보고 세운 전략 가설이다. 실행 전에는 직무별 채용 공고와 수요 자료를 별도로 확인하겠다."),
        p("참고문헌", "h2"),
        source("서울 열린데이터광장, Open API 이용방법", "https://data.seoul.go.kr/together/guide/useGuide.do"),
        source("서울 열린데이터광장, 지하철 실시간 도착정보", "https://data.seoul.go.kr/dataList/31/literacyView.do"),
        source("K-공감, 서울버스 개발자 인터뷰(2013)", "https://gonggam.korea.kr/newsContentView.es?news_id=EBC6D401386A4203E0540021F662AC5F"),
        source("정책브리핑, 공적 마스크 정보개방(2020)", "https://www.korea.kr/news/policyNewsView.do?newsId=156379428"),
        source("경기도 뉴스포털, 경기글로벌대전환포럼(2024)", "https://gnews.gg.go.kr/news/news_detail.do?number=202410241431143237C052"),
        source("빅카인즈, 뉴스 검색·분석(2026.10.10 조회)", "https://www.bigkinds.or.kr/v2/news/search.do"),
    ]
    doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)
    print(OUTPUT)


if __name__ == "__main__":
    build()
