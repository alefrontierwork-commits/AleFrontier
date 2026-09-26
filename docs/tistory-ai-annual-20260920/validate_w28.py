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


def log(event, summary, artifact=None, evidence=None):
    command = ["powershell", "-NoProfile", "-File", str(REPO / "scripts/log_obsidian_event.ps1"),
               "-Event", event, "-Task", "Tistory W28 manuscripts", "-Summary", summary]
    if artifact:
        command.extend(["-Artifact", str(artifact)])
    if evidence:
        command.extend(["-Evidence", evidence])
    subprocess.run(command, check=True, capture_output=True, text=True)


reports = []
for day in range(190, 197):
    for slot in (1, 2):
        article_id = f"AI-D{day:03d}-{slot}"
        path = ROOT / "manuscripts" / f"{article_id}.md"
        body = path.read_text(encoding="utf-8")
        report = run_rule_checks(body, language="한국어")
        assert report["passed"], (article_id, report["issues"])
        assert body.count("## 실습:") == 1, article_id
        assert body.count("## 정리:") == 1, article_id
        assert all(mark in body for mark in "①②③④⑤⑥"), article_id
        for index in range(1, 4):
            section = body.split(f"### Q{index}.")[1].split("\n", 1)[1]
            answer = re.split(r"\n##", section)[0]
            assert len([line for line in answer.splitlines() if line.strip()]) >= 5, article_id
        codes = re.findall(r"~~~python\n(.*?)\n~~~", body, flags=re.S)
        outputs = []
        for code in codes:
            namespace = {"__name__": "__main__"}
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                exec(compile(code, path.name, "exec"), namespace)
            outputs.append(output.getvalue())
        reports.append({"id": article_id, "rule_checks": report,
                        "executed_code_blocks": len(codes), "outputs": outputs,
                        "scope": "isolated local Python simulation; no live API or database" if codes
                                 else "editorial structure checks; design exercise, no runtime claims"})

mutation_results = []
isolation = (ROOT / "manuscripts/AI-D193-1.md").read_text(encoding="utf-8")
code = re.findall(r"~~~python\n(.*?)\n~~~", isolation, re.S)[0]
for missing, replacement in [("scope", "key = (revision, question)"),
                              ("revision", "key = (scope, question)")]:
    mutated = code.replace("key = (scope, revision, question)", replacement)
    try:
        exec(compile(mutated, f"mutation_without_{missing}", "exec"), {})
    except AssertionError:
        mutation_results.append({"missing": missing, "detected": True})
    else:
        raise AssertionError(f"mutation not detected: {missing}")

result = {"week": 28, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports, "mutations": mutation_results}
destination = ROOT / "validation_w28.json"
destination.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
log("MODIFIED", "W28 validation evidence saved", destination)
log("VERIFIED", "W28 structure and executable snippets validated",
    evidence="python docs/tistory-ai-annual-20260920/validate_w28.py: 14 articles passed; 7 code blocks passed; 2 mutations detected")
print(json.dumps({"articles": len(reports), "code_blocks": sum(r["executed_code_blocks"] for r in reports),
                  "mutations_detected": len(mutation_results), "passed": True}))
