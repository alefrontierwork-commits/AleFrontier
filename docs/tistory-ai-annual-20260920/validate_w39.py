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
            "-Event", kind, "-Task", "Tistory W39 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(267, 274):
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
                        "scope": "local synthetic integration, failure routing, restore and numeric comparison; no actual service" if blocks
                        else "design exercise and editorial structure checks"})

Service = namespaces["AI-D268-1"]["DemoService"]
for config in ({}, {"max_chars": True}, {"max_chars": 0}, {"max_chars": 201}):
    try:
        Service(config)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid startup accepted")
service = Service({"max_chars": 20})
for payload in ({"text": " "}, {"text": True}, {"text": "a", "extra": 1}):
    try:
        service.submit("a", payload)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid input accepted")
assert service.jobs == {}
run = namespaces["AI-D269-1"]["run_routes"]
calls = []
assert run({"allow_fallback": False}, {"primary": "temporary", "fallback": "ok"}, calls)["state"] == "failed"
assert calls == ["primary"]
calls = []
assert run({"allow_fallback": True}, {}, calls)["reason"] == "unclassified_failure"
assert calls == ["primary"]
Store = namespaces["AI-D270-1"]["SnapshotStore"]
row = {"id": "a", "owner": "u", "state": "succeeded", "chars": 1}
store = Store()
store.restore([row])
for bad in ([row, row], [{**row, "chars": True}], [{**row, "state": "running"}]):
    try:
        store.restore(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid snapshot accepted")
    assert store.read("u", "a")["chars"] == 1
compare = namespaces["AI-D272-1"]["compare_runs"]
base = namespaces["AI-D272-1"]["base"]
candidate = namespaces["AI-D272-1"]["candidate"]
for rows in (candidate["rows"][:1], [], [{**candidate["rows"][0], "ms": -1}]):
    try:
        compare(base, {**candidate, "rows": rows})
    except ValueError:
        pass
    else:
        raise AssertionError("invalid comparison accepted")
report = {"week": 39, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["invalid startup/request fields rejected with empty job storage", "disabled fallback and unknown failures stop after primary", "duplicate/boolean/running snapshots rejected while prior state preserved", "missing/empty/negative measurements rejected"],
          "unverified": ["actual authentication", "HTTP or model calls", "production recovery and storage durability", "real performance and billing", "concurrent requests"]}
path = ROOT / "validation_w39.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W39 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W39 structures and local readiness contract snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w39.py: 14 articles; {count} snippets; integration, failure, restore and comparison extra checks passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 4, "passed": True}))
