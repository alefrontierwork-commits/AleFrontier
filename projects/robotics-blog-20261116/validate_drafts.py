"""Check the ten robotics draft files for structure and Blogger metadata."""

import pathlib
import sys


ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "phi-worker/blog_generator_app"))
from rule_checks import run_rule_checks


drafts = sorted((pathlib.Path(__file__).parent / "drafts").glob("*.md"))
if len(drafts) != 10:
    raise SystemExit(f"expected 10 drafts, found {len(drafts)}")

failures = []
for path in drafts:
    content = path.read_text(encoding="utf-8")
    result = run_rule_checks(content)
    if path.name[:2] not in {"01", "06"}:
        if "메타 설명 / Meta description:" not in content or "라벨 / Labels:" not in content:
            failures.append(f"{path.name}: missing Blogger metadata")
        else:
            meta = content.split("메타 설명 / Meta description:", 1)[1].splitlines()[0].strip()
            if len(meta) > 150:
                failures.append(f"{path.name}: meta length {len(meta)} > 150")
    if not result["passed"]:
        failures.append(f"{path.name}: {result['issues']}")
    print(f"{path.name}: score={result['score']} passed={result['passed']}")

if failures:
    raise SystemExit("\n".join(failures))
print("10 robotics drafts passed deterministic checks")
