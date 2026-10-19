import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

import workflow_checker as wc  # noqa: E402

TEMPLATE = json.loads((ROOT / "workflow_template.json").read_text(encoding="utf-8"))


def run_cli(tmp_path, workflow):
    src = tmp_path / "in.json"
    out = tmp_path / "out.md"
    src.write_text(json.dumps(workflow, ensure_ascii=False), encoding="utf-8")
    proc = subprocess.run([sys.executable, str(ROOT / "workflow_checker.py"), str(src), str(out)],
                          capture_output=True, text=True, encoding="utf-8")
    return proc, out


def test_template_is_valid_and_safe():
    assert wc.validate(TEMPLATE) == []
    assert wc.safety_findings(TEMPLATE) == []


def test_checklist_lists_every_fact_and_rule():
    text = wc.checklist(TEMPLATE)
    for item in TEMPLATE["source_facts"] + TEMPLATE["review_rules"]:
        assert item in text
    assert text.count("- [ ]") == len(TEMPLATE["source_facts"]) + len(TEMPLATE["review_rules"]) + 1


@pytest.mark.parametrize("field", wc.REQUIRED)
def test_missing_field_rejected(field):
    bad = {k: v for k, v in TEMPLATE.items() if k != field}
    assert f"Missing or invalid {field}." in wc.validate(bad)


def test_blank_list_item_rejected():
    assert "Missing or invalid source_facts." in wc.validate(dict(TEMPLATE, source_facts=["ok", "  "]))


def test_non_object_rejected():
    assert wc.validate(["not", "an", "object"]) == ["Workflow must be a JSON object."]


@pytest.mark.parametrize("value,label", [
    ("Use key sk-abcdefghijklmnopqrstuvwx", "API key"),
    ("password: hunter2", "password"),
    ("Send to buyer@example.com", "email address"),
    ("Card 4111 1111 1111 1111", "card number"),
])
def test_unsafe_content_blocked(value, label):
    findings = wc.safety_findings(dict(TEMPLATE, source_facts=[value]))
    assert any(label in f for f in findings)


def test_cli_writes_checklist(tmp_path):
    proc, out = run_cli(tmp_path, TEMPLATE)
    assert proc.returncode == 0 and out.is_file()


def test_cli_blocks_unsafe_without_writing(tmp_path):
    proc, out = run_cli(tmp_path, dict(TEMPLATE, output="Email it to a@b.co"))
    assert proc.returncode != 0 and "email address" in proc.stderr
    assert not out.exists()


FAILURES = sorted((ROOT / "examples" / "failures").glob("*.json"))
EXPECTED = {
    "01_missing_review_rules": "Missing or invalid review_rules.",
    "02_blank_source_fact": "Missing or invalid source_facts.",
    "03_api_key_in_fact": "API key",
    "04_email_in_output": "email address",
    "05_broken_json": "Input file is not valid JSON (line ",
}


def run_file(tmp_path, src):
    out = tmp_path / "out.md"
    proc = subprocess.run([sys.executable, str(ROOT / "workflow_checker.py"), str(src), str(out)],
                          capture_output=True, text=True, encoding="utf-8")
    return proc, out


def test_five_failure_examples_shipped_and_documented():
    assert [p.stem for p in FAILURES] == sorted(EXPECTED)
    guide = (ROOT / "TROUBLESHOOTING.md").read_text(encoding="utf-8")
    assert all(p.name in guide for p in FAILURES)


@pytest.mark.parametrize("src", FAILURES, ids=lambda p: p.stem)
def test_failure_example_stops_with_documented_message(tmp_path, src):
    proc, out = run_file(tmp_path, src)
    assert proc.returncode != 0 and EXPECTED[src.stem] in proc.stderr
    assert "Traceback" not in proc.stderr and not out.exists()


def test_missing_input_file_has_clear_message(tmp_path):
    proc, out = run_file(tmp_path, tmp_path / "nope.json")
    assert proc.returncode != 0 and "Input file not found" in proc.stderr and "Traceback" not in proc.stderr


def test_non_utf8_input_has_clear_message(tmp_path):
    src = tmp_path / "cp949.json"
    src.write_bytes('{"workflow_name": "주간"}'.encode("cp949"))
    proc, _ = run_file(tmp_path, src)
    assert "not UTF-8" in proc.stderr and "Traceback" not in proc.stderr


def test_utf8_bom_is_accepted(tmp_path):
    src = tmp_path / "bom.json"
    src.write_bytes(b"\xef\xbb\xbf" + json.dumps(TEMPLATE).encode("utf-8"))
    proc, out = run_file(tmp_path, src)
    assert proc.returncode == 0 and out.is_file()
