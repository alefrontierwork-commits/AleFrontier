"""Check article structure, minimum length, and Blogger publication settings."""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "phi-worker/blog_generator_app"))
from rule_checks import run_rule_checks

ARTICLES = pathlib.Path(__file__).parent / "articles"
paths = sorted(ARTICLES.glob("*.md"))
if len(paths) != 50:
    raise SystemExit(f"expected 50 articles, found {len(paths)}")

errors = []
for path in paths:
    text = path.read_text(encoding="utf-8")
    result = run_rule_checks(text)
    for heading in ("## 서론", "## 본문 1", "## 본문 2", "## Q&A", "## 결론"):
        if heading not in text:
            errors.append(f"{path.name}: missing {heading}")
    if not result["passed"]:
        errors.append(f"{path.name}: {result['issues']}")
    if not path.stem.endswith("-claude") and "-claude-" not in path.stem:
        for field in ("메타 설명 / Meta description:", "라벨 / Labels:"):
            if field not in text:
                errors.append(f"{path.name}: missing {field}")
        if "메타 설명 / Meta description:" in text:
            meta = text.split("메타 설명 / Meta description:", 1)[1].splitlines()[0].strip()
            if len(meta) > 150:
                errors.append(f"{path.name}: meta length {len(meta)}")
    print(f"{path.name}: score={result['score']} passed={result['passed']}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"{len(paths)} articles passed deterministic checks")
