"""Local JSON structure precheck; use AWS CloudFormation validator for full validation."""

import json
import sys


def check(template):
    if not isinstance(template, dict):
        raise ValueError("template must be an object")
    if template.get("AWSTemplateFormatVersion") != "2010-09-09":
        raise ValueError("unsupported template format")
    resources = template.get("Resources")
    if not isinstance(resources, dict) or not resources:
        raise ValueError("at least one resource is required")
    for logical_id, resource in resources.items():
        if not logical_id.isalnum() or not isinstance(resource, dict) or not isinstance(resource.get("Type"), str):
            raise ValueError(f"invalid resource {logical_id}")
    return len(resources)


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as handle:
        print(f"local structure check passed: {check(json.load(handle))} resource(s)")
