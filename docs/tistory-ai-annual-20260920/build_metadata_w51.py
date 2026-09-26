from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (351, 1, "합성 계획과 산출물을 ID로 대조해 누락·추가·초안·검증·발행을 나누고 실제 연말 근거 확인을 준비해요.", ["연간계획", "Python", "산출물대조", "단계집계", "회고근거"]),
    (351, 2, "글 편수와 설명·재현·실패 수정·새 적용의 학습 근거를 분리해 생산량을 역량으로 과장하지 않아요.", ["학습성과", "글편수", "실행근거", "전이학습", "연간회고"]),
    (352, 1, "반복 오류의 현상·원인 가설·방지 행동·재검사를 연결하고 작업량과 검수 범위를 함께 확인해요.", ["반복오류", "작업습관", "재검사", "검수분모", "개선근거"]),
    (352, 2, "기억에 남는 사건과 전체 추세를 구분하고 기간 누락·분모·선택 기준을 확인하는 회고표를 만들어요.", ["회고편향", "기간기록", "대표사례", "미확인자료", "근거선택"]),
    (353, 1, "실행·재사용·현재 검증을 구분하고 의존성·자료 범위·종료 이유를 근거로 자산 상태를 분류해요.", ["재사용코드", "자산분류", "의존성", "종료실험", "검증상태"]),
    (353, 2, "안 쓰는 도구의 당시 가정과 현재 필요를 나눠 종료 이유·보존할 학습·다음 적용 조건을 기록해요.", ["도구회고", "종료이유", "학습기록", "보관조건", "설계판단"]),
    (354, 1, "합성 검사 비율을 분자·분모로 합산하고 중복·자료 혼합을 거절하며 실제 성과 근거 확인과 구분해요.", ["성과수치", "Python", "분모검사", "자료구분", "연간집계"]),
    (354, 2, "고유 글·버전·검사·발행 사건을 분리하고 현재 수정 상태와 과거 발행 이력을 같은 완료로 세지 않아요.", ["상태집계", "고유글", "버전관리", "발행이력", "중복집계"]),
    (355, 1, "미완료 기능과 구조적 부담을 나누고 현재 영향·의존성·근거로 계속·보류·종료 검토를 정리해요.", ["미완료", "기술부채", "처리방향", "현재영향", "의존성확인"]),
    (355, 2, "과거 시작 여부보다 현재 필요와 앞으로의 검증 부담을 보고 이월·보류·종료 검토 조건을 정해요.", ["이월기준", "다음해계획", "현재목적", "재검토조건", "종료검토"]),
    (356, 1, "성과 주장에 실제 근거와 범위를 붙이고 한계·판단 변화·다음 행동을 연결하는 회고 구조를 만들어요.", ["근거회고", "성과범위", "남은과제", "판단변화", "회고문장"]),
    (356, 2, "반복 오류를 구체적 행동과 분모가 있는 지표로 바꾸고 검수 범위를 줄이지 않는 목표를 설계해요.", ["오류감소목표", "행동목표", "검수범위", "기준선", "생산량"]),
    (357, 1, "계획 대조·수치 검토·자산·미완료 산출물을 묶고 합성 검사와 실제 연간 성과 확인의 범위를 나눠요.", ["연간회고프로젝트", "README", "계획대조", "수치검토", "실제근거"]),
    (357, 2, "편수·상태·분모·기억·미완료의 여섯 상황으로 회고의 잘못된 결론과 필요한 다음 근거를 점검해요.", ["회고퀴즈", "셀프점검", "성과집계", "미확인", "이월판단"]),
]
assert json.loads((ROOT / "validation_w51.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "자체 합성 Python 계획 대조·비율 집계 로컬 통과; 실제 연간 성과·발행·근거 진위 미검증" if "~~~python" in body
                     else "연말 실제 기록에 적용할 자체 회고 양식과 합성 판단 실습; 구조 검사 통과, 실제 미래 성과·삭제·운영 종료 미주장"})
path = ROOT / "metadata_w51.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W51 manuscripts",
                "-Summary", "W51 metadata saved after fourteen articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w51.json: 14 articles")
