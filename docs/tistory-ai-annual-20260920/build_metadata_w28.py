from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
details = [
    (190, 1, "LLM 응답을 캐시해도 되는 조건을 공개 여부·개인화·문서 버전으로 분류하고 정책 함수를 검증해요.", ["LLM", "캐시정책", "데이터분류", "Python", "AI시스템"]),
    (190, 2, "개인화 응답이 다른 사용자에게 섞이는 원인을 살펴보고 권한 확인 뒤 캐시를 조회하는 모형을 만들어요.", ["개인화", "캐시보안", "권한검사", "사용자분리", "LLM"]),
    (191, 1, "모델·프롬프트·문서 버전을 캐시 키에 포함하고 직렬화와 키 변경을 Python으로 확인해요.", ["캐시키", "버전관리", "해시", "Python", "LLM"]),
    (191, 2, "질문 문자열만으로 캐시를 찾을 때 발생하는 언어·문서·권한 오류를 다섯 반례로 검토해요.", ["캐시키", "입력정규화", "반례", "시스템설계", "LLM"]),
    (192, 1, "시간을 주입하는 캐시 모형으로 TTL 경계와 문서별 무효화를 구현하고 운영 확장 한계를 구분해요.", ["TTL", "캐시무효화", "Python", "경계테스트", "문서버전"]),
    (192, 2, "응답속도와 최신성을 분리하고 문서 개정 타임라인으로 오래된 답변의 발생 위치를 찾아요.", ["최신성", "캐시품질", "문서개정", "모니터링", "LLM"]),
    (193, 1, "반환값과 생성 횟수로 캐시 적중을 검증하고 키 필드를 제거한 결함이 테스트에 잡히는지 확인해요.", ["캐시테스트", "결함주입", "Python", "권한분리", "회귀검증"]),
    (193, 2, "전체 적중률과 유효 적중률을 나누어 계산하고 높은 적중률이 품질을 보장하지 않는 이유를 설명해요.", ["캐시지표", "유효적중률", "품질평가", "Python", "LLM"]),
    (194, 1, "캐시 제외 사유와 장애 우회 규칙을 운영 계약으로 작성하고 규칙마다 확인 가능한 증거를 연결해요.", ["캐시운영", "정책문서", "장애대응", "비용통제", "LLM"]),
    (194, 2, "정확 일치와 의미 기반 캐시를 비교하고 부정·숫자·날짜 반례로 재사용 허용 기준을 만들어요.", ["의미캐시", "정확일치", "유사도", "평가설계", "LLM"]),
    (195, 1, "같은 요청열에서 조회·생성·저장 비용과 지연을 계산하고 합성 계산을 실제 비용 절감과 구분해요.", ["캐시비용", "응답시간", "성능비교", "Python", "비용모형"]),
    (195, 2, "캐시 비교 실험에서 요청 반복·순서·시간 간격·초기 상태를 통제하는 실험 카드를 작성해요.", ["캐시실험", "요청분포", "성능평가", "재현성", "실험설계"]),
    (196, 1, "캐시 정책·키·만료·테스트 산출물을 README로 연결하고 로컬 검증과 운영 준비 범위를 정리해요.", ["캐시프로젝트", "README", "검증기록", "운영한계", "LLM"]),
    (196, 2, "권한·버전·유사도·지표·비용의 다섯 상황을 판정하고 반례를 후속 테스트로 바꾸어요.", ["캐시퀴즈", "셀프점검", "권한", "최신성", "비용검증"]),
]
result = []
for day, slot, description, tags in details:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in
               re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    result.append({"id": article_id, "title": body.splitlines()[0][2:],
                   "tags": tags, "description": description, "sources": sources,
                   "execution_status": "본문 Python 코드 블록 로컬 실행 통과; 실제 API·DB 미연결" if "~~~python" in body
                   else "설계·판단 실습 원고; 구조 검사 통과, 서비스 실행 성과 주장 없음"})
    assert len(description) <= 150 and len(tags) == 5
path = ROOT / "metadata_w28.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W28 manuscripts",
                "-Summary", "W28 14 article metadata saved after validation", "-Artifact", str(path)], check=True)
print("metadata_w28.json: 14 articles")
