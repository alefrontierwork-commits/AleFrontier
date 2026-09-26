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
            "-Event", kind, "-Task", "Tistory W29 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports = []
namespaces = {}
for day in range(197, 204):
    for slot in (1, 2):
        article_id = f"AI-D{day:03d}-{slot}"
        path = ROOT / "manuscripts" / f"{article_id}.md"
        text = path.read_text(encoding="utf-8")
        check = run_rule_checks(text, language="한국어")
        assert check["passed"], (article_id, check["issues"])
        assert text.count("## 실습:") == 1
        assert text.count("## 정리:") == 1
        assert all(marker in text for marker in "①②③④⑤⑥")
        assert not re.search(r"[\u3040-\u30ff]", text), article_id
        for q in range(1, 4):
            section = text.split(f"### Q{q}.")[1].split("\n", 1)[1]
            answer = re.split(r"\n##", section)[0]
            assert len([line for line in answer.splitlines() if line.strip()]) >= 5
        blocks = re.findall(r"~~~python\n(.*?)\n~~~", text, re.S)
        outputs = []
        for block in blocks:
            namespace = {"__name__": "__main__"}
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                exec(compile(block, path.name, "exec"), namespace)
            outputs.append(output.getvalue())
            namespaces[article_id] = namespace
        reports.append({"id": article_id, "rule_checks": check,
                        "executed_code_blocks": len(blocks), "outputs": outputs,
                        "scope": "local synthetic simulation; no external model or API" if blocks
                        else "design exercise and editorial structure checks; no operational claim"})

checks = []
shape = namespaces["AI-D199-1"]["valid_shape"]
assert not shape({"answer": "sample"})
assert not shape({"answer": "sample", "source_ids": [""]})
assert shape({"answer": "sample", "source_ids": ["nonexistent-id"]})
checks.append("shape checker rejects missing/blank sources but does not establish factuality")
summary = namespaces["AI-D202-1"]["summarize"]
assert summary([(1, False, False)])["cost_per_valid"] is None
for rows in ([], [(1, False, True)], [(-1, True, True)]):
    try:
        summary(rows)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid summary accepted")
checks.append("empty/inconsistent/negative-cost evaluations rejected; zero-valid denominator is None")

report_path = ROOT / "validation_w29.json"
report = {"week": 29, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports, "additional_checks": checks}
report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W29 local validation evidence saved", report_path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W29 article structures and snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w29.py: 14 articles; {count} snippets; shape and summary edge cases passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": len(checks), "passed": True}))
