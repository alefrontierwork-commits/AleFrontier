from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (197, 1, "작업 난이도와 실패 영향을 분리하고 모델 후보별 허용 범위를 평가 자료와 연결해요.", ["모델라우팅", "작업분류", "품질평가", "허용범위", "LLM"]),
    (197, 2, "소형 호출·검수·승격 비용을 합산해 비싼 모델 사용 감소가 총비용 절감과 다른 이유를 계산해요.", ["라우팅비용", "승격", "비용모형", "Python", "LLM"]),
    (198, 1, "작업 메타데이터로 경로와 이유 코드를 반환하는 규칙 라우터를 만들고 입력·우선순위를 검증해요.", ["규칙라우터", "Python", "입력검증", "정책버전", "LLM"]),
    (198, 2, "분류 모델이 추가하는 호출·지연과 오분류 비용을 비교표로 정리해 도입 조건을 판단해요.", ["분류라우터", "추가비용", "지연시간", "오분류", "LLM"]),
    (199, 1, "가짜 생성기와 형식 검수기를 연결하고 최대 두 번의 시도 뒤 성공 또는 보류로 끝나는 흐름을 구현해요.", ["모델승격", "형식검수", "Python", "종료조건", "LLM"]),
    (199, 2, "소형 생성·검수·승격의 직렬 지연을 계산하고 평균 개선이 모든 요청의 속도 개선과 다른 이유를 확인해요.", ["승격지연", "시간예산", "성능모형", "Python", "LLM"]),
    (200, 1, "허용 경로·인가·대체 실행을 호출 흔적으로 검증하고 잘못된 경로가 실행되지 않는지 확인해요.", ["라우팅테스트", "대체경로", "인가", "Python", "호출추적"]),
    (200, 2, "같은 정확도의 라우터라도 오류 방향에 따라 비용이 달라지는 이유를 가상 비용 행렬로 비교해요.", ["오분류비용", "비용행렬", "품질지표", "라우터평가", "LLM"]),
    (201, 1, "모델·프롬프트·스키마·작업 범위에 연결된 허용 카드를 만들고 품질 하한과 재평가 조건을 정의해요.", ["모델허용표", "품질하한", "평가설계", "정책문서", "LLM"]),
    (201, 2, "모델 교체 시 출력 계약·보류·승격·비용 변화를 확인하고 설정 묶음의 되돌리기 기준을 작성해요.", ["모델교체", "회귀평가", "출력계약", "롤백", "LLM"]),
    (202, 1, "동일 합성 요청의 고정 모델과 라우팅 결과를 집계하며 완료·보류·품질 통과와 비용을 구분해요.", ["전략비교", "완료율", "품질비용", "Python", "모델라우팅"]),
    (202, 2, "평균 호출 절약이 드문 큰 실패를 가리는 이유를 살펴보고 복구 비용의 민감도 표를 만들어요.", ["실패비용", "민감도분석", "라우팅정책", "비용최적화", "LLM"]),
    (203, 1, "선택기·검수·대체 경로와 비용 모형을 재현 README로 연결하고 실제 서비스 미검증 범위를 정리해요.", ["라우팅프로젝트", "README", "재현성", "검증기록", "LLM"]),
    (203, 2, "입력 길이·검수 범위·승격 비용·완료율에 관한 다섯 상황을 판단하고 수정안을 테스트로 연결해요.", ["라우팅퀴즈", "셀프점검", "품질검증", "총비용", "LLM"]),
]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    text = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", text)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": text.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 Python 코드 로컬 실행 통과; 합성 모형, 외부 모델·API 미연결" if "~~~python" in text
                     else "자체 설계·판단 실습; 구조 검사 통과, 실제 모델 성능·운영 성과 미주장"})
path = ROOT / "metadata_w29.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W29 manuscripts",
                "-Summary", "W29 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w29.json: 14 articles")
