from pathlib import Path
import asyncio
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
            "-Event", kind, "-Task", "Tistory W30 manuscripts", "-Summary", summary]
    if path:
        args.extend(["-Artifact", str(path)])
    if evidence:
        args.extend(["-Evidence", evidence])
    subprocess.run(args, check=True, capture_output=True)


reports, namespaces = [], {}
for day in range(204, 211):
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
                        "scope": "local asyncio simulation; no remote API or billing claims" if blocks
                        else "design exercise and editorial structure checks"})


async def extra_checks():
    measure = namespaces["AI-D204-1"]["measure"]
    try:
        await measure(0)
    except ValueError:
        pass
    else:
        raise AssertionError("zero concurrency accepted")
    retry = namespaces["AI-D206-1"]["bounded_call"]
    retry_later = namespaces["AI-D206-1"]["RetryLater"]
    calls = 0
    started = asyncio.Event()
    async def always_wait():
        nonlocal calls
        calls += 1
        started.set()
        raise retry_later(5)
    task = asyncio.create_task(retry(always_wait, budget=10, attempts=3))
    await started.wait()
    await asyncio.sleep(0)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    else:
        raise AssertionError("cancellation swallowed")
    assert calls == 1
    return {"zero_concurrency_rejected": True, "cancellation_propagated": True,
            "calls_after_cancellation": calls}


extra = asyncio.run(extra_checks())
report = {"week": 30, "article_count": len(reports), "passed": True,
          "python": sys.version, "reports": reports, "additional_checks": extra}
path = ROOT / "validation_w30.json"
path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
event("MODIFIED", "W30 local validation evidence saved", path)
count = sum(r["executed_code_blocks"] for r in reports)
event("VERIFIED", "W30 article structures and asyncio simulations passed",
      evidence=f"python docs/tistory-ai-annual-20260920/validate_w30.py: 14 articles; {count} snippets; zero concurrency and cancellation propagation passed")
print(json.dumps({"articles": len(reports), "snippets": count, "additional_checks": extra, "passed": True}))
