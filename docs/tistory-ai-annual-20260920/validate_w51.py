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
            "-Event", kind, "-Task", "Tistory W51 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(351, 358):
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
                        "scope": "local synthetic annual reconciliation and rate aggregation; no actual annual performance or publication evidence" if blocks
                        else "design exercise and editorial structure checks"})

reconcile = namespaces["AI-D351-1"]["reconcile"]
planned = namespaces["AI-D351-1"]["planned"]
artifacts = namespaces["AI-D351-1"]["artifacts"]
for bad_plan, bad_artifacts in ((planned + [planned[0]], artifacts), (planned, [{"id": "a", "stage": "ready"}]), (planned, [{"id": " ", "stage": "draft"}])):
    try:
        reconcile(bad_plan, bad_artifacts)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid annual catalog accepted")
assert reconcile([], artifacts)["matched"] == 0
rate = namespaces["AI-D354-1"]["aggregate_rate"]
rows = namespaces["AI-D354-1"]["rows"]
for bad in (rows + [rows[0]], [{**rows[0], "passed": 3}], [{**rows[0], "total": True}], [{**rows[0], "evidence_ref": " "}]):
    try:
        rate(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid annual metric accepted")
assert rate([{**rows[0], "passed": 0, "total": 0}])["percent"] is None
report = {"week": 51, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["duplicate plan and invalid artifact states rejected; empty plan keeps extras separate", "duplicate/over-denominator/boolean/blank-reference metrics rejected; zero denominator remains missing"],
          "unverified": ["actual annual artifact counts", "publication receipts", "evidence reference authenticity", "real learning or time savings", "asset deletion and service retirement"]}
path = ROOT / "validation_w51.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W51 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W51 structures and local retrospective snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w51.py: 14 articles; {count} snippets; catalog and rate extra checks passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 2, "passed": True}))
