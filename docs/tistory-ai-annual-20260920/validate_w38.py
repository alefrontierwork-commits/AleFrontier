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
            "-Event", kind, "-Task", "Tistory W38 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(260, 267):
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
                        "scope": "local synthetic distribution, paired evaluation and review contracts; no models or production collection" if blocks
                        else "design exercise and editorial structure checks"})

profile = namespaces["AI-D261-1"]["profile"]
for chars in (-1, True, 2.5):
    try:
        profile([{"id": "r", "kind": "classify", "chars": chars}], "p")
    except ValueError:
        pass
    else:
        raise AssertionError("invalid character count accepted")
paired = namespaces["AI-D262-1"]["paired"]
old = namespaces["AI-D262-1"]["old"]
new = namespaces["AI-D262-1"]["new"]
for result in ({"a": True}, {"a": 1, "b": True, "c": True, "d": False}):
    try:
        paired(old, {**new, "results": result})
    except ValueError:
        pass
    else:
        raise AssertionError("invalid paired result accepted")
compare = namespaces["AI-D263-1"]["compare_counts"]
for bad in ({"x": -1}, {"x": True}, {"": 20}):
    try:
        compare({"x": 20}, bad, "v1", "v1")
    except ValueError:
        pass
    else:
        raise AssertionError("invalid distribution accepted")
assert compare({"a": 20}, {"b": 20}, "v1", "v1")["score"] == 1
route = namespaces["AI-D265-1"]["review_route"]
for state, done, ids in (("unknown", True, []), ("review", 1, []), ("review", True, ["a", "a"])):
    try:
        route(state, done, ids)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid review state accepted")
report = {"week": 38, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["negative/boolean/noninteger character counts rejected", "missing/nonboolean paired results rejected", "invalid counts rejected and disjoint distribution score checked", "unknown/nonboolean/duplicate review data rejected"],
          "unverified": ["production collection", "actual model evaluation", "statistical detection performance", "notification delivery", "configuration changes"]}
path = ROOT / "validation_w38.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W38 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W38 article structures and synthetic comparison snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w38.py: 14 articles; {count} snippets; profile, pair, distribution and routing extra checks passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 4, "passed": True}))
