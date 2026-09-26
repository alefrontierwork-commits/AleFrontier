from pathlib import Path
import contextlib
import io
import json
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO / "phi-worker/blog_generator_app"))
from rule_checks import run_rule_checks


def event(kind, summary, path=None, evidence=None):
    args = ["powershell", "-NoProfile", "-File", str(REPO / "scripts/log_obsidian_event.ps1"),
            "-Event", kind, "-Task", "Tistory W53 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(365, 366):
    for slot in (1, 2):
        article_id = f"AI-D{day:03d}-{slot}"
        path = ROOT / "manuscripts" / f"{article_id}.md"
        body = path.read_text(encoding="utf-8")
        rules = run_rule_checks(body, language="한국어")
        assert rules["passed"], (article_id, rules["issues"])
        assert body.count("## 실습:") == 1 and body.count("## 정리:") == 1
        assert all(marker in body for marker in "①②③④⑤⑥")
        for q in range(1, 4):
            answer = re.split(r"\n##", body.split(f"### Q{q}.")[1].split("\n", 1)[1])[0]
            assert len([line for line in answer.splitlines() if line.strip()]) >= 5
        outputs = []
        blocks = re.findall(r"~~~python\n(.*?)\n~~~", body, re.S)
        for block in blocks:
            namespace = {"__name__": "__main__"}
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                exec(compile(block, path.name, "exec"), namespace)
            outputs.append(buffer.getvalue())
            namespaces[article_id] = namespace
        reports.append({"id": article_id, "rule_checks": rules,
                        "executed_code_blocks": len(blocks), "outputs": outputs,
                        "scope": "local synthetic dependency ordering and budget arithmetic; no actual future execution or outcomes" if blocks
                        else "design exercise and editorial structure checks"})

report = {"week": 53, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": [],
          "unverified": ["actual annual learning and publication outcomes", "future first-week execution", "real workflow savings", "system retirement or external changes"]}
assert len(reports) == 2
path = ROOT / "validation_w53.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W53 final article validation evidence saved", path)
event("VERIFIED", "W53 two closing article structures passed",
      evidence="python docs/tistory-ai-annual-20260920/validate_w53.py: 2 articles; required sections, six-step exercise and five-line answers checked; no executable code claims")
print(json.dumps({"articles": len(reports), "snippets": 0, "passed": True}))
