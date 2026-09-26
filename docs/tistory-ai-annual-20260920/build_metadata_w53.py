from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
items = [
    (365, 1, "730편 계획과 실제 작성·검증·발행, 학습·구현 근거를 대조하고 확인한 성과와 다음 과제를 결산표로 연결해요.", ["AI연간결산", "730편계획", "실제근거", "검증기록", "학습성과"]),
    (365, 2, "유지할 시스템과 실제 문제 한 개를 골라 다음 첫 주의 입력·출력·검증·예산·중단 조건을 한 장에 정리해요.", ["다음365일", "첫주계획", "시스템유지", "실행메모", "검증조건"]),
]
assert json.loads((ROOT / "validation_w53.json").read_text(encoding="utf-8"))["passed"]
metadata = []
for day, slot, description, tags in items:
    article_id = f"AI-D{day:03d}-{slot}"
    body = (ROOT / "manuscripts" / f"{article_id}.md").read_text(encoding="utf-8")
    sources = [{"title": title, "url": url} for title, url in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", body)]
    assert len(description) <= 150 and len(tags) == 5
    metadata.append({"id": article_id, "title": body.splitlines()[0][2:], "tags": tags,
                     "description": description, "sources": sources,
                     "execution_status": "연말 실제 기록 대조와 다음 첫 주 실행을 위한 자체 절차·합성 판단 실습; 구조 검사 통과, 실제 1년 성과·730편 발행·미래 실행 미주장"})
path = ROOT / "metadata_w53.json"
path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
subprocess.run(["powershell", "-NoProfile", "-File", str(ROOT.parents[1] / "scripts/log_obsidian_event.ps1"),
                "-Event", "MODIFIED", "-Task", "Tistory W53 manuscripts",
                "-Summary", "W53 metadata saved after two closing articles passed validation", "-Artifact", str(path)], check=True)
print("metadata_w53.json: 2 articles")
