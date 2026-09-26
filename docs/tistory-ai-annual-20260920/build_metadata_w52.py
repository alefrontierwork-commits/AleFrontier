from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (358, 1, "다음 해 후보를 업무 문제·영향·반복 근거·검증 부담으로 비교하고 첫 산출물과 보류 조건을 정해요.", ["업무우선순위", "다음해계획", "문제정의", "검증산출물", "재검토조건"]),
    (358, 2, "도구 체험과 업무 성과를 구분하고 같은 입력·수락 기준·종료 조건을 가진 작은 실험을 설계해요.", ["도구실험", "업무목적", "비교기준", "학습목표", "실험범위"]),
    (359, 1, "시스템의 사용·책임·의존성을 확인하고 유지·보관·실행 중단·삭제의 계획과 실제 상태를 나눠요.", ["시스템유지", "종료계획", "의존성", "보관조건", "운영책임"]),
    (359, 2, "구현 품질과 현재 적합성을 따로 평가하고 대체 흐름·전환 부담·남길 근거로 유지 여부를 검토해요.", ["도구적합성", "구현품질", "유지판단", "대체흐름", "학습보존"]),
    (360, 1, "첫 분기 목표를 산출물·검증·선행 작업으로 나누고 누락 참조와 순환을 검사하는 합성 계획 코드를 만들어요.", ["분기계획", "Python", "선행관계", "산출물", "계획검증"]),
    (360, 2, "고정 목적과 가변 방법을 나누고 관찰 가능한 재검토 신호·영향·수락 기준을 로드맵 변경에 연결해요.", ["로드맵변경", "고정목적", "재검토신호", "범위조정", "변경기록"]),
    (361, 1, "제작·검수·재작업·여유를 합산해 합성 시간과 사용량 예산의 부족분을 검사하고 실제 비용과 구분해요.", ["예산검사", "Python", "검수시간", "재작업", "계획가정"]),
    (361, 2, "하루 두 편 계획에서 초안·검수 대기·준비 완료·실제 발행을 나누고 품질 확인 시간을 확보해요.", ["매일발행", "검수큐", "원고상태", "품질시간", "발행계획"]),
    (362, 1, "후속 글의 선행 계약과 기존 오류를 연결하고 본문·코드·게시 자료·검수 버전의 수정 영향을 정리해요.", ["후속연재", "기존글수정", "의존성", "버전연결", "정정계획"]),
    (362, 2, "실행 오류·과거 적용 조건·새 사례 확장을 구분해 기존 글 업데이트와 새 글의 우선순위를 정해요.", ["글업데이트", "오류정정", "현재적용", "편집우선순위", "검증근거"]),
    (363, 1, "첫 주 작업의 입력·버전·산출물·검증·중단 조건을 한 장으로 묶고 실행 계획과 실제 결과를 나눠요.", ["첫주계획", "인수인계", "실행조건", "검증기준", "중단조건"]),
    (363, 2, "당시 정보와 현재 지식을 나누고 바뀐 전제·유지 근거·전환 부담으로 과거 선택을 재평가해요.", ["선택재평가", "당시정보", "현재필요", "전환검증", "판단기록"]),
    (364, 1, "문제·분기 산출물·예산·유지·변경·첫 주 메모를 연결하고 합성 계획 검사와 실제 실행을 구분해요.", ["로드맵프로젝트", "README", "예산계획", "선행검사", "첫주실행"]),
    (364, 2, "우선순위·순환·예산·종료·변경·인수인계의 여섯 상황에서 빠진 조건과 필요한 근거를 점검해요.", ["로드맵퀴즈", "셀프점검", "예산판단", "의존성", "검수조건"]),
]
assert json.loads((ROOT / "validation_w52.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "자체 합성 Python 선행 구조·예산 산술 로컬 통과; 실제 일정·가격·실행·성과 미검증" if "~~~python" in body
                     else "자체 다음 해 계획 양식과 합성 판단 실습; 구조 검사 통과, 실제 미래 실행·종료·삭제·게시 변경 미주장"})
path = ROOT / "metadata_w52.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W52 manuscripts",
                "-Summary", "W52 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w52.json: 14 articles")
