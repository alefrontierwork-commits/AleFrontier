from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (274, 1, "블로그 제작을 입력·산출물 기준으로 나누고 작업·대기·판단·재작업의 실제 관찰 양식을 설계해요.", ["업무관찰", "블로그제작", "재작업", "관찰양식", "자동화분석"]),
    (274, 2, "반복 빈도와 판단·실패 영향·복구 비용을 비교해 자동화·보조·사람 확인의 경계를 정해요.", ["자동화범위", "사람확인", "실패영향", "복구비용", "업무선택"]),
    (275, 1, "기획·초안·검수의 ID와 버전을 검사하고 차단 사유가 남은 승인과 잘못된 전달을 거절해요.", ["원고계약", "Python", "버전검사", "검수상태", "전달자료"]),
    (275, 2, "형식 점수와 독자 문제 해결을 구분하고 실습·사실·설명에 필요한 구체적 품질 검토표를 만들어요.", ["글품질", "형식검사", "독자요구", "수정기준", "실습완성도"]),
    (276, 1, "합성 시간 구간에서 투입·대기·재작업·미관찰을 계산하고 겹침을 거절하는 수작업 기준선 양식을 만들어요.", ["수작업기준선", "Python", "시간집계", "미관찰", "재작업시간"]),
    (276, 2, "예상 절약시간에 검수·재작업·설정 비용을 연결하고 가정 계산과 실제 측정 성과를 구분해요.", ["시간절약", "예상효과", "순시간", "성과표현", "비교조건"]),
    (277, 1, "원고 실패를 최소 합성 입력·관측 차이·기대 결과·재실행 상태로 나눠 재현 명세를 작성해요.", ["실패재현", "최소사례", "기대결과", "회귀검사", "원고검수"]),
    (277, 2, "수정 의견을 사실 오류·요구 누락·선호로 나누고 대상 버전·근거·적용 범위·사용 이력을 기록해요.", ["사용자의견", "평가자료", "수정분류", "적용범위", "회귀확인"]),
    (278, 1, "합성 초안 시험의 채널·단계·분량·자료·검수 상태를 검사하고 범위 통과와 게시 권한을 구분해요.", ["적용범위", "Python", "중단조건", "초안정책", "게시경계"]),
    (278, 2, "현재 줄일 불확실성과 구축·유지·변경 비용을 비교하고 자동화 후보의 우선순위와 재검토 조건을 정해요.", ["자동화우선순위", "사업단계", "유지비용", "작은시험", "검증목적"]),
    (279, 1, "티스토리 한 채널의 기획·본문·게시 설정·검수 버전을 연결하고 실제 게시 전 확인할 조건을 정리해요.", ["티스토리", "채널설계", "게시자료", "원고버전", "검수계약"]),
    (279, 2, "동시에 바뀐 채널·형식·검수 조건을 분리하고 지표 정의와 분모를 고정한 단계적 적용 계획을 만들어요.", ["다채널", "변경효과", "비교설계", "지표정의", "단계적적용"]),
    (280, 1, "관찰 양식·시간 기준선·전달·범위 계약을 README로 묶고 합성 검증과 실제 관찰의 남은 조건을 밝혀요.", ["업무분석프로젝트", "README", "기준선", "합성검증", "적용설계"]),
    (280, 2, "관찰·품질·시간·피드백·버전·범위에 관한 여섯 상황으로 자동화 판단과 필요한 근거를 점검해요.", ["업무분석퀴즈", "셀프점검", "성과근거", "원고품질", "적용범위"]),
]
assert json.loads((ROOT / "validation_w40.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "자체 합성 Python 전달·시간·범위 계약 로컬 실행 통과; 실제 업무 시간·절약·개인정보 탐지·게시 미검증" if "~~~python" in body
                     else "자체 업무 분석 양식과 합성 판단 실습; 구조 검사 통과, 실제 사용자 작업 기록·시간 절감·게시·검색 성과 미주장"})
path = ROOT / "metadata_w40.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W40 manuscripts",
                "-Summary", "W40 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w40.json: 14 articles")
