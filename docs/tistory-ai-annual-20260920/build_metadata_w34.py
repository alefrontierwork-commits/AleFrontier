from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (232, 1, "운영 관측과 변경 감사를 목적별 필드로 나누고 공통 작업 ID로 연결하는 합성 이벤트를 검사해요.", ["운영로그", "감사로그", "이벤트설계", "Python", "데이터최소화"]),
    (232, 2, "원문 전체 저장과 목적별 근거를 비교하고 요약·해시·참조가 답할 수 있는 감사 질문을 구분해요.", ["감사근거", "로그최소화", "원문보관", "증거참조", "보존설계"]),
    (233, 1, "작업 ID와 이벤트 ID를 나누고 실행이 같은 작업의 승인 유형을 참조하는지 검사해요.", ["공통ID", "승인참조", "연결검사", "Python", "사건추적"]),
    (233, 2, "승인 주체·대상 버전·행동 범위를 카드로 남기고 기존 허용과 변경 범위, 취소와 실행을 구분해요.", ["승인기록", "주체참조", "자료버전", "범위비교", "감사설계"]),
    (234, 1, "합성 문서의 추가·삭제·수정 필드를 원문 없이 요약하고 증거 참조 형식과 실제 진위를 나누어요.", ["변경요약", "실행증거", "필드비교", "Python", "사후확인"]),
    (234, 2, "제안·호출·접수·조회·확인을 나누고 완료 표현이 현재 관측 근거를 넘지 않도록 설계해요.", ["성공메시지", "변경증거", "확인대기", "실행상태", "AI보고"]),
    (235, 1, "중복 이벤트가 누락을 가리는 합성 목록에서 ID 중복과 필수 단계 누락을 별도로 검사해요.", ["로그누락", "중복이벤트", "단계계약", "Python", "감사검증"]),
    (235, 2, "발생·수집 시각과 인과 참조를 나누고 시계 오차가 미확인인 타임라인에서 추가 근거를 찾어요.", ["로그시각", "수집지연", "시간대", "사건순서", "단조시계"]),
    (236, 1, "조회·내보내기·보존·삭제 역할을 목적별로 나누고 정책 작성과 실제 접근 검증을 구분해요.", ["로그접근", "보존정책", "역할권한", "내보내기", "감사자료"]),
    (236, 2, "연결 해시로 한 행 변경을 탐지하고 전체 재계산도 내부 검사를 통과함을 확인해 보호 한계를 밝히어요.", ["해시연결", "변경탐지", "무결성한계", "Python", "감사로그"]),
    (237, 1, "합성 실패 사건의 실행 접수와 최종 상태 미확인을 분리하고 사실·가설·추가 근거 표를 만들어요.", ["사건재구성", "확인실패", "원인분석", "Python", "검증범위"]),
    (237, 2, "모델의 원인 설명을 주장별로 나누어 관측 근거와 대안 가설, 필요한 후속 조회를 연결해요.", ["모델설명", "증거검토", "대안가설", "장애분석", "AI관측"]),
    (238, 1, "이벤트·승인 연결·변경 요약·누락·해시·사건표를 README로 묶고 운영 연결 전 검증 범위를 적어요.", ["감사프로젝트", "README", "사건추적", "검증기록", "로그설계"]),
    (238, 2, "여섯 합성 상황으로 승인 연결·성공 문구·중복·시각·해시·원인 판단의 근거와 한계를 점검해요.", ["감사퀴즈", "셀프점검", "증거범위", "로그완전성", "사건판단"]),
]
assert json.loads((ROOT / "validation_w34.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 합성 Python 기록 모형 로컬 실행 통과; 실제 변경·수집기·운영 사건·로그 보호 미검증" if "~~~python" in body
                     else "자체 감사 설계·합성 판단 실습; 구조 검사 통과, 실제 사건 조사·규정 준수 미주장"})
path = ROOT / "metadata_w34.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W34 manuscripts",
                "-Summary", "W34 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w34.json: 14 articles")
