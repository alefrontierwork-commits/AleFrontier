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
        valid = (
            isinstance(value, list) and bool(value)
            and all(isinstance(item, str) and item.strip() for item in value)
        ) if field in ("source_facts", "review_rules") else (
            isinstance(value, str) and bool(value.strip())
        )
        if not valid:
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
    source, target = map(Path, sys.argv[1:])
    if source.resolve() == target.resolve():
        raise SystemExit("Input and output must be different files.")
    try:
        workflow = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Cannot read workflow: {exc}") from exc
    errors = validate(workflow)
    if errors:
        raise SystemExit("\n".join(errors))
    with target.open("x", encoding="utf-8") as output:
        output.write(checklist(workflow))
    print(f"Wrote checklist: {sys.argv[2]}")


if __name__ == "__main__":
    main()
