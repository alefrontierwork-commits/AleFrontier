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
            "-Event", kind, "-Task", "Tistory W40 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(274, 281):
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
                        "scope": "local synthetic article handoff, work interval and pilot policy contracts; no actual user observation or publishing" if blocks
                        else "design exercise and editorial structure checks"})

check = namespaces["AI-D275-1"]["check_handoff"]
plan = namespaces["AI-D275-1"]["plan"]
draft = namespaces["AI-D275-1"]["draft"]
review = namespaces["AI-D275-1"]["review"]
for bad in ({**review, "id": "other"}, {**review, "decision": "unknown"}, {**review, "blocking_issues": [""]}):
    try:
        check(plan, draft, bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid handoff accepted")
summarize = namespaces["AI-D276-1"]["summarize_work"]
for bad in ([{"start": 0, "end": 0, "kind": "work"}], [{"start": True, "end": 2, "kind": "work"}], [{"start": 0, "end": 2, "kind": "unknown"}]):
    try:
        summarize(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid interval accepted")
rows = namespaces["AI-D276-1"]["rows"]
assert summarize(list(reversed(rows))) == summarize(rows)
scope = namespaces["AI-D278-1"]["scope_check"]
request = namespaces["AI-D278-1"]["request"]
for bad in ({**request, "articles": True}, {**request, "critical_open": -1}, {**request, "private_input": "false"}):
    try:
        scope(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid scope metadata accepted")
assert "channel_outside_pilot" in scope({**request, "channel": "other"})["reasons"]
report = {"week": 40, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["mismatched/unknown/blank review metadata rejected", "zero-length/boolean/unknown intervals rejected and shuffled intervals equivalent", "invalid scope types rejected and other channel excluded"],
          "unverified": ["actual user workflow observation", "real time savings", "article factual quality through schema", "private data detection", "external publication and search performance"]}
path = ROOT / "validation_w40.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W40 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W40 structures and local work-analysis contract snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w40.py: 14 articles; {count} snippets; handoff, interval and scope extra checks passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 3, "passed": True}))
