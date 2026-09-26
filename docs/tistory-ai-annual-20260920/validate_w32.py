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
            "-Event", kind, "-Task", "Tistory W32 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(218, 225):
    for slot in (1, 2):
        article_id = f"AI-D{day:03d}-{slot}"
        path = ROOT / "manuscripts" / f"{article_id}.md"
        body = path.read_text(encoding="utf-8")
        rules = run_rule_checks(body, language="한국어")
        assert rules["passed"], (article_id, rules["issues"])
        assert body.count("## 실습:") == 1 and body.count("## 정리:") == 1
        assert all(marker in body for marker in "①②③④⑤⑥")
        for q in range(1, 4):
            text = body.split(f"### Q{q}.")[1].split("\n", 1)[1]
            answer = re.split(r"\n##", text)[0]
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
                        "scope": "local synthetic fields, regex, event and state checks; no service or deletion validation" if blocks
                        else "design exercise and editorial structure checks"})

status = namespaces["AI-D222-1"]["deletion_status"]
for receipts in ({"unknown": "x"}, {"source": " "}, None):
    try:
        status(receipts)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid receipts accepted")
assert status({name: "not-a-real-receipt" for name in ("source", "index", "cache")})["state"] == "confirmed"
event_builder = namespaces["AI-D220-1"]["failure_event"]
for trace in (True, 0, -1, "1"):
    try:
        event_builder(RuntimeError("SYNTHETIC"), trace)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid trace accepted")
case_validator = namespaces["AI-D223-2"]["validate_cases"]
for rows in ([{}], [{"id": "a", "purpose": "x", "text": "", "expected": "x"}]):
    try:
        case_validator(rows)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid synthetic cases accepted")

report = {"week": 32, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["unknown/blank/malformed receipts rejected; fabricated nonblank receipt passes shape only",
                                "invalid trace numbers rejected", "malformed synthetic case rows rejected"]}
path = ROOT / "validation_w32.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W32 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W32 article structures and synthetic privacy snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w32.py: 14 articles; {count} snippets; receipt, trace and case negative tests passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 3, "passed": True}))
