"""Create a local review checklist from one documented workflow."""
import json
import sys
from pathlib import Path


REQUIRED = ("workflow_name", "trigger", "source_facts", "output", "review_rules")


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


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python workflow_checker.py input.json output.md")
    workflow = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    errors = validate(workflow)
    if errors:
        raise SystemExit("\n".join(errors))
    Path(sys.argv[2]).write_text(checklist(workflow), encoding="utf-8")
    print(f"Wrote checklist: {sys.argv[2]}")


if __name__ == "__main__":
    main()
