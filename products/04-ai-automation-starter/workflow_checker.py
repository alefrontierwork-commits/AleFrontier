"""Create a local review checklist from one documented workflow."""
import json
import re
import sys
from pathlib import Path


REQUIRED = ("workflow_name", "trigger", "source_facts", "output", "review_rules")
# Obvious credential or personal-data patterns that must never sit in a workflow file.
UNSAFE_PATTERNS = (
    ("API key", re.compile(r"\b(sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{20,})")),
    ("password", re.compile(r"(?i)\b(password|passwd|비밀번호)\s*[:=]")),
    ("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("card number", re.compile(r"\b(?:\d[ -]?){13,16}\b")),
)


def safety_findings(workflow: dict) -> list[str]:
    text = json.dumps(workflow, ensure_ascii=False)
    return [f"Unsafe content: looks like a {label}. Replace it with a synthetic placeholder."
            for label, pattern in UNSAFE_PATTERNS if pattern.search(text)]


def validate(workflow: dict) -> list[str]:
    if not isinstance(workflow, dict):
        return ["Workflow must be a JSON object."]
    errors = []
    for field in REQUIRED:
        value = workflow.get(field)
        if not value or (isinstance(value, list) and not all(isinstance(item, str) and item.strip() for item in value)):
            errors.append(f"Missing or invalid {field}.")
    return errors


def checklist(workflow: dict) -> str:
    lines = [f"# Review checklist — {workflow['workflow_name']}", "", f"Trigger: {workflow['trigger']}", "", "## Source facts"]
    lines += [f"- [ ] Confirm: {item}" for item in workflow["source_facts"]]
    lines += ["", "## Required output", f"- [ ] Produce: {workflow['output']}", "", "## Review rules"]
    lines += [f"- [ ] Verify: {item}" for item in workflow["review_rules"]]
    lines += ["", "Do not add credentials, private customer data, or unverified facts."]
    return "\n".join(lines) + "\n"


def load_workflow(path: Path):
    """Read the workflow file, turning file and JSON errors into one-line messages."""
    if not path.is_file():
        raise SystemExit(f"Input file not found: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except UnicodeDecodeError:
        raise SystemExit("Input file is not UTF-8 text. Save it as UTF-8 and run again.")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Input file is not valid JSON (line {exc.lineno}, column {exc.colno}): {exc.msg}.")


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python workflow_checker.py input.json output.md")
    workflow = load_workflow(Path(sys.argv[1]))
    errors = validate(workflow)
    if not errors:
        errors = safety_findings(workflow)
    if errors:
        raise SystemExit("\n".join(errors))
    Path(sys.argv[2]).write_text(checklist(workflow), encoding="utf-8")
    print(f"Wrote checklist: {sys.argv[2]}")


if __name__ == "__main__":
    main()
