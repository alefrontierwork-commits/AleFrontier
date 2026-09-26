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
            "-Event", kind, "-Task", "Tistory W36 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(246, 253):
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
                        "scope": "local synthetic release/config/readiness/rollback models and separate Python startup checks; no server or deployment" if blocks
                        else "design exercise and editorial structure checks"})

parse = namespaces["AI-D247-1"]["parse_config"]
base = {"APP_MODE": "test", "DEBUG": "false", "TIMEOUT_SECONDS": "30"}
for raw in ({**base, "TIMEOUT_SECONDS": "999"}, {**base, "TIMEOUT_SECONDS": True}, {**base, "extra": "x"}):
    try:
        parse(raw)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid configuration accepted")
Switch = namespaces["AI-D249-1"]["ReleaseSwitch"]
switch = Switch("v1")
for action in (lambda: switch.rollback(True), lambda: switch.promote("v2", True, 1)):
    try:
        action()
    except ValueError:
        pass
    else:
        raise AssertionError("invalid switch operation accepted")
assert switch.active == "v1" and switch.previous is None
run_child = namespaces["AI-D251-1"]["run_child"]
code, body, errors = run_child({"mode": "production", "limit": 3})
assert code == 2 and body["ready"] is False and errors == ""
report = {"week": 36, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["range/type/extra config rejected", "rollback without prior release and numeric probe rejected without active change", "separate child rejects non-test mode"],
          "unverified": ["package installation", "real server and traffic switch", "external readiness", "data migration", "OS sandbox", "production deployment or rollback"]}
path = ROOT / "validation_w36.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W36 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W36 article structures and synthetic release snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w36.py: 14 articles; {count} snippets; config, switch and separate-process negative tests passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 3, "passed": True}))
