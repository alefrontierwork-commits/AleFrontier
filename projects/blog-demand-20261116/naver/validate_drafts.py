"""Check the ten Naver drafts against the local article contract."""

from pathlib import Path
import re
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / "phi-worker" / "blog_generator_app"))
from rule_checks import run_rule_checks

files = sorted((Path(__file__).parent / "articles").glob("*.md"))
if len(files) != 10:
    raise SystemExit(f"Expected 10 drafts, found {len(files)}")

issues = []
for file in files:
    body = file.read_text(encoding="utf-8")
    result = run_rule_checks(body)
    if not result["passed"]:
        issues.append(f"{file.name}: {result['issues']}")
    if len(re.findall(r"^### Q[1-3]\.", body, re.M)) != 3:
        issues.append(f"{file.name}: Q&A heading count")
    if len(re.findall(r"^[①②③④⑤⑥] ", body, re.M)) != 6:
        issues.append(f"{file.name}: practice step count")
    if len(re.findall(r"^### ", body.split("## 본문 2.", 1)[0], re.M)) != 4:
        issues.append(f"{file.name}: concept count")
    for field in ("메타 문장:", "키워드:", "공식 자료:", "주간 프로젝트:"):
        if field not in body:
            issues.append(f"{file.name}: missing {field}")
    print(f"{file.name}: score={result['score']} passed={result['passed']}")

if issues:
    raise SystemExit("\n".join(issues))
print("10 Naver drafts passed deterministic checks")
