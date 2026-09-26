from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (225, 1, "작업별 읽기·쓰기·전송 허용을 분리하고 금지 요청이 실행 목록에 추가되지 않는지 확인해요.", ["최소권한", "도구정책", "기본거부", "Python", "AI보안"]),
    (225, 2, "모델의 작업 판단과 실행기의 인증을 나누고 비밀 값·참조·오류 응답의 경계를 설계해요.", ["비밀정보", "프롬프트", "인증경계", "도구계약", "LLM"]),
    (226, 1, "임시 합성 파일로 경로 해석·포함 관계·텍스트 형식·읽기 크기를 검사하며 동시 변경 한계를 구분해요.", ["파일래퍼", "경로검사", "pathlib", "Python", "최소권한"]),
    (226, 2, "접두사와 경로 구성 요소를 비교하고 순수 경로 연산이 실제 링크와 검사 후 변경을 확인하지 않음을 살펴봐요.", ["상대경로", "심볼릭링크", "경로우회", "pathlib", "권한검사"]),
    (227, 1, "임의 URL 대신 목적지 별칭·자료 등급·전송 권한을 검사하고 거부 시 모의 실행 부재를 확인해요.", ["전송경계", "목적지제한", "자료등급", "Python", "도구권한"]),
    (227, 2, "도구 기능과 자료 전송 허용을 작업·목적지·행동·자료 범위로 나누고 기존 허용과 변경 범위를 비교해요.", ["실행허용", "데이터전송", "승인범위", "자료권한", "AI도구"]),
    (228, 1, "정상·범위 밖 자원·금지 동작·형식 오류를 사례 ID와 실행 횟수로 비교하는 권한 회귀 표를 만들어요.", ["권한테스트", "회귀검사", "실행부재", "Python", "도구관문"]),
    (228, 2, "개발 편의 권한과 운영 실행 목적을 비교하고 정상 성공뿐 아니라 불필요한 동작의 거부를 준비해요.", ["개발권한", "운영권한", "실행계정", "정책검토", "최소권한"]),
    (229, 1, "새 연결·소비자 전환·이전 접근 종료를 나눈 합성 교체 상태를 검사하고 실제 키 철회와 구분해요.", ["키교체", "접근철회", "비밀수명", "Python", "확인증거"]),
    (229, 2, "실제 환경을 읽지 않고 합성 설정에서 허용된 진단 필드만 선택해 비밀 표식의 로그 부재를 검사해요.", ["환경변수", "진단로그", "비밀출력", "Python", "필드허용목록"]),
    (230, 1, "실행 직전에 정책 버전과 자원 범위를 확인하고 검사한 값만 모의 실행에 전달하는 관문을 만들어요.", ["실행전검사", "정책버전", "권한철회", "Python", "요청계약"]),
    (230, 2, "환경 자원 경계와 작업 허용 범위를 교차표로 비교하며 샌드박스·최소 권한의 검증 책임을 나눠요.", ["샌드박스", "최소권한", "실행격리", "업무인가", "검증범위"]),
    (231, 1, "작업·경로·전송·비밀·실행 관문을 README로 묶고 로컬 합성 증거와 남은 운영 전제를 연결해요.", ["권한프로젝트", "README", "도구래퍼", "검증기록", "비밀경계"]),
    (231, 2, "여섯 합성 상황으로 경로 포함·전송 범위·실행 부재·키 교체·환경 변수 출력의 판단 근거를 점검해요.", ["권한퀴즈", "셀프점검", "실행증거", "비밀관리", "AI보안"]),
]
assert json.loads((ROOT / "validation_w33.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 합성 Python 모형 로컬 실행 통과; 파일 예제는 임시 합성 파일 사용; 외부 전송·실제 비밀·운영 격리 미검증" if "~~~python" in body
                     else "자체 경계 설계·합성 판단 실습; 구조 검사 통과, 실제 권한·보안 성과 미주장"})
path = ROOT / "metadata_w33.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W33 manuscripts",
                "-Summary", "W33 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w33.json: 14 articles")
