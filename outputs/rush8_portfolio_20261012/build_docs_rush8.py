"""Rush8 에버플래닛 Junior MMORPG 게임 기획자: 슈퍼캣 수정본 docx 2종을 복사해 문구만 교체.
사용: python build_docs_rush8.py <슈퍼캣_이력서.docx> <슈퍼캣_경력기술서.docx> <출력폴더>
"""
import copy
import sys
from pathlib import Path
from docx import Document

RESUME_SRC, CAREER_SRC, OUT = map(Path, sys.argv[1:4])
OUT.mkdir(parents=True, exist_ok=True)


def allp(d):
    yield from d.paragraphs
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                yield from c.paragraphs
    for s in d.sections:
        yield from s.footer.paragraphs
        yield from s.header.paragraphs


def sub(d, old, new):
    """run 단위 치환(서식 유지). 못 찾으면 실패시켜 조용한 누락을 막는다."""
    hit = 0
    for p in allp(d):
        for r in p.runs:
            if old in r.text:
                r.text = r.text.replace(old, new); hit += 1
    assert hit, f"not found: {old}"


def fill_cell(d, label, text):
    for t in d.tables:
        for row in t.rows:
            if row.cells[0].text.strip() == label:
                p = row.cells[1].paragraphs[0]
                src = row.cells[0].paragraphs[0].runs[0]
                r = p.add_run(text)
                r.font.size = src.font.size
                r.font.name = src.font.name
                if src._element.rPr is not None and src._element.rPr.rFonts is not None:
                    r._element.get_or_add_rPr().append(copy.deepcopy(src._element.rPr.rFonts))
                r.bold = False
                return
    raise AssertionError(label)


def clone_after(anchor, template, text_runs):
    """template 문단을 복제해 anchor 뒤에 넣고 run 텍스트를 text_runs로 교체."""
    new = copy.deepcopy(template._p)
    anchor._p.addnext(new)
    from docx.text.paragraph import Paragraph
    p = Paragraph(new, anchor._parent)
    runs = p.runs
    for i, r in enumerate(runs):
        r.text = text_runs[i] if i < len(text_runs) else ""
    return p


# ---------------- 이력서 ----------------
d = Document(RESUME_SRC)
sub(d, "레벨 디자인 기획자 이력서", "게임 기획자 이력서")
sub(d, "구현·검증하는 레벨 디자인 기획자", "구현·검증하는 MMORPG 게임 기획자")
sub(d, "경력기술서", "이력서")  # 푸터
fill_cell(d, "연락처", "010-6391-5699")
fill_cell(d, "이메일", "as_j560@naver.com")
fill_cell(d, "학력·병역", "서인천고등학교 졸업 / 한국방송통신대학교 재학(컴퓨터과학, 통계학) / 병역필(보충역 제대)")

ps = list(d.paragraphs)
head = next(p for p in ps if p.text.startswith("도구·MMORPG"))
bullet = next(p for p in ps if p.text.startswith("층·구역·세부"))
# 개인 제작 프로젝트: '기본 정보' 앞에 소제목 + 불릿. 도구 표 뒤, 기본 정보 제목 앞이 아니라 대표 판단 뒤에 둔다.
anchor = next(p for p in ps if p.text.startswith("퀘스트 연결"))
items = [
    "Bob's Steak House | 개화기 조선 배경 탐험·수집 영업 게임, 1인 제작(OpenAI Game Builders Seoul 제출작). 탐험·수집 루프와 퀘스트 데이터·성장 곡선 설계",
    "Dough to Journey | 1인 제작 턴제 로그라이크. 규칙·재미 판정·채택은 본인, 코드는 Claude Code가 작성. 시뮬레이터로 설계 결함 6건 확인·수정",
    "UE5.7 개인 블록아웃 | 던전 레벨 그레이박스와 쿼터뷰 시점 구성(AI 도구 보조). 실무 엔진은 Unity",
]
last = clone_after(anchor, head, ["개인 제작 프로젝트"])
for t in items:
    last = clone_after(last, bullet, [t])
d.save(OUT / "안성찬_이력서_Rush8.docx")

# ---------------- 경력기술서 ----------------
d = Document(CAREER_SRC)
sub(d, "레벨 디자인 기획자 경력기술서", "게임 기획자 경력기술서")
sub(d, "도깨비의세계 레벨 디자인 기여 영역", "에버플래닛 기획 기여 영역")
sub(d, "도깨비의세계 레벨 디자인에서 바로 기여할 영역", "에버플래닛 기획에서 바로 기여할 영역")
ps = list(d.paragraphs)
last_contrib = next(p for p in ps if p.text.startswith("반복 제작 항목에 동일한 템플릿"))
clone_after(last_contrib, last_contrib,
            ["신규 MMORPG의 초반 퀘스트 동선과 필드 이동 흐름을 문서·Excel 데이터·Unity 목업으로 구체화해 빌드에서 검증"])
d.save(OUT / "안성찬_경력기술서_Rush8.docx")
print("saved")
