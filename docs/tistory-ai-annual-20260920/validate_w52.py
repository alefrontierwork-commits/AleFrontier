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
            "-Event", kind, "-Task", "Tistory W52 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(358, 365):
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

order = namespaces["AI-D360-1"]["plan_order"]
tasks = namespaces["AI-D360-1"]["tasks"]
for bad in (tasks + [tasks[0]], [{**tasks[0], "deps": ["missing"]}], [{**tasks[0], "output": " "}]):
    try:
        order(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid quarter plan accepted")
assert order([]) == []
budget = namespaces["AI-D361-1"]["budget_check"]
tasks = namespaces["AI-D361-1"]["tasks"]
capacity = namespaces["AI-D361-1"]["capacity"]
reserve = namespaces["AI-D361-1"]["reserve"]
for bad in (tasks + [tasks[0]], [{**tasks[0], "review": True}], [{**tasks[0], "rework": -1}]):
    try:
        budget(bad, capacity, reserve)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid budget task accepted")
try:
    budget(tasks, capacity, {"minutes": 301, "units": 10})
except ValueError:
    pass
else:
    raise AssertionError("reserve above capacity accepted")
report = {"week": 52, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["duplicate/unknown-dependency/blank-output plans rejected; empty plan valid", "duplicate/boolean/negative budget tasks and excessive reserve rejected"],
          "unverified": ["actual next-year schedule", "real time or price estimates", "permissions and data access", "system retirement and deletion", "external article updates or publication"]}
path = ROOT / "validation_w52.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W52 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W52 structures and local roadmap snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w52.py: 14 articles; {count} snippets; dependency and budget extra checks passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 2, "passed": True}))
