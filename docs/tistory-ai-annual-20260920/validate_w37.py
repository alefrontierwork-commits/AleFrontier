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
            "-Event", kind, "-Task", "Tistory W37 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(253, 260):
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
                        "scope": "local synthetic metric aggregation, alert and display contracts; no production collection, prices or notifications" if blocks
                        else "design exercise and editorial structure checks"})

aggregate = namespaces["AI-D254-1"]["aggregate"]
rows = namespaces["AI-D254-1"]["rows"]
for bad in (rows + [rows[0]], [{**rows[0], "usage_units": -1}], [{**rows[0], "ok": False}]):
    try:
        aggregate(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid metric rows accepted")
Alert = namespaces["AI-D255-1"]["ErrorAlert"]
for pair in ((10, 11), (-1, 0), (True, 0)):
    try:
        Alert().observe(*pair)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid alert counts accepted")
symptoms = namespaces["AI-D256-1"]["symptoms"]
for baseline in (0, float("nan"), float("inf"), True):
    try:
        symptoms({"requests": 10, "errors": 1, "usage": 20}, baseline)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid baseline accepted")
report = {"week": 37, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["duplicate/negative/inconsistent evaluation rows rejected", "impossible/negative/boolean alert counts rejected", "zero/NaN/infinite/boolean baseline rejected"],
          "unverified": ["production collection", "actual prices or billing", "representative quality evaluation", "notification delivery", "rendered dashboard"]}
path = ROOT / "validation_w37.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W37 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W37 article structures and synthetic monitoring snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w37.py: 14 articles; {count} snippets; metric, count and baseline negative tests passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 3, "passed": True}))
