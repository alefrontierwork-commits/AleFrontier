from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (239, 1, "공개 입력 계약을 합성 실행기 앞에 두고 잘못된 요청이 실행기에 도달하지 않는지 검사해요.", ["API경계", "요청계약", "실행기", "Python", "입력검증"]),
    (239, 2, "대화 UI의 안내와 서버의 입력·권한 집행을 나누고 작업 상태 표시의 근거를 연결해요.", ["대화UI", "서버API", "책임분리", "인증주체", "작업상태"]),
    (240, 1, "JSON 본문의 바이트·UTF-8·중복 키·필드·문자 길이를 순서대로 검사하고 실제 수신 제한과 구분해요.", ["JSON검증", "요청크기", "중복키", "Python", "입력계약"]),
    (240, 2, "업로드의 이름·내용·처리 크기·소유자·보관 조건을 카드로 정리하고 확장자 검사 한계를 살펴봐요.", ["파일업로드", "형식검증", "수신제한", "소유자권한", "파일수명"]),
    (241, 1, "합성 작업의 상태 전이와 소유자 조회를 검사하고 접수 응답·완료·영속성의 차이를 구분해요.", ["장기작업", "상태조회", "소유자검사", "Python", "상태전이"]),
    (241, 2, "합성 시간표로 단일 응답과 접수·조회 방식을 비교하고 연결 종료·취소·중복 실행의 계약을 정리해요.", ["HTTP수명", "상태조회", "비동기작업", "조회비용", "취소계약"]),
    (242, 1, "두 asyncio 합성 작업에서 타 사용자 취소를 거부하고 한 작업 취소 뒤 다른 작업의 정상 완료를 확인해요.", ["취소테스트", "동시사용자", "asyncio", "Python", "비간섭검사"]),
    (242, 2, "전역 현재 작업의 덮어쓰기와 캐시 범위를 합성 순서표로 재현하고 작업 키·소유자 인가를 연결해요.", ["사용자격리", "전역상태", "작업ID", "캐시범위", "API권한"]),
    (243, 1, "요청·응답·오류 계약을 문서화하고 HTTP 상태와 업무 코드, 추적 참조의 역할을 나누어요.", ["API계약", "오류응답", "상태코드", "Python", "추적참조"]),
    (243, 2, "내부 예외를 사용자 안내와 진단 기록으로 나누고 원문·설정 노출을 줄이는 오류 범위표를 만들어요.", ["내부오류", "정보노출", "진단로그", "사용자안내", "API보안"]),
    (244, 1, "표준 WSGI 앱과 프로세스 내부 클라이언트로 JSON 상태·헤더·본문 및 실패 입력을 실행 검사해요.", ["WSGI", "로컬API", "클라이언트검사", "Python", "요청응답"]),
    (244, 2, "로컬 계약 통과와 네트워크·인증·영속성·관측의 남은 검증을 구분해 배포 준비 범위표를 작성해요.", ["배포준비", "검증범위", "로컬데모", "운영전제", "API서빙"]),
    (245, 1, "입력·상태·취소·오류·WSGI 산출물을 README로 연결하고 합성 실행과 실제 배포의 범위를 나눠요.", ["API프로젝트", "README", "검증기록", "공개계약", "로컬실행"]),
    (245, 2, "여섯 합성 상황으로 UI·JSON·접수·소유자·취소·로컬 배포의 판단과 필요한 증거를 점검해요.", ["API퀴즈", "셀프점검", "입력검증", "사용자격리", "실행근거"]),
]
assert json.loads((ROOT / "validation_w35.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 합성 Python 예제 로컬 실행 통과; WSGI는 인프로세스 검사; 실제 소켓·모델·인증·배포 미검증" if "~~~python" in body
                     else "자체 API 설계·합성 판단 실습; 구조 검사 통과, 실제 운영·배포 성과 미주장"})
path = ROOT / "metadata_w35.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W35 manuscripts",
                "-Summary", "W35 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w35.json: 14 articles")
