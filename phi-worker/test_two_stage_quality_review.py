import json
import sys

import pytest

from orchestration import Coordinator
from two_stage_quality_review import (apply_claude_first, apply_codex_second,
                                      export_claude_first, export_codex_second)


def _setup(tmp_path):
    root = tmp_path / "state"; queue = tmp_path / "queue"; output = tmp_path / "packets"
    c = Coordinator(root, queue)
    c.enqueue("PILOT-review", "product", "synthetic", "test")
    evidence = tmp_path / "evidence.txt"; evidence.write_text("checked", encoding="utf-8")
    for role in ("codex", "codex"):
        work = c.claim("builder", role)
        c.finish(work["id"], work["token"], evidence)
    manifest = tmp_path / "verify.json"
    manifest.write_text(json.dumps({"checks": [{"command": [sys.executable, "-c", "print('1 passed')"], "exit_code": 0, "skipped": 0, "log": str(evidence), "sha256": __import__("hashlib").sha256(evidence.read_bytes()).hexdigest()}]}), encoding="utf-8")
    work = c.claim("verifier", "verification"); c.finish(work["id"], work["token"], manifest)
    inputs = {row["id"]: row["digest"] for row in c.snapshot() if row["kind"] in ("build", "verify")}
    return root, output, inputs


def test_claude_must_be_first_and_codex_requires_reproduction(tmp_path):
    root, output, inputs = _setup(tmp_path)
    with pytest.raises(RuntimeError): export_codex_second(root, "PILOT-review", output)
    packet = export_claude_first(root, "PILOT-review", output)
    assert json.loads(packet.read_text(encoding="utf-8"))["stage"] == "CLAUDE_FIRST"
    assert packet.with_suffix(".json.sha256").is_file()
    claude_file = tmp_path / "claude.json"
    claude_file.write_text(json.dumps({"reviewer": "Claude", "verdict": "PASS", "criteria": ["Evidence complete"], "unresolved": [], "inputs": inputs}), encoding="utf-8")
    apply_claude_first(root, "PILOT-review", claude_file, output)
    codex = export_codex_second(root, "PILOT-review", output)
    assert json.loads(codex.read_text(encoding="utf-8"))["stage"] == "CODEX_SECOND"
    codex_file = tmp_path / "codex.json"
    codex_file.write_text(json.dumps({"reviewer": "Codex", "verdict": "PASS", "criteria": ["Reproduced"], "unresolved": [], "inputs": inputs, "reproduced_commands": [{"command": "pytest", "exit_code": 0, "skipped": 0}]}), encoding="utf-8")
    assert apply_codex_second(root, "PILOT-review", codex_file, output).is_file()


def test_rejects_wrong_order_and_unresolved_reviews(tmp_path):
    root, output, inputs = _setup(tmp_path)
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"reviewer": "Claude", "verdict": "PASS", "criteria": ["x"], "unresolved": ["fix"], "inputs": inputs}), encoding="utf-8")
    with pytest.raises(ValueError): apply_claude_first(root, "PILOT-review", bad, output)
