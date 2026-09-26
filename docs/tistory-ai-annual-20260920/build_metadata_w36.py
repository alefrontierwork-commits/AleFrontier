from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (246, 1, "코드·의존성·설정 스키마를 분리한 합성 릴리스 목록을 검사하고 구성 해시와 실제 실행의 차이를 밝혀요.", ["배포단위", "의존성", "설정분리", "Python", "릴리스목록"]),
    (246, 2, "개인 환경의 숨은 패키지·경로·설정을 실행 조건표로 바꾸고 새 환경 재현에 필요한 근거를 정리해요.", ["환경재현", "숨은의존성", "실행경로", "설정계약", "배포준비"]),
    (247, 1, "합성 설정의 필수 필드·불리언 표기·숫자 범위·운영 디버그 조합을 시작 전에 검사해요.", ["설정검증", "시작전검사", "환경설정", "Python", "형변환"]),
    (247, 2, "필수 설정과 안전한 기본값을 나누고 누락·우선순위·무제한 한도의 영향을 정책표로 검토해요.", ["기본값", "설정누락", "운영설정", "우선순위", "실행계약"]),
    (248, 1, "설정·자료·저장소·종료 상태로 준비 여부를 판정하고 실제 외부 확인과 트래픽 제어를 구분해요.", ["준비검사", "상태검사", "종료상태", "Python", "필수의존성"]),
    (248, 2, "프로세스 응답·준비 조건·대표 업무 결과를 세 단계로 나눠 배포 확인 범위와 실패 원인을 정리해요.", ["서버상태", "준비완료", "업무확인", "배포검증", "증거범위"]),
    (249, 1, "합성 버전 전환에서 후보 실패 시 기존 참조 유지와 이전 버전 복구를 검사하고 실제 트래픽과 구분해요.", ["버전전환", "롤백모형", "복구조건", "Python", "상태보존"]),
    (249, 2, "코드·자료 버전의 양방향 호환과 정보 손실을 비교하고 코드 되돌림과 백업 복원의 범위를 나눠요.", ["데이터변경", "롤백", "스키마호환", "정보손실", "복구설계"]),
    (250, 1, "배포 준비·전환·중단·복구의 조건과 행동, 실제 증거를 연결하는 실행 문서를 작성해요.", ["배포체크리스트", "복구순서", "중단조건", "실행문서", "검증기록"]),
    (250, 2, "모델·프롬프트·도구·평가 자료를 릴리스 조합으로 기록하고 변경 비교와 이전 조합 복구 조건을 정리해요.", ["모델버전", "릴리스관리", "고정평가", "복구전제", "AI배포"]),
    (251, 1, "별도 Python 프로세스에 합성 JSON 설정을 전달해 준비 출력과 종료 코드를 확인하고 격리 옵션의 한계를 밝혀요.", ["별도프로세스", "시작계약", "subprocess", "Python", "검증범위"]),
    (251, 2, "로컬·시험·운영의 실행 범위와 실제 근거를 비교해 배포와 복구 결과를 과장 없이 표현해요.", ["결과보고", "시험배포", "운영범위", "실행증거", "재현기록"]),
    (252, 1, "릴리스·설정·준비·전환·자식 프로세스 산출물을 README로 묶고 실제 배포에 남은 전제를 정리해요.", ["배포프로젝트", "README", "검증기록", "복구계획", "실행범위"]),
    (252, 2, "여섯 합성 상황으로 환경 재현·기본값·준비·전환·자료 호환·결과 표현의 판단 근거를 점검해요.", ["배포퀴즈", "셀프점검", "복구판단", "설정검증", "증거범위"]),
]
assert json.loads((ROOT / "validation_w36.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "본문 합성 Python 모형 로컬 실행 통과; 시작 예제는 별도 Python 프로세스; 실제 서버·트래픽·운영 배포 미검증" if "~~~python" in body
                     else "자체 배포 설계·합성 판단 실습; 구조 검사 통과, 실제 배포·운영 장애·복구 성과 미주장"})
path = ROOT / "metadata_w36.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W36 manuscripts",
                "-Summary", "W36 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w36.json: 14 articles")
