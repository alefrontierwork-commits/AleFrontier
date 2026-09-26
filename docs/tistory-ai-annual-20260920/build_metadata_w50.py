from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (344, 1, "넓은 AI 자동화 요청을 입력·현재 행동·실패·기대 결과·제외 범위가 있는 합성 문제 정의서로 바꿔요.", ["AI요구분석", "문제정의", "업무입력", "기대결과", "서비스범위"]),
    (344, 2, "입력 다양성과 결과 사용 방식이 작업량을 바꾸는 이유를 비교하고 추정 전 확인할 조건을 정리해요.", ["작업량추정", "서비스범위", "입력조건", "외부연결", "미확인요구"]),
    (345, 1, "정상·예외 입력과 결과 수락 기준을 묻고 답변의 근거·미확인 상태·다음 확인을 남기는 질문지를 만들어요.", ["요구질문지", "입력데이터", "수락기준", "예외사례", "확인상태"]),
    (345, 2, "업무 목적·제약·선호·기술 후보를 나누고 같은 수락 기준으로 대안을 비교하는 문서를 작성해요.", ["고객요구", "기술선택", "업무목적", "필수제약", "대안비교"]),
    (346, 1, "합성 작업 범위와 수락 검사를 연결하고 누락·중복·범위 밖 참조를 검사하되 실제 실행과 구분해요.", ["수락기준", "Python", "범위연결", "검사계획", "제안서"]),
    (346, 2, "기존 기준 위반·새 기능·요구 구체화를 나누고 자료·권한·검수·운영에 미치는 변경 영향을 기록해요.", ["요구변경", "범위관리", "결함수정", "변경기록", "영향분석"]),
    (347, 1, "합성 요구의 누락·미확인·근거 부족을 구분하고 상태와 참조 구조 검사 뒤 필요한 실제 확인을 남겨요.", ["요구누락", "Python", "상태검사", "근거참조", "질문지검증"]),
    (347, 2, "목표·예상·관찰을 나눠 제안 효과 문장을 고치고 합성 시험과 실제 고객 성과의 범위를 구분해요.", ["예상효과", "성과표현", "합성시험", "제안근거", "검증계획"]),
    (348, 1, "검증 환경과 입력·실패 조건을 역할에 연결하고 파일 전달·실행 확인·수락·운영 전환을 구분해요.", ["운영책임", "검증범위", "인수인계", "역할분담", "서비스제안"]),
    (348, 2, "초기 구축·반복 운영·범위 변경의 비용 항목과 사용량 가정을 나누고 금액 확인에 필요한 조건을 적어요.", ["구축비용", "운영비용", "변경범위", "사용량가정", "비용구조"]),
    (349, 1, "자체 사례의 검증 범위를 보존해 제안 근거로 연결하고 새 입력과 환경에서 확인할 차이를 정리해요.", ["사례연구", "제안초안", "재사용근거", "수락검증", "서비스설계"]),
    (349, 2, "오류의 발견·영향·복구·담당을 먼저 묻고 외부 행동의 경계 안에서 기술 후보를 비교해요.", ["실패영향", "기술선택", "복구가능성", "사람검토", "업무위험"]),
    (350, 1, "문제·질문·범위·수락·운영 역할의 산출물과 로컬 검사 근거를 묶고 실제 제안 전 확인 과제를 남겨요.", ["서비스범위프로젝트", "README", "요구수집", "검증기록", "운영역할"]),
    (350, 2, "여섯 합성 의뢰에서 목적·범위·수락·효과·운영 책임의 누락을 찾고 필요한 다음 질문을 정리해요.", ["요구수집퀴즈", "셀프점검", "수락기준", "효과근거", "서비스범위"]),
]
assert json.loads((ROOT / "validation_w50.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "자체 합성 Python 범위 연결·요구 상태 검사 로컬 통과; 실제 합의·참조 진위·기능 성능·외부 전달 미검증" if "~~~python" in body
                     else "자체 서비스 요구 설계와 합성 의뢰 실습; 구조 검사 통과, 실제 고객·견적·계약·성과·제안 전송 미주장"})
path = ROOT / "metadata_w50.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W50 manuscripts",
                "-Summary", "W50 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w50.json: 14 articles")
