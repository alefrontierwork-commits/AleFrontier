from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (267, 1, "품질·사용량·보안의 필수 조건을 분리하고 대상 버전과 실제 검증 근거가 연결된 준비 표를 작성해요.", ["운영준비", "품질기준", "사용량한도", "보안조건", "증거표"]),
    (267, 2, "데모 경로와 운영 준비의 실패·권한·한도·복구 범위를 비교하고 완료 표현을 실제 근거에 맞춰요.", ["데모", "운영준비", "검증범위", "제한된시험", "완료표현"]),
    (268, 1, "설정부터 제출·작업 생성·소유자 조회까지 합성 서비스 경로를 연결하고 거절 입력의 부작용을 검사해요.", ["통합검사", "Python", "소유자조회", "입력검증", "작업상태"]),
    (268, 2, "합성 시간표로 검색 개선이 전체 지연을 늘리는 경우를 비교하고 대기·출력 크기·품질을 함께 확인해요.", ["전체지연", "부분최적화", "병목", "성능해석", "비교조건"]),
    (269, 1, "설정 오류·일시 실패·권한 거절을 분리하고 최대 두 합성 경로 안에서 호출을 종료하는 계약을 검사해요.", ["실패분류", "Python", "대체경로", "종료조건", "설정검증"]),
    (269, 2, "대체 경로 소진과 실행 여부 미확정을 구분하고 재요청·사용자 안내·권한 유지 조건을 작성해요.", ["대체모델", "실패종료", "미확정상태", "재요청", "중복실행"]),
    (270, 1, "소유자가 없는 합성 스냅샷을 거절하고 전체 검증 후 교체해 복구 실패 시 기존 상태와 접근 제한을 보존해요.", ["복구검사", "Python", "스냅샷", "접근제한", "상태보존"]),
    (270, 2, "오류 감소와 올바른 접근 복구를 구분하고 제한된 진단 경로와 임시 조치 종료 조건을 비교해요.", ["복구보안", "접근경계", "진단권한", "임시조치", "운영대응"]),
    (271, 1, "운영 준비 주장에 직접적인 실행 근거를 연결하고 미해결 항목의 영향과 다음 검사를 보고서로 정리해요.", ["준비보고서", "검증근거", "미해결사항", "재현조건", "운영판정"]),
    (271, 2, "구현·검토·로컬 실행·운영을 나눠 기능 소개를 고치고 미검증 항목에 다음 확인 조건을 붙여요.", ["성과표현", "미검증기능", "합성모형", "실행범위", "기술문서"]),
    (272, 1, "같은 조건과 요청 집합의 합성 결과를 비교하고 평균 지연 감소에 가려진 성공 수 감소를 확인해요.", ["기준선비교", "Python", "측정계약", "성공분모", "사용량"]),
    (272, 2, "처리량·시간·사용량·대응 여력을 나눠 피크와 재시도 조건, 한도 초과 시 동작을 설계해요.", ["운영여유", "처리량", "피크요청", "예산한도", "적용범위"]),
    (273, 1, "통합·실패·복구·비교 계약의 로컬 근거를 README로 묶고 실제 적용 전에 필요한 조건을 정리해요.", ["Q3프로젝트", "README", "운영준비", "검증기록", "미검증범위"]),
    (273, 2, "여섯 합성 상황에서 준비 판단의 빠진 근거를 찾고 실패·복구·성능·완료 표현을 점검해요.", ["운영준비퀴즈", "셀프점검", "실패판단", "복구", "근거범위"]),
]
assert json.loads((ROOT / "validation_w39.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "자체 합성 Python 통합·실패·복구·비교 계약 로컬 실행 통과; 실제 인증·서버·모델·백업·성능 미검증" if "~~~python" in body
                     else "자체 운영 준비 설계와 합성 판단 실습; 구조 검사 통과, 실제 배포·장애 대응·성능 개선 성과 미주장"})
path = ROOT / "metadata_w39.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W39 manuscripts",
                "-Summary", "W39 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w39.json: 14 articles")
