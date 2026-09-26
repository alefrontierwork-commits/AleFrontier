from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (260, 1, "입력 분포·고정 평가·운영 표본을 연결하고 변화 사실과 품질 저하 판단의 범위를 나눠요.", ["입력변화", "품질평가", "기준기간", "운영표본", "변화감지"]),
    (260, 2, "같은 분포 변화에서도 결과 영향에 따라 대응이 달라지는 합성 사례로 조사 순서를 정해요.", ["데이터드리프트", "사용자영향", "품질판단", "조사순서", "운영대응"]),
    (261, 1, "유형·문자 수의 기준 분포를 만들고 중복 요청·빈 기간·새 유형·길이 경계의 처리 계약을 검사해요.", ["기준분포", "Python", "입력길이", "집계규칙", "중복검사"]),
    (261, 2, "요일·시간대·행사·집계 규칙을 맞춰 반복 패턴과 새로운 이상을 구분하는 비교 달력을 작성해요.", ["계절변화", "비교달력", "변경이력", "기준기간", "이상해석"]),
    (262, 1, "같은 평가셋의 문항별 개선·회귀를 비교하고 총점에 가려진 변화와 비교 불일치를 검사해요.", ["고정평가셋", "회귀검사", "Python", "문항비교", "평가계약"]),
    (262, 2, "운영 사례를 수정·회귀·독립 확인 용도로 나누고 유사 사례 묶음과 사용 이력을 기록해요.", ["평가누수", "사례등록", "회귀평가", "평가버전", "데이터최소화"]),
    (263, 1, "합성 개수표로 규모 증가·유형 변화·새 유형·자료 부족을 비교하고 자체 변화 점수의 한계를 밝혀요.", ["분포비교", "Python", "변화점수", "표본부족", "시나리오검사"]),
    (263, 2, "작은 분모와 선택 방식을 함께 표시하고 전체 비율의 불확실성과 중요한 개별 실패를 구분해요.", ["작은표본", "경고해석", "선택편향", "불확실성", "영향평가"]),
    (264, 1, "자료 부족·비교 불일치·회귀별로 재평가 산출물과 담당, 변경 보류 해제 조건을 정리해요.", ["재평가", "변경보류", "해제조건", "검토문서", "평가근거"]),
    (264, 2, "입력·검색·문맥·생성·후처리의 최초 차이를 확인하고 모델 외 품질 저하 원인 후보를 좁혀요.", ["원인분석", "검색품질", "후처리", "파이프라인", "검증범위"]),
    (265, 1, "분포 상태와 평가 결과를 검토 경로로 연결하고 자료 부족·중요 회귀·계약 모순을 검사해요.", ["검토경로", "Python", "상태계약", "중요회귀", "운영대응"]),
    (265, 2, "설정 변경 전 감지·효과·비용·권한·복구 증거를 확인하고 검토 대상과 실제 적용 대상을 연결해요.", ["설정변경", "증거검토", "비용영향", "권한범위", "복구조건"]),
    (266, 1, "분포·평가·검토 산출물의 전달 계약과 로컬 검사 근거를 README로 묶고 운영 연결의 남은 범위를 밝혀요.", ["변화감지프로젝트", "README", "검증기록", "전달계약", "미검증범위"]),
    (266, 2, "여섯 합성 상황으로 분포·표본·회귀·원인·자동 변경의 판단과 필요한 다음 증거를 점검해요.", ["변화감지퀴즈", "셀프점검", "분포판단", "평가근거", "자동변경"]),
]
assert json.loads((ROOT / "validation_w38.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "자체 합성 Python 비교·검토 로직 로컬 실행 통과; 실제 모델 평가·통계적 탐지 성능·설정 적용 미검증" if "~~~python" in body
                     else "자체 비교·평가 운영 설계와 합성 판단 실습; 구조 검사 통과, 실제 서비스 품질·장애·설정 변경 성과 미주장"})
path = ROOT / "metadata_w38.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W38 manuscripts",
                "-Summary", "W38 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w38.json: 14 articles")
