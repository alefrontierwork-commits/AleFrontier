from pathlib import Path
from tempfile import TemporaryDirectory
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
            "-Event", kind, "-Task", "Tistory W33 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(225, 232):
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
                        "scope": "local synthetic policy/mock execution; temporary synthetic files where stated; no external transfer or credentials" if blocks
                        else "design exercise and editorial structure checks"})

read_allowed = namespaces["AI-D226-1"]["read_allowed"]
with TemporaryDirectory(prefix="scope-extra-") as folder:
    root = Path(folder)
    (root / "large.txt").write_text("SYNTHETIC" * 10, encoding="utf-8")
    (root / "bad.bin").write_bytes(b"synthetic")
    for filename, limit, error in (("large.txt", 4, ValueError), ("bad.bin", 100, PermissionError)):
        try:
            read_allowed(root, filename, limit)
        except error:
            pass
        else:
            raise AssertionError("file boundary accepted")
run = namespaces["AI-D230-1"]["execute_checked"]
executions = []
try:
    run({"policy_version": True, "action": "read", "resource": "document-017"}, 1, {"document-017"}, executions)
except ValueError:
    pass
else:
    raise AssertionError("bool version accepted")
assert executions == []
diagnostic = namespaces["AI-D229-2"]["diagnostic_config"]
for data in ({"mode": "SYNTHETIC_SECRET", "timeout_seconds": 1}, {"mode": "test", "timeout_seconds": True}):
    try:
        diagnostic(data)
    except ValueError:
        pass
    else:
        raise AssertionError("unsafe diagnostic value accepted")

report = {"week": 33, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["oversized and non-text temporary files rejected", "boolean policy version rejected without execution", "unexpected diagnostic mode and boolean timeout rejected"],
          "unverified": ["symlink creation and races", "OS sandbox", "real network destinations", "real credentials and revocation"]}
path = ROOT / "validation_w33.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W33 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W33 article structures and synthetic permission snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w33.py: 14 articles; {count} snippets; file-size, policy-version and diagnostic negative tests passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 3, "passed": True}))
