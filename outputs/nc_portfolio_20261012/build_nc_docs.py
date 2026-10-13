"""NC Horizon Steel Frontiers 컨텐츠 디자이너: 이력서 + 경력기술서 한 문서."""
import sys
from pathlib import Path
from docx import Document
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

OUT = Path(sys.argv[1])
TEAL = RGBColor(0x1E, 0x8C, 0x78)
GRAY = RGBColor(0x55, 0x5F, 0x66)
FONT = "Malgun Gothic"

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.8)
sec.top_margin, sec.bottom_margin = Cm(1.3), Cm(1.2)
st = doc.styles["Normal"]
st.font.name = FONT; st.font.size = Pt(9.2)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.paragraph_format.space_after = Pt(2); st.paragraph_format.space_before = Pt(0)
st.paragraph_format.line_spacing = 1.12


_pb = [False]


def run(p, t, size=None, bold=False, color=None):
    r = p.add_run(t); r.bold = bold
    r.font.name = FONT; r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    if size: r.font.size = Pt(size)
    if color is not None: r.font.color.rgb = color
    return r


def para(t="", size=None, bold=False, color=None, after=2, before=0, indent=None):
    p = doc.add_paragraph()
    if _pb[0]: p.paragraph_format.page_break_before = True; _pb[0] = False
    p.paragraph_format.space_after = Pt(after); p.paragraph_format.space_before = Pt(before)
    if indent: p.paragraph_format.left_indent = Cm(indent)
    if t: run(p, t, size, bold, color)
    return p


def rule(p):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); e = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "6"), ("space", "1"), ("color", "1E8C78")): e.set(qn("w:" + k), v)
    b.append(e); pPr.append(b)


def head(t, before=8):
    p = para(t, 11.5, True, TEAL, 3, before); rule(p); p.paragraph_format.keep_with_next = True; return p


def bullet(t, after=1.5):
    p = para(after=after, indent=.45); p.paragraph_format.first_line_indent = Cm(-.35)
    run(p, "•  " + t); return p


def labeled(label, body, after=3):
    p = para(after=after, indent=2.5); p.paragraph_format.first_line_indent = Cm(-2.5)
    run(p, label + "\t", bold=True, color=TEAL); run(p, body)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(2.5)); return p


def page_break():
    _pb[0] = True


def table(rows, widths):
    t = doc.add_table(rows=len(rows), cols=2); t.autofit = False
    for i, (a, b) in enumerate(rows):
        for j, (txt, w) in enumerate(zip((a, b), widths)):
            c = t.cell(i, j); c.width = Cm(w); c.text = ""
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
            run(p, txt, 9.2, bold=(j == 0), color=TEAL if j == 0 else None)
    return t


T = "NC [Horizon Steel Frontiers] 컨텐츠 디자이너 지원"

# ---------------- 1. 이력서 ----------------
para("이력서", 20, True, after=0)
para("안성찬  |  " + T, 11, False, GRAY, 3)
head("요약", 4)
para("모바일 MMORPG 거상M에서 5년간 5개 지역 필드와 약 40개 던전을 Unity에서 블록아웃·포털·스폰까지 구성하고, 퀘스트 구현과 사운드 적용, Excel 데이터 작성, 빌드 검수까지 직접 수행했습니다. "
     "더 넓은 월드의 콘텐츠 배치를 다뤄 보고자 UE5로 12×12km 오픈월드 Ash City를 개인 프로젝트(실무 경력 아님, AI 도구 보조)로 설계했습니다.")
head("경력")
p = para(after=1); run(p, "KATKIT", 10.5, True); run(p, "  |  거상M(모바일 MMORPG) 기획팀 · 레벨 디자인    2021.03 ~ 2026.03", 9.5, color=GRAY)
para("개발·통합·테스트·폴리싱 단계 참여, 클로즈 베타 직전까지", 9, color=GRAY, after=2)
for t in [
    "5개 지역 필드와 약 40개 던전(층·구역·세부 맵 합산)의 콘셉트·동선·FBX 블록아웃·포털·스폰 구성과 빌드 검증",
    "필드 배틀맵 33개 스폰 수정, 배틀맵 선택 규칙·포털 입출구 구조 관리",
    "월드·맵·스폰·퀘스트·사운드 계열 Excel 데이터 작성·수정, 에디터 값과 Excel 대조",
    "퀘스트 조건·NPC·대화·보상·종료 노드를 대조하고 빌드에서 수락부터 완료까지 확인, 대사 음성·BGM·환경음 적용",
    "상업 거점을 4개 구역으로 진단해 삭제·이동·추가 항목으로 분류하고 아트·사운드 요청과 반영 검수",
    "전투 사망·전멸 패널티 규칙 문서 작성, 원작 스킬 404개의 시전 대상·범위·효과 유형 분류, 스탯·전투 공식 기획서 검토·테이블 입력·구현 확인 참여",
]: bullet(t)
p = para(after=1, before=5); run(p, "이포커스", 10.5, True); run(p, "  |  산업부 기자    2020.09 ~ 2021.02", 9.5, color=GRAY)
bullet("이해관계자 인터뷰와 사실관계 교차 확인, 복잡한 정보를 마감 내 기사로 구조화")
head("개인 제작 (실무 경력 아님)")
bullet("Ash City: UE 5.7 오픈월드 블록아웃. 12×12km, 서·동 두 세력의 랜드마크 20곳과 8자 고속도로를 배치하고 접근로를 검증 (규칙·세계관·설계 판단은 본인, 지오메트리·UE Python은 AI 도구 보조, 포트폴리오 4~11쪽)")
bullet("성장·재화 수급 모델 시뮬레이션, 수집형 RPG 합성·육성 규칙과 필드 HUD 동작 규칙 기획안")
head("도구")
labeled("기획·데이터", "Excel, XML·JSON 구조, 사내 퀘스트 노드 도구, PowerPoint")
labeled("엔진", "Unity Editor (실무), UE5 (개인 학습·프로토타입), Blender(FBX 블록아웃)")
labeled("협업·분석", "Git, Notion, Jira / SQL, Python, Claude Code")
head("학력 · 교육 · 기본 정보")
labeled("학력", "서인천 고등학교 졸업 / 한국방송통신대학교 재학 (컴퓨터과학, 통계학)", 1.5)
labeled("교육", "Epic Games Game Design 과정, Google AI Essentials 이수 (2026.03 ~ 2026.04)", 1.5)
labeled("연락처", "010-6391-5699  |  as_j560@naver.com  |  병역필 (보충역 제대)")
page_break()


IMG = Path(__file__).parent / "doc_images"
GRAYC = RGBColor(0x6B, 0x75, 0x7C)


def _nob(cell):
    pass


def figrow(items, gap=0.0):
    """items: [(file, width_cm, caption)] 한 줄에 이미지+캡션. 캡션은 이미지 폭에 맞춘다."""
    t = doc.add_table(rows=1, cols=len(items)); t.autofit = False
    for c, (f, w, cap) in zip(t.rows[0].cells, items):
        c.width = Cm(w + 0.2)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
        p.add_run().add_picture(str(IMG / f), width=Cm(w))
        q = c.add_paragraph(); q.paragraph_format.space_after = Pt(0)
        run(q, cap, 7.6, color=GRAYC)
    para(after=2)
    return t


def side(file, w, rows, widths_text):
    """왼쪽 이미지(+캡션 없음), 오른쪽 라벨 표."""
    t = doc.add_table(rows=1, cols=2); t.autofit = False
    l, r = t.rows[0].cells
    l.width = Cm(w + 0.3); r.width = Cm(17.4 - w - 0.3)
    l.paragraphs[0].add_run().add_picture(str(IMG / file), width=Cm(w))
    first = True
    for lab, body in rows:
        p = r.paragraphs[0] if first else r.add_paragraph(); first = False
        p.paragraph_format.space_after = Pt(3)
        run(p, lab + "  ", 9, True, TEAL); run(p, body, 9)
    para(after=2)
    return t

# ---------------- 2. 경력기술서 ----------------
para("경력기술서", 20, True, after=0)
para("안성찬  |  " + T, 11, False, GRAY, 3)
head("프로젝트 개요", 4)
table([
    ("회사·기간", "KATKIT  |  2021.03 ~ 2026.03"),
    ("프로젝트", "거상M (모바일 MMORPG)  |  개발·통합·테스트·폴리싱 단계, 클로즈 베타 직전까지 참여"),
    ("직무", "기획팀 레벨 디자인 (퀘스트 구현·사운드 적용 포함)"),
    ("제작 범위", "5개 지역 필드, 층·구역·세부 맵 기준 약 40개 던전, 필드 배틀맵 33개 스폰 수정"),
    ("주요 도구", "Unity, Excel, FBX 블록아웃, 사내 퀘스트 노드 도구"),
], (2.8, 14.6))
para("이미지는 두 종류입니다. 실제 작업물(블록아웃·목업·구현 참고 화면)과, 설계 의도를 보이기 위해 다시 그린 공개용 재구성 이미지(실제 게임 화면 아님)이며 각 캡션에 구분해 적었습니다. 사내 명칭·좌표·수치는 비식별 처리했습니다.", 8.6, color=GRAY, after=2, before=3)

head("1. 월드 콘텐츠 제작: 필드·던전 (공고: 오픈 월드 환경을 구성하는 컨텐츠 디자인)")
labeled("제작 순서", "콘셉트 문서 → 동선 → FBX 블록아웃 → 오브젝트 요구 → 포털·스폰 → 미니맵·내비메시 → 빌드 검증 순서를 약 40개 던전(층·구역·세부 맵 합산)과 5개 필드에 반복 적용했습니다.")
para("산악 던전: 블록아웃에서 완성 형태까지", 9.6, True, after=1, before=2).paragraph_format.keep_with_next = True
figrow([("dungeon_blockout.jpg", 8.4, "실제 작업물 | 직접 제작한 FBX 블록아웃. 동선·규모·입출구를 검증"),
        ("dungeon_recon.jpg", 8.4, "공개용 재구성 | 같은 설계 구조에 절벽·식생·시야 랜드마크를 반영한 완성 형태 (실제 게임 화면 아님)")])
labeled("직접 수행", "구역 콘셉트, 동선과 공간 규모, FBX 블록아웃, 배틀맵 규모별 제작, 수정 요청. 최종 배경 리소스와 이펙트는 아트, 기능 구현은 개발이 담당했습니다.")
labeled("확인 결과", "입구·출구 연결, 이동 가능 범위, 충돌, 포털, 몬스터 스폰, 미니맵·내비메시를 빌드에서 확인했습니다. 블록아웃은 제작 전에 동선·규모·오브젝트 조건을 합의하고 수정 비용을 낮추는 의사소통 도구였습니다.")
para("냉대 산림 기후권 필드", 9.6, True, after=1, before=2).paragraph_format.keep_with_next = True
side("field_recon.jpg", 6.4, [
    ("설계 범위", "필드 구조, 이동 동선, 지형·식생 구획, 거점·랜드마크·포털·몬스터 배치. 5개 필드 중 넓은 공간의 이동 흐름과 지역 식별 기준을 설계한 대표 사례입니다."),
    ("핵심 판단", "중앙 연결부와 외곽 분기를 조합해 장거리 이동 중 선택 지점을 반복적으로 제공했습니다."),
    ("구현·검증", "자연 장벽과 고저차로 경계를 만들고 식생 밀도와 랜드마크로 구역을 식별하게 했습니다. Excel 기획 기준을 Unity 목업에 반영한 뒤 포털·몬스터·퀘스트 이동 흐름을 함께 확인했습니다."),
    ("이미지", "설계 원칙을 바탕으로 제작한 공개용 재구성 이미지입니다. 실제 게임 화면과 원본 맵이 아닙니다."),
], None)
para("상업 거점 개편", 9.6, True, after=1, before=2).paragraph_format.keep_with_next = True
figrow([("hub_mockup.jpg", 8.4, "실제 작업물 | 초기 Unity/Blender 목업. 내부 명칭과 수치는 비식별 처리"),
        ("hub_impl.jpg", 8.4, "실제 구현 참고 화면 | 구역·동선·오브젝트 반영 상태")])
labeled("문제·판단", "어둡고 기능 NPC가 분산된 완성 맵을 폐기하지 않고, 중앙을 기준으로 4개 구역(중앙 거래·체류 / 기능 NPC 접근 / 생활·연출 / 외곽 진입·랜드마크)으로 나눠 건물·NPC·프랍·연출을 삭제·이동·추가 항목으로 분류했습니다.")
labeled("결과", "구역 진단, 배치안, 아트 베리에이션·애니메이션 요청, 기능 위치와 검수 기준을 작성하고 구역별 검수표 하나로 연결했습니다. 아트 신규 제작 범위를 줄이도록 재사용·베리에이션·신규 항목을 구분했습니다.")

head("2. 데이터 구조화 (공고: 콘텐츠를 구조화하고 데이터 작업까지)")
labeled("테이블", "월드·맵·날씨·사운드·퀘스트·스폰 계열 Excel 데이터를 작성·수정하고, 에디터 값과 Excel의 현재 맵·이동 대상·입출구 조건을 대조했습니다.")
labeled("배틀맵", "몬스터 수와 지역 조건에 따라 배틀맵 후보와 우선순위를 정하는 선택 규칙과 포털 입출구 범위를 관리했습니다. 필드 배틀맵 33개의 스폰을 수정하고 몬스터 위치와 전투 진입 상태를 다시 확인했습니다.")
labeled("규칙 문서", "전투 사망·전멸 규칙(필드·필드 던전은 사망 없음, 토벌 배틀은 전용 패널티, 일반 배틀은 근처 의원 이동)을 문서로 작성하고, 원작 스킬 404개를 시전 대상·범위·효과 유형으로 분류했습니다. 스탯·전투 공식은 검토·테이블 입력·구현 확인에 참여했고 공식 설계는 팀 작업입니다.")
figrow([("flow_battle.jpg", 8.4, "비식별 도식 | 반복 전투 공간의 포털·스폰 검증 흐름. 내부 코드·좌표·테이블 값 제거"),
        ("flow_quest.jpg", 8.4, "비식별 도식 | 퀘스트·대사·데이터 구현 흐름. 실제 코드·NPC·보상·텍스트 키·노드 속성 제거")])
labeled("정합성", "퀘스트의 선행 조건·시작/종료 NPC·대화 키·목표·보상 코드를 데이터·노드·공간 3축으로 대조해 코드 불일치, 조건 누락, 종료 노드 누락을 예방했습니다.")

head("3. 구현·검수·협업 (공고: 최종 데이터 조립, 테스트와 폴리싱, 유관 부서 협업)")
labeled("퀘스트", "수락·조건 → 진행·대사 → 목표·체크 → 완료·보상 단계로 나눠 노드와 데이터를 연결하고, 빌드에서 수락부터 완료까지 직접 진행해 끊기는 지점을 찾았습니다. 대사 음성·BGM·환경음을 게임 내 위치·조건에 적용하고 재생을 확인했습니다.")
labeled("협업", "개발에는 기능 조건·재현 절차·수정 위치를, 아트에는 재사용·베리에이션·신규 구분을, 사운드에는 적용 위치와 조건을 전달하고 결과를 검수했습니다.")

head("4. 개인 제작: Ash City 오픈월드 (실무 경력 아님, 지오메트리·UE Python은 AI 도구 보조)")
para("더 넓은 월드에서 콘텐츠 배치와 경로를 설계해 보려고 UE 5.7에서 오픈월드 블록아웃을 만들었습니다. 규칙·세계관·설계 판단은 제가 정했고, 지오메트리 생성과 UE Python은 AI 도구의 도움을 받았습니다.", after=3).paragraph_format.keep_with_next = True
side("ashcity_map.jpg", 6.6, [
    ("규모", "12×12km 단일 레벨에 서쪽(생체·유전공학)과 동쪽(로봇·사이버네틱스) 두 세력의 랜드마크 각 10곳, 총 20곳과 31.5km 8자 순환 고속도로를 배치했습니다."),
    ("경로 설계", "각 진영의 최종 거점까지 짧고 강한 정면 경로(3.7~3.8km)와 약한 군소 세력 경유지를 거치는 우회 경로(6.8~7.1km)를 나눠 설계했습니다. 길이는 설계 중심선 기준이고 보상 차이는 정해지지 않았습니다."),
    ("검증", "충돌 경로 5,783건·신규 접근로 1,578건·외곽 ray 468건을 통과했고, 에디터 PIE 보행 13/13 지점에서 접지를 유지했습니다. 전체 월드 완주 검증은 아닙니다."),
    ("이미지", "설계 배치도입니다. 거점 위치와 이름은 설계 제안이며 확정 전입니다."),
], None)

head("5. 업무 범위")
para("직접 수행은 던전·필드·배틀맵 설계, Unity 배치, Excel 데이터, 퀘스트 노드, 사운드 적용, 규칙 문서, 빌드 검수이고 전투 공식은 참여입니다. "
     "엔진 실무는 Unity이며 Unreal Engine과 비주얼 스크립트는 실무 경험이 없고, Ash City는 개인 프로젝트입니다.", after=2)

doc.save(OUT)
print(OUT)
