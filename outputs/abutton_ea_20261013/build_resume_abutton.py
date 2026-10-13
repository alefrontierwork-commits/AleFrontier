"""에이버튼 Project EA 레벨 디자이너: 이력서 + 경력기술서 한 문서."""
import sys
from pathlib import Path
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

OUT = Path(sys.argv[1])
IMG = Path(__file__).parent.parent / "77st_ld_20261012" / "doc_images"
MY = Path(__file__).parent / "doc_images"
TEAL = RGBColor(0x1E, 0x8C, 0x78)
GRAY = RGBColor(0x55, 0x5F, 0x66)
GRAYC = RGBColor(0x6B, 0x75, 0x7C)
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


def table(rows, widths):
    t = doc.add_table(rows=len(rows), cols=2); t.autofit = False
    for i, (a, b) in enumerate(rows):
        for j, (txt, w) in enumerate(zip((a, b), widths)):
            c = t.cell(i, j); c.width = Cm(w); c.text = ""
            p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
            run(p, txt, 9.2, bold=(j == 0), color=TEAL if j == 0 else None)
    return t


def figrow(items):
    t = doc.add_table(rows=1, cols=len(items)); t.autofit = False
    for c, (f, w, cap) in zip(t.rows[0].cells, items):
        c.width = Cm(w + 0.2)
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
        p.add_run().add_picture(str(IMG / f if not str(f).startswith('@') else MY / f[1:]), width=Cm(w))
        q = c.add_paragraph(); q.paragraph_format.space_after = Pt(0)
        run(q, cap, 7.6, color=GRAYC)
    para(after=2)


T = "에이버튼 [Project EA] 레벨 디자이너 지원"

# ---------------- 1. 이력서 ----------------
para("이력서", 20, True, after=0)
para("안성찬  |  " + T, 11, False, GRAY, 1)
para("포트폴리오  " + "https://app.notion.com/p/3e7ae94086248150bb3bd92c5f2640b7", 9, False, GRAY, 3)
head("요약", 4)
para("모바일 MMORPG 거상M에서 5년간 5개 지역 필드와 약 40개 던전(층·구역·세부 맵 합산)의 동선·FBX 블록아웃·포털·스폰을 구성하고, 몬스터·오브젝트 배치와 빌드 검수까지 직접 수행했습니다. "
     "플레이어의 판단이 어디서 생기는지(조우 시점, 시야 전환, 선택 분기)를 먼저 정하고 블록아웃으로 검증하는 방식으로 일해 왔습니다. 엔진 실무는 Unity이며, UE5는 개인 프로젝트로 블록아웃 맵 3종과 한 런 던전 프로토타입을 만들었고 블루프린트 실무 경험은 없습니다.")
head("경력")
p = para(after=1); run(p, "KATKIT", 10.5, True); run(p, "  |  거상M(모바일 MMORPG) 기획팀 · 레벨 디자인    2021.03 ~ 2026.03", 9.5, color=GRAY)
para("개발·통합·테스트·폴리싱 단계 참여, 클로즈 베타 직전까지", 9, color=GRAY, after=2)
for t in [
    "약 40개 던전(층·구역·세부 맵 합산)의 콘셉트·동선·FBX 블록아웃·몬스터 스폰·포털 구성과 빌드 검증을 같은 순서로 반복 제작",
    "바닥·벽·프랍 세 요소의 조합 규칙(블록·코너 규격, 통로 폭, 벽 높이 고정)을 문서로 정리해 모듈형으로 던전 제작",
    "던전 오브젝트를 기존 활용·타입 참고 신규·던전 고유 신규로 구분해 블록아웃과 함께 요청하고 반영 결과를 항목별 확인",
    "5개 지역 필드(기후·식생이 다른)와 상업 거점의 동선·랜드마크·포털·NPC·오브젝트 배치, 필드 배틀맵 33개의 스폰 수정",
    "개발·아트·사운드 수정 요청서 작성과 반영 확인, 미니맵·내비메시·충돌·이동·표시 폴리싱",
    "월드·맵·스폰·퀘스트·사운드 계열 Excel 데이터 작성과 에디터 값 대조, 퀘스트 노드 구현과 수락~완료 빌드 검증",
]: bullet(t)
p = para(after=1, before=5); run(p, "이포커스", 10.5, True); run(p, "  |  산업부 기자    2020.09 ~ 2021.02", 9.5, color=GRAY)
bullet("이해관계자 인터뷰와 사실관계 교차 확인, 복잡한 정보를 마감 내 기사로 구조화")
head("개인 제작 (실무 경력 아님)")
bullet("Relay Outpost: UE 5.7 협곡 입구→중앙 방어→서쪽 출구 구조의 76×98m 블록아웃 맵. Blender 173메시를 FBX로 내보내 UE 맵에 반영하고 재열기 확인 (이동·전투는 미구현, 설계는 본인, 생성 스크립트는 AI 도구 보조)")
bullet("Ash City: UE 5.7 12×12km 오픈월드 블록아웃. 랜드마크 20곳과 접근 경로를 설계하고 에디터 PIE 보행 13/13 지점 접지 확인 (설계는 본인, 지오메트리·UE Python은 AI 도구 보조)")
bullet("제로 개조소(던전 레벨 디자인 제안): 허브+네 작업실+최종실, 문양 4개 해금 구조의 한 런 던전. 방 순서에 따른 긴장 곡선, 방 슬롯·단말기·공략 순서 조합(24×16=384배치), 모듈 키트를 설계하고 UE 5.7 맵에서 상태 전이를 자동화로 확인 (직접 만든 블루프린트 없음, C++·배치 스크립트는 AI 도구 보조, 연속 수동 완주 영상·외부 플레이테스트는 미실시)")
head("도구")
labeled("엔진·레벨", "Unity Editor (실무), UE5 레벨 에디터 (개인 프로젝트), Blender·FBX 블록아웃")
labeled("기획·데이터", "Excel, XML·JSON 구조, 사내 퀘스트 노드 도구, PowerPoint")
labeled("협업·AI", "Git, Notion, Jira, Claude Code, Codex")
head("학력 · 교육 · 기본 정보")
labeled("학력", "서인천 고등학교 졸업 / 한국방송통신대학교 재학 (컴퓨터과학, 통계학)", 1.5)
labeled("교육", "Epic Games Game Design 과정, Google AI Essentials 이수 (2026.03 ~ 2026.04)", 1.5)
labeled("연락처", "010-6391-5699  |  as_j560@naver.com  |  병역필 (보충역 제대)")
_pb[0] = True

# ---------------- 2. 경력기술서 ----------------
para("경력기술서", 20, True, after=0)
para("안성찬  |  " + T, 11, False, GRAY, 3)
head("프로젝트 개요", 4)
table([
    ("회사·기간", "KATKIT  |  2021.03 ~ 2026.03"),
    ("프로젝트", "거상M (모바일 MMORPG)  |  개발·통합·테스트·폴리싱 단계, 클로즈 베타 직전까지 참여 (정식 출시 전, 라이브 서비스 경험은 없습니다)"),
    ("직무", "기획팀 레벨 디자인 (퀘스트 구현·사운드 적용 포함)"),
    ("제작 범위", "5개 지역 필드, 층·구역·세부 맵 기준 약 40개 던전, 필드 배틀맵 33개 스폰 수정"),
    ("주요 도구", "Unity, Excel, FBX 블록아웃, 사내 퀘스트 노드 도구"),
], (2.8, 14.6))
para("이미지는 실제 작업물(블록아웃·목업·구현 참고 화면)과, 설계 의도를 보이기 위해 다시 그린 공개용 재구성 이미지(실제 게임 화면 아님)로 나뉘며 캡션에 구분해 적었습니다. 사내 명칭·좌표·수치는 비식별 처리했습니다.", 8.6, color=GRAY, after=2, before=3)

head("1. 던전 레벨 설계 (공고: 맵 구조·동선·플레이 흐름, 블록아웃)")
labeled("제작 순서", "콘셉트 → 동선 → FBX 블록아웃 → 오브젝트 요구 → 포털·스폰 → 미니맵·내비메시 → 빌드 검증을 약 40개 던전에 반복 적용했습니다.")
figrow([("dungeon_blockout.jpg", 8.4, "실제 작업물 | 직접 제작한 FBX 블록아웃. 동선·규모·입출구를 검증"),
        ("dungeon_recon.jpg", 8.4, "공개용 재구성 | 같은 설계 구조에 절벽·식생·시야 랜드마크를 반영한 완성 형태 (실제 게임 화면 아님)")])
labeled("설계 기준", "입구–탐색–전투–출구 흐름, 시야 전환, 구역별 폭과 길이, 오브젝트 배치 여유. 블록아웃은 제작 전에 동선·규모·오브젝트 조건을 합의하고 수정 비용을 낮추는 도구였습니다.")
labeled("모듈 규칙", "돌산 던전에서 바닥·벽·프랍의 조합으로 만드는 원칙을 문서로 정리했습니다. 블록(10×10×4)과 코너·미니(5×5×4) 규격, 통로 폭 2타일, 벽 높이 4 고정으로 이음새 없이 연결했습니다.")
labeled("직접 수행", "구역 콘셉트, 동선과 공간 규모, FBX 블록아웃, 배틀맵 규모별 제작, 수정 요청. 최종 배경 리소스와 이펙트는 아트, 기능 구현은 개발이 담당했습니다.")
labeled("확인 결과", "입구·출구 연결, 이동 가능 범위, 충돌, 포털, 몬스터 스폰, 미니맵·내비메시를 빌드에서 확인했습니다.")

head("2. 반복 제작과 협업 (공고: 배경 아티스트와의 협업, 반복 플레이 콘텐츠)")
labeled("리소스 요청", "던전 오브젝트를 기존 리소스 활용·다른 타입 참고 신규·던전 고유 신규로 나눠 요청했습니다. 프랍은 블록아웃으로 크기와 형태를 먼저 전달하고 리소스 리스트에 반영됐는지 항목별로 확인했습니다.")
labeled("반복 기준", "약 40이라는 수는 하나의 던전명이 아니라 층·구역·세부 맵 단위의 레벨 제작 범위를 합산한 값입니다. 같은 문서와 검수 순서를 후속 던전에도 적용하고, 스폰 수정 후 몬스터 위치와 전투 진입 상태를 다시 확인했습니다.")
labeled("협업", "개발에는 기능 조건·재현 절차·수정 위치를, 아트에는 재사용·베리에이션·신규 구분을, 사운드에는 적용 위치와 조건을 전달하고 결과를 검수했습니다.")
figrow([("flow_battle.jpg", 8.4, "비식별 도식 | 반복 전투 공간의 포털·스폰 검증 흐름. 내부 코드·좌표·테이블 값 제거"),
        ("flow_quest.jpg", 8.4, "비식별 도식 | 퀘스트·대사·데이터 구현 흐름. 실제 코드·NPC·보상·텍스트 키 제거")])

head("3. 필드·거점 공간 (공고: 플레이어에게 의미 있는 선택지를 제공하는 공간)")
labeled("필드", "5개 지역 필드의 구조·동선·지형·식생 구획·랜드마크·포털·몬스터 배치를 설계했습니다. 중앙 연결부와 외곽 분기를 조합해 장거리 이동 중 선택 지점을 반복적으로 제공했습니다.")
figrow([("field_recon.jpg", 5.6, "공개용 재구성 | 냉대 산림 필드 설계 원칙 (실제 게임 화면 아님)"),
        ("hub_mockup.jpg", 5.6, "실제 작업물 | 상업 거점 초기 목업"),
        ("hub_impl.jpg", 5.6, "실제 구현 참고 화면")])
labeled("거점 개편", "어둡고 기능 NPC가 분산된 완성 맵을 폐기하지 않고, 4개 구역으로 나눠 건물·NPC·프랍·연출을 삭제·이동·추가 항목으로 분류했습니다. 구역별 검수표 하나로 아트 요청과 반영 결과를 연결했습니다.")
labeled("데이터", "월드·맵·날씨·사운드·퀘스트·스폰 계열 Excel 데이터를 작성하고 에디터 값과 대조했습니다. 몬스터 수와 지역 조건에 따른 배틀맵 선택 규칙과 포털 입출구 범위를 관리했습니다.")

head("4. 개인 제작: UE5 블록아웃 (실무 경력 아님, 지오메트리 생성·UE Python은 AI 도구 보조)")
para("UE5에서 레벨 에디터로 공간을 다뤄 보려고 만든 개인 프로젝트입니다. 공간 구조와 배치 판단은 제가 정했고, Blender 지오메트리 생성과 UE Python 가져오기 스크립트는 AI 도구의 도움을 받았습니다. 블루프린트로 구현한 게임플레이는 없습니다.", after=3).paragraph_format.keep_with_next = True
figrow([("outpost_overview.jpg", 5.2, "Blender 렌더 | Relay Outpost 76×98m 블록아웃 (UE 화면 아님)"),
        ("outpost_topview.jpg", 4.5, "Blender 렌더 | 탑뷰 동선: 협곡 진입→중앙 방어→서쪽 출구"),
        ("ashcity_map.jpg", 6.2, "설계 배치도 | Ash City 12×12km, 거점은 설계 제안")])
labeled("Relay Outpost", "남쪽 협곡 입구, 중앙 릴레이와 낮은 엄폐(1.05m)·높은 엄폐(1.7m), 서쪽 출구 게이트로 이어지는 구조입니다. 7개 FBX 묶음을 UE 5.7 맵에 반영하고 크기(7600×9800cm)와 재열기를 확인했습니다. 이동·충돌 보행과 전투 간격은 아직 검증하지 않았습니다.")
labeled("Ash City", "12×12km 단일 레벨에 두 세력의 랜드마크 20곳과 고속도로를 배치하고 접근로 5,783건을 검사했으며, 에디터 PIE 보행 13/13 지점에서 접지를 유지했습니다. 전체 완주·전투·성능 검증은 아닙니다.")
labeled("제로 개조소", "던전 레벨 디자인 개인 제안(20쪽): 허브에서 네 작업실을 거쳐 문양 4개로 최종 출고실을 여는 한 런 던전. 방 순서별 페이싱 곡선, 방 슬롯·단말기 위치·공략 순서 조합(24×16=384배치), 셸 규격 기반 모듈 키트, 플레이 화면을 보고 고친 4건을 정리했습니다. UE 5.7 맵에서 문양 획득부터 최종실 해금까지의 상태 전이를 자동화로 확인했으나 직접 만든 블루프린트는 없고, 연속 수동 완주 영상과 외부 플레이테스트는 아직 없습니다. 수치는 모두 [제안] 시작값입니다.")

figrow([("@c_zero_concept.png", 5.6, "AI 생성 환경 콘셉트 | 제로 개조소 (실제 게임 화면 아님)"),
        ("@c_zero_pacing.png", 5.6, "설계 자료 | 클리어 순서별 적 수와 긴장 곡선 (제안 시작값)"),
        ("@c_zero_ue.png", 5.6, "UE 5.7 실행 맵 | 문양 획득·최종실 해금 상태 (개인 제작)")])
labeled("발전시설", "UE 5.7 그레이박스로 동선·조우를 먼저 확인하고 그 위에 테마와 적 역할을 올린 개인 레벨입니다. 목표 시설은 먼저 보이게 하고 도달은 좌우 분기와 재합류를 거치게 했으며, 깊이 들어갈수록 강한 적 3종(6·4·2)을 배치했습니다. 6구역 중 1구역만 시각 프로토타입이고 적은 리깅 전 정적 모델입니다(모델·배치 스크립트는 AI 도구 보조).")
figrow([("@c_pf_overview.png", 8.4, "UE 5.7 개인 제작 | 발전시설 1구역 전경 (상용 프로젝트 화면 아님)")])

head("5. 전투 분석과 몬스터 설계 (공고: 하드코어 액션, 도전 경험 설계 / 개인 프로젝트)")
labeled("분석", "귀무자 Way of the Sword 첫 보스 사사키 간류를 직접 플레이하고 영상을 0.1초 단위로 분석했습니다. 막기 불가 점프 공격을 막으려다 세 번 맞았고, 영상에서 회피 키 아이콘이 도약 0.3초 전에 떠 있었으며 아이콘에서 타격까지 약 0.9초로 시간은 충분했습니다. 놓친 이유는 아이콘이 화면 폭의 1.3% 정도로 작고 보스 몸과 겹쳤기 때문이었습니다.")
figrow([("@onimusha_1.jpg", 7.8, "직접 플레이 화면 | 27.2s 보스 몸에 회피(Space) 키 아이콘 표시"),
        ("@onimusha_2.jpg", 7.8, "직접 플레이 화면 | 27.5s 도약 시작, 여기서부터 모션이 바뀜")])
figrow([("@onimusha_3.jpg", 7.8, "직접 플레이 화면 | 28.1s 착지 타격, 막기 중 피격"),
        ("@onimusha_4.jpg", 7.8, "직접 플레이 화면 | 1:02 2페이즈 전환 연출 (흑빛 얼굴·붉은 체력바)")])
figrow([("@combat_footage_timeline.png", 10.0, "직접 플레이 영상 분석 | 회피 아이콘(27.2s)→도약(27.5s)→타격(28.1s) 타임라인")])
labeled("설계 규칙", "분석에서 뽑은 규칙 4개: ① 대응이 다르면 모습도 다르게 ② 공격마다 정답은 하나 ③ 잘 싸우면 선택지가 늘어난다 ④ 페이즈 전환은 겉모습으로.")
labeled("적용", "개인 프로젝트의 변이체 몬스터 '잔향'에 적용했습니다. 막기 불가 공격 3종은 몸·무기 전체를 붉게 발광시키고 예고를 18프레임(0.6초) 이상, 일반 공격은 12프레임 이상으로 두며, 마지막 판정 뒤에는 반격 기회를 15프레임 이상 남겼습니다. 패턴 6개를 UE5 Montage/Notify 구간으로 명세하고 규칙 검사 스크립트로 판정 8개가 모두 통과하는 것까지 확인했습니다.")
labeled("한계", "UE5 Montage/Notify 구성은 설계 명세이며 구현·플레이 검증은 하지 않았습니다. 실무 엔진은 Unity이고 하드코어 액션 출시 경험은 없습니다.")

head("6. 공고 요건과의 대응")
table([
    ("게임 레벨 디자인 실무 5년 이상 (필수)", "충족. KATKIT 2021.03~2026.03, 모바일 MMORPG 필드 5개·던전 약 40개(층·구역·세부 맵 합산)의 블록아웃·동선·스폰·검증. 클로즈 베타 직전까지 참여했고 라이브·콘솔 출시 경험은 없습니다."),
    ("UE 블록아웃·월드 제작 (담당 업무)", "부분 충족. 실무 엔진은 Unity(FBX 블록아웃). UE 5.7은 개인 프로젝트 3종(Relay Outpost, Ash City 12×12km 오픈월드 블록아웃, 제로 개조소 던전)으로 레벨 에디터 작업을 해 보았고 블루프린트 구현 경험은 없습니다."),
    ("탐험 구조·난이도 설계 (담당 업무)", "필드의 선택 지점 설계, 던전 입구–탐색–전투–출구 흐름, 제로 개조소의 방 순서별 긴장 곡선(1회 여유 → 2~4번째 방 위험 누적 → 결전)."),
    ("피드백 반영·반복 테스트 (필수)", "구역별 검수표로 수정 요청과 반영을 항목별 확인, 플레이 화면을 보고 고친 사례 4건(제로 개조소 이터레이션 기록)과 Unity 플레이어블의 구현값·플레이 결과 분리 기록."),
    ("3D 레벨 디자인·포트폴리오 (우대)", "3D 블록아웃 경력과 UE 5.7 개인 프로젝트를 포트폴리오에 정리했습니다."),
    ("다크 판타지·하드코어 액션 (우대)", "귀무자 Way of the Sword 등 하드코어 액션을 직접 플레이하며 보스전을 영상 프레임 단위로 분석했습니다(첫 보스 사사키 간류: 막기 불가 점프 공격의 회피 아이콘~타격 0.9초, 세 번 맞은 원인은 아이콘의 크기·위치). 여기서 뽑은 규칙 4개로 몬스터 '잔향'의 전투 AI와 UE5 몽타주 타이밍을 명세했습니다(개인 프로젝트, 노션 포트폴리오 COMBAT). 업무 경력은 MMORPG이며 하드코어 액션 출시 경험은 없습니다."),
], (5.4, 12.0))
doc.save(OUT)
print(OUT)
