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
            "-Event", kind, "-Task", "Tistory W31 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(211, 218):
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
                        "scope": "local synthetic boundary/structure tests; no LLM attack evaluation or external effects" if blocks
                        else "design exercise and editorial structure checks"})

build = namespaces["AI-D212-1"]["build_payload"]
doc = {"id": "public-1", "revision": "r1", "text": "synthetic"}
for documents in ([doc, doc], [{**doc, "extra": "unexpected"}], [{**doc, "revision": ""}]):
    try:
        build("q", documents, {"public-1"})
    except ValueError:
        pass
    else:
        raise AssertionError("malformed document payload accepted")
gate_ns = namespaces["AI-D213-1"]
before = list(gate_ns["trace"])
for call in (None, {}, {"name": "read_document", "arguments": {"document_id": 1}}):
    try:
        gate_ns["execute_tool"](call, {"public-1"})
    except (ValueError, PermissionError):
        pass
    else:
        raise AssertionError("malformed tool call accepted")
assert gate_ns["trace"] == before

report = {"week": 31, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["duplicate/extra/blank document metadata rejected",
                                "invalid tool shapes and numeric resource rejected before execution"]}
path = ROOT / "validation_w31.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W31 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W31 article structures and synthetic boundary snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w31.py: 14 articles; {count} snippets; payload and tool malformed inputs rejected without execution")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 2, "passed": True}))
