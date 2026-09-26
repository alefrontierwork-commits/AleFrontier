from pathlib import Path
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
weeks = list(range(28, 41)) + [50, 51, 52, 53]
ids, hashes = set(), set()
week_results = []
minimum = (10**9, "")
snippets = 0
for week in weeks:
    metadata = json.loads((ROOT / f"metadata_w{week}.json").read_text(encoding="utf-8"))
    validation = json.loads((ROOT / f"validation_w{week}.json").read_text(encoding="utf-8"))
    assert validation["passed"]
    expected = 2 if week == 53 else 14
    assert len(metadata) == expected
    for item in metadata:
        article_id = item["id"]
        assert article_id not in ids
        ids.add(article_id)
        body = (ROOT / "manuscripts" / (article_id + ".md")).read_text(encoding="utf-8")
        digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
        assert digest not in hashes
        hashes.add(digest)
        assert body.splitlines()[0][2:] == item["title"]
        assert len(item["tags"]) == 5 and len(item["description"]) <= 150
        assert body.count("## 실습:") == body.count("## Q&A") == body.count("## 정리:") == 1
        assert len(re.findall(r"^### Q[123]\.", body, re.M)) == 3
        assert all(mark in body for mark in "①②③④⑤⑥")
        assert "> 이 글에서 배울 내용:" in body
        pre_qa = body.split("## Q&A")[0]
        assert len(pre_qa) >= 1500
        minimum = min(minimum, (len(pre_qa), article_id))
        snippets += body.count("~~~python")
    week_results.append({"week": week, "articles": len(metadata), "recorded_week_validation_passed": True})
assert len(ids) == 226
result = {"articles": len(ids), "python_snippets": snippets, "minimum_pre_qa_chars": minimum,
          "weeks": week_results, "passed": True,
          "scope": "Current manuscript and metadata consistency plus presence of prior passing weekly validation records; not a rerun of all earlier snippets or external publication check"}
path = ROOT / "audit_assigned_w28_w40_w50_w53.json"
path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
for event, summary in (("MODIFIED", "Assigned article coverage evidence saved"),
                       ("VERIFIED", "All 226 assigned manuscripts and metadata passed coverage consistency audit")):
    command = ["powershell", "-NoProfile", "-File", str(REPO / "scripts/log_obsidian_event.ps1"),
               "-Event", event, "-Task", "Tistory assigned manuscripts audit", "-Summary", summary]
    if event == "MODIFIED":
        command += ["-Artifact", str(path)]
    else:
        command += ["-Evidence", "python docs/tistory-ai-annual-20260920/audit_assigned_w28_w40_w50_w53.py: 226 unique manuscripts, 17 metadata groups, required structures and prior passing weekly records checked"]
    subprocess.run(command, check=True, capture_output=True)
print(json.dumps({"articles": len(ids), "python_snippets": snippets, "minimum_pre_qa_chars": minimum,
                  "weeks": len(weeks), "passed": True}))
