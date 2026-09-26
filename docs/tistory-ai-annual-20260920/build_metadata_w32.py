from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (218, 1, "LLM 분류에 필요한 필드만 허용하고 새 불필요 필드가 자동 전송되지 않는지 합성 입력으로 확인해요.", ["데이터최소화", "LLM입력", "허용목록", "Python", "개인정보"]),
    (218, 2, "마스킹·가명처리·익명화의 차이를 연결 가능성과 희귀 속성 조합으로 구분해요.", ["마스킹", "익명화", "가명처리", "식별가능성", "데이터보호"]),
    (219, 1, "합성 이메일과 내부 코드의 위치·유형을 반환하는 정규식을 만들고 경계 문자열을 검사해요.", ["정규식", "합성데이터", "식별자탐지", "Python", "구간검증"]),
    (219, 2, "형식 규칙이 놓치는 이름·희귀 조합·문맥·파일 속성을 구분하고 탐지 범위표를 작성해요.", ["정규식한계", "문맥정보", "메타데이터", "탐지범위", "개인정보"]),
    (220, 1, "원문 예외 대신 고정 이벤트와 추적 번호를 남기고 직렬화된 로그에 합성 원문이 없는지 확인해요.", ["로그마스킹", "오류이벤트", "필드최소화", "Python", "관측설계"]),
    (220, 2, "본문 외에 파일명·작성자·검색 청크·캐시로 이동하는 정보를 필드 흐름표로 점검해요.", ["메타데이터", "파일명", "데이터흐름", "캐시", "최소화"]),
    (221, 1, "구간 정답을 이용해 합성 식별자 누락과 정상 문자열 과탐지를 나누고 두 정규식을 비교해요.", ["탐지테스트", "거짓양성", "거짓음성", "Python", "합성사례"]),
    (221, 2, "정밀도·재현율의 분모와 유형별 결과를 가상 표로 계산하며 전체 평균이 가리는 누락을 확인해요.", ["탐지평가", "정밀도", "재현율", "평가단위", "기능보존"]),
    (222, 1, "보관 기준 시각과 저장소별 삭제 확인을 문서화하고 일부 확인을 대기 상태로 남기는 코드를 검사해요.", ["보관기간", "삭제확인", "상태모델", "Python", "증거범위"]),
    (222, 2, "원본·검색·캐시·백업의 삭제 상태를 구분하고 복원 후 삭제 기록을 재반영하는 절차를 설계해요.", ["데이터삭제", "백업복원", "캐시무효화", "삭제상태", "보관정책"]),
    (223, 1, "입력·모델 전송·사용자 응답·오류 로그의 허용 필드와 확인 근거를 하나의 경계 계약 표로 연결해요.", ["데이터흐름", "경계계약", "LLM출력", "오류경로", "검증범위"]),
    (223, 2, "실제 고객 정보 없이 목적별 합성 사례를 만들고 중복 번호·누락 필드를 검사하며 성능 평가와 구분해요.", ["합성데이터", "보안실습", "사례스키마", "Python", "검증자료"]),
    (224, 1, "필드 최소화·탐지·로그·삭제 산출물을 README로 묶고 로컬 실행과 실제 환경의 미검증 범위를 나눠요.", ["최소화프로젝트", "README", "검증기록", "개인정보", "설계판단"]),
    (224, 2, "여섯 합성 상황으로 필드 필요성·익명화·탐지율·로그·삭제·검증 표현의 판단 근거를 점검해요.", ["개인정보퀴즈", "셀프점검", "마스킹", "삭제확인", "검증근거"]),
]
metadata = []
assert json.loads((ROOT / "validation_w32.json").read_text(encoding="utf-8"))["passed"]
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 합성 Python 예제 로컬 실행 통과; 실제 전송·고객 자료·저장소 삭제 검증 아님" if "~~~python" in body
                     else "자체 설계·합성 판단 실습; 구조 검사 통과, 법적 준수·실제 보호 성과 미주장"})
path = ROOT / "metadata_w32.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W32 manuscripts",
                "-Summary", "W32 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w32.json: 14 articles")
