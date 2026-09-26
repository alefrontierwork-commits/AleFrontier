from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (253, 1, "응답 성공·업무 품질·지연·사용량의 분모와 관찰 범위를 나누고 합성 지표 정의서를 작성해요.", ["품질지표", "분모", "응답성공", "업무품질", "AI모니터링"]),
    (253, 2, "기술 성공과 실제 업무 완료를 구분하고 응답률이 높아도 사용자 불만이 남는 상황을 비교해요.", ["기술성공", "업무완료", "사용자경험", "표본평가", "품질판단"]),
    (254, 1, "합성 요청에서 성공률·평가 수용률·지연·평균 사용량을 집계하고 빈 입력과 잘못된 행을 검사해요.", ["지표집계", "Python", "평가표본", "백분위수", "입력검증"]),
    (254, 2, "원문과 식별자를 줄인 지표 설계로 관찰 목적을 유지하고 라벨과 작은 집단의 노출을 점검해요.", ["개인정보", "지표라벨", "데이터최소화", "관찰설계", "집계범위"]),
    (255, 1, "최소 표본과 연속 초과 조건으로 합성 오류 경고를 판정하고 경계값·자료 부족·정상 복귀를 확인해요.", ["경고규칙", "최소표본", "연속초과", "Python", "경계값"]),
    (255, 2, "경고 시작·지속·상승·해제를 구분하고 같은 사건의 반복 알림을 줄이는 대응 조건을 작성해요.", ["경고피로", "알림설계", "사건구분", "대응조건", "상태변화"]),
    (256, 1, "합성 오류와 사용량 변동을 요청 수·오류율·평균 사용량으로 분리해 트래픽 증가와 효율 악화를 구분해요.", ["오류급증", "사용량", "트래픽", "Python", "원인분리"]),
    (256, 2, "관측된 0건과 지표 수집 중단을 구분하고 자료의 최신성과 완전성을 별도 상태로 표현해요.", ["수집중단", "결측", "최신성", "관측상태", "모니터링"]),
    (257, 1, "지표의 분자·분모·시간창·담당 역할을 연결해 숫자를 다음 확인 행동으로 바꾸는 정의서를 작성해요.", ["지표정의서", "대응역할", "시간창", "품질관리", "운영문서"]),
    (257, 2, "편향된 합성 평가 표본으로 전체 성능을 단정하지 않도록 선택 방식과 요청 분포를 비교해요.", ["표본평가", "선택편향", "요청분포", "품질평가", "일반화"]),
    (258, 1, "값·단위·표본·최신성을 포함한 대시보드 표시 데이터를 만들고 결측과 오래된 값의 상태를 검사해요.", ["대시보드", "표시계약", "Python", "결측상태", "지표단위"]),
    (258, 2, "평균의 평균·백분위수·시간창·필터 차이를 점검해 서로 다른 숫자를 같은 성능으로 비교하는 오류를 줄여요.", ["지표비교", "가중평균", "백분위수", "시간창", "차트해석"]),
    (259, 1, "품질 지표·경고·표시 계약과 로컬 검증 근거를 README로 묶고 실제 수집과 알림의 미검증 범위를 밝혀요.", ["품질프로젝트", "README", "경고검증", "표시계약", "검증범위"]),
    (259, 2, "분모·결측·급증·표본·경고에 관한 합성 문제로 품질 모니터링의 판단 근거를 점검해요.", ["품질퀴즈", "셀프점검", "분모", "표본", "경고판단"]),
]
assert json.loads((ROOT / "validation_w37.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "합성 Python 예제 로컬 실행 통과; 실제 지표 수집·청구·알림·대시보드 화면 미검증" if "~~~python" in body
                     else "자체 지표 설계와 합성 판단 실습; 구조 검사 통과, 실제 서비스 성능·운영 성과 미주장"})
path = ROOT / "metadata_w37.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W37 manuscripts",
                "-Summary", "W37 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w37.json: 14 articles")
