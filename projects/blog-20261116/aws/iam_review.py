"""Conservative local lint for the sample IAM policy, not AWS evaluation."""

import json
import sys


def findings(policy):
    if not isinstance(policy, dict):
        return ["policy must be an object"]
    issues = []
    if policy.get("Version") != "2012-10-17":
        issues.append("unexpected policy version")
    statements = policy.get("Statement")
    if not isinstance(statements, list) or not statements:
        return issues + ["Statement must be a nonempty list"]
    for index, statement in enumerate(statements):
        if not isinstance(statement, dict):
            issues.append(f"statement {index}: must be an object")
            continue
        if statement.get("Effect") != "Allow":
            issues.append(f"statement {index}: only explicit Allow is covered by this exercise")
        actions = statement.get("Action", [])
        actions = [actions] if isinstance(actions, str) else actions
        resources = statement.get("Resource", [])
        resources = [resources] if isinstance(resources, str) else resources
        if not isinstance(actions, list) or not actions or any(not isinstance(action, str) or "*" in action for action in actions):
            issues.append(f"statement {index}: wildcard or empty Action")
        if not isinstance(resources, list) or not resources or any(not isinstance(resource, str) or "*" in resource for resource in resources):
            issues.append(f"statement {index}: wildcard or empty Resource")
    return issues


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as handle:
        issues = findings(json.load(handle))
    print("\n".join(issues) if issues else "local checks passed; AWS authorization is untested")
    raise SystemExit(bool(issues))
