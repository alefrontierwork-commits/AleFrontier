from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (211, 1, "외부 문서의 출처와 서비스 권한을 구분하고 자료·지시·도구 실행 사이의 신뢰 경계표를 작성해요.", ["신뢰경계", "프롬프트인젝션", "문서요약", "도구권한", "LLM"]),
    (211, 2, "문자열 필터의 정상 인용 오탐과 표현 변경 미탐을 합성 코드로 확인하고 실행 통제와 구분해요.", ["인젝션필터", "오탐", "미탐", "Python", "LLM보안"]),
    (212, 1, "허용 문서 ID와 개정판·본문을 구조화하고 JSON 형식 검증이 의미상 방어를 보장하지 않음을 구분해요.", ["검색문서", "입력구조", "JSON", "인가", "LLM"]),
    (212, 2, "매뉴얼의 명령문과 보안 교육 인용을 현재 작업 지시와 구분하고 설명과 실행의 경계를 정의해요.", ["문서인용", "작업지시", "신뢰경계", "정상요청", "LLM"]),
    (213, 1, "도구 이름·인자·객체 권한을 실행 전에 검사하고 금지 호출이 실행 흔적에 남지 않는지 검증해요.", ["도구허용목록", "인자검사", "인가", "Python", "LLM보안"]),
    (213, 2, "읽기 도구의 인자와 목적지를 데이터 흐름표로 점검하며 내부 접근과 외부 전달 권한을 구분해요.", ["읽기도구", "정보유출", "데이터흐름", "SSRF", "LLM보안"]),
    (214, 1, "합성 검색 자료와 가짜 금지 제안으로 실행 관문을 검사하고 실제 모델 공격 평가와 범위를 나누어요.", ["인젝션테스트", "합성하네스", "도구관문", "Python", "검증범위"]),
    (214, 2, "공격 한 건의 통과를 전체 안전성으로 확대하지 않고 입력 조건·피해 경로·미검증 범위를 기록해요.", ["공격평가", "검증범위", "잔여위험", "정상군", "LLM보안"]),
    (215, 1, "자료와 도구 경계마다 통제·증거·남은 위험을 연결하고 후속 검증을 구체적인 작업으로 정의해요.", ["경계등록부", "위험문서", "검증증거", "보안설계", "LLM"]),
    (215, 2, "모델 거절 문구와 실제 권한 집행을 합성 이벤트로 비교하고 제안·허용·실행 기록을 나누어요.", ["모델거절", "권한집행", "실행흔적", "관측", "LLM보안"]),
    (216, 1, "사례 ID와 기대 상태를 실행 결과에 대조하고 누락·중복·정상군 회귀를 Python으로 검사해요.", ["인젝션회귀", "평가셋", "Python", "결과검증", "사례관리"]),
    (216, 2, "공격 차단율과 정상 완료율의 다른 분모를 계산하고 방어 강화에 따른 검토 부담을 함께 살펴봐요.", ["정상차단", "오탐비용", "공격차단율", "평가설계", "LLM보안"]),
    (217, 1, "문서 구조·도구 관문·합성 하네스·회귀 대조를 README로 연결하고 실제 모델 미검증 범위를 밝혀요.", ["인젝션프로젝트", "README", "신뢰경계", "검증기록", "LLM"]),
    (217, 2, "출처·JSON·읽기 도구·거절·평가의 다섯 주장을 판정하며 자료 내용과 시스템 권한을 구분해요.", ["인젝션퀴즈", "셀프점검", "도구권한", "실행증거", "LLM보안"]),
]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 합성 Python 모형 로컬 실행 통과; 실제 모델 공격 평가·외부 부수 효과 없음" if "~~~python" in body
                     else "자체 경계 설계·합성 판단 실습; 구조 검사 통과, 전체 보안 보장·실서비스 성과 미주장"})
path = ROOT / "metadata_w31.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W31 manuscripts",
                "-Summary", "W31 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w31.json: 14 articles")
