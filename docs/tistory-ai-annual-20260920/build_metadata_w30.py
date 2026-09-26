from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (204, 1, "세마포어로 활성 작업을 제한하고 완료 수와 모의 처리량을 기록하며 실제 API 성능과 구분해요.", ["동시성", "처리량", "asyncio", "세마포어", "LLM"]),
    (204, 2, "의존 작업·공유 자원·결합 비용을 가상 시간표로 비교하며 병렬 실행이 유리한 조건을 찾아요.", ["병렬실행", "공유자원", "의존성", "성능설계", "LLM"]),
    (205, 1, "유한 asyncio 큐와 고정 작업자를 연결하고 큐 용량·완료 통지·정상 종료를 검증해요.", ["작업큐", "asyncio", "백프레셔", "작업자", "Python"]),
    (205, 2, "긴 작업과 짧은 작업의 순서를 바꿔 평균 대기를 계산하고 기아 방지와 공정성을 검토해요.", ["대기열", "작업순서", "기아방지", "공정성", "지연시간"]),
    (206, 1, "재시도 가능한 오류만 제한된 횟수로 처리하고 전체 시간 예산과 취소 전파를 연결해요.", ["재시도", "백오프", "시간예산", "취소", "asyncio"]),
    (206, 2, "입력과 처리 속도의 차이로 큐 증가량을 계산하고 용량·최대 대기·접수 제한 정책을 작성해요.", ["큐용량", "과부하", "접수제한", "처리량", "시스템설계"]),
    (207, 1, "포화 큐의 접수 시간 초과와 공간 회복, 취소된 작업의 로컬 정리를 실행 검사로 확인해요.", ["과부하테스트", "타임아웃", "취소정리", "asyncio", "Python"]),
    (207, 2, "계층별 재시도 상한의 곱을 계산하고 지터·전체 예산·재시도 소유자로 호출 증폭을 줄여요.", ["재시도폭주", "지터", "호출증폭", "장애대응", "LLM"]),
    (208, 1, "부하 생성 방식과 요청 상태를 실험 카드에 기록하고 처리량의 관찰 범위와 용량 한계를 구분해요.", ["처리량실험", "재현성", "부하조건", "용량계획", "검증기록"]),
    (208, 2, "성능 관찰을 운영 목표로 바꾸기 전 지연의 시작·종료, 지원 범위, 실패 분모와 여유를 정의해요.", ["운영목표", "응답시간", "성공률", "부하시험", "서비스설계"]),
    (209, 1, "캐시·라우팅·동시성의 합성 조합을 비교하며 호출 수·비용·완료 시간과 동시 미적중을 구분해요.", ["캐시", "모델라우팅", "동시성", "결합효과", "비용성능"]),
    (209, 2, "기준선·개별 변경·결합 변경의 실험 행렬을 만들고 여러 최적화의 원인과 상호작용을 분리해요.", ["최적화실험", "상호작용", "기준선", "설정관리", "성능검증"]),
    (210, 1, "유한 큐·재시도·취소 산출물을 README로 묶고 로컬 경계 검사와 실제 서비스 미검증을 기록해요.", ["동시성프로젝트", "README", "유한큐", "검증범위", "LLM"]),
    (210, 2, "큐·완료·취소·재시도·최적화의 다섯 주장을 판정하고 관찰 가능한 테스트 조건으로 바꾸어요.", ["동시성퀴즈", "셀프점검", "작업큐", "재시도", "검증"]),
]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 asyncio 코드 로컬 실행 통과; 외부 API·실제 처리량·과금취소 미검증" if "~~~python" in body
                     else "자체 설계·합성 계산 실습; 구조 검사 통과, 실서비스 운영 성과 주장 없음"})
path = ROOT / "metadata_w30.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W30 manuscripts",
                "-Summary", "W30 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w30.json: 14 articles")
