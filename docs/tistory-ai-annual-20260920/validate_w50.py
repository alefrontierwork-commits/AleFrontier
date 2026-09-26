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
            "-Event", kind, "-Task", "Tistory W50 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(344, 351):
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
                        "scope": "local synthetic scope mapping and requirement status checks; no actual customer agreement or service performance" if blocks
                        else "design exercise and editorial structure checks"})

coverage = namespaces["AI-D346-1"]["coverage"]
scope = namespaces["AI-D346-1"]["scope"]
checks = namespaces["AI-D346-1"]["checks"]
for bad_scope, bad_checks in ((scope + [scope[0]], checks), (scope, checks + [checks[0]]), (scope, [{**checks[0], "criterion": " "}])):
    try:
        coverage(bad_scope, bad_checks)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid scope mapping accepted")
gaps = namespaces["AI-D347-1"]["requirement_gaps"]
assert len(gaps({})["gaps"]) == 4
for bad in ({"unexpected": {}}, {"input_format": {"state": "yes", "evidence_ref": "x"}}, {"input_format": {"state": "confirmed", "evidence_ref": None}}):
    try:
        gaps(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid requirement state accepted")
report = {"week": 50, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["duplicate scope/check and blank criterion rejected", "empty requirements produce four gaps and invalid status/reference rejected"],
          "unverified": ["actual customer agreement", "evidence reference authenticity", "criterion quality", "real service performance", "prices or customer outcomes", "external proposal delivery"]}
path = ROOT / "validation_w50.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W50 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W50 structures and local service-scope snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w50.py: 14 articles; {count} snippets; mapping and requirement status extra checks passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 2, "passed": True}))
