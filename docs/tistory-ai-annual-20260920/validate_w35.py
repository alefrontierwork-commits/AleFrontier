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
            "-Event", kind, "-Task", "Tistory W35 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(239, 246):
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
                        "scope": "local synthetic API/state/cancellation and in-process WSGI tests; no socket, external model or deployment" if blocks
                        else "design exercise and editorial structure checks"})

parse = namespaces["AI-D240-1"]["parse_request"]
for raw in (b'{"text":"aaaaaaaaaaaaaaaaaaaaa"}', b'{"text":"x","extra":1}'):
    try:
        parse(raw)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid JSON contract accepted")
read_job = namespaces["AI-D241-1"]["read_job"]
try:
    read_job("missing", "owner-A")
except LookupError:
    pass
else:
    raise AssertionError("missing job returned")
client = namespaces["AI-D244-1"]["local_client"]
assert client(b'{"text":"a","text":"b"}')["status"].startswith("400")
assert client(b'\xff')["status"].startswith("400")
assert client(b'{"text":" "}')["status"].startswith("400")
report = {"week": 35, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports,
          "additional_checks": ["text length and extra JSON field rejected", "missing job denied", "WSGI duplicate key, invalid UTF-8 and blank text rejected"],
          "unverified": ["real HTTP socket/proxy/TLS", "authentication", "external model and remote cancellation", "persistent multi-worker state", "deployment"]}
path = ROOT / "validation_w35.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W35 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W35 article structures and synthetic API snippets passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w35.py: 14 articles; {count} snippets; parser, job and in-process WSGI negative tests passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_check_groups": 3, "passed": True}))
