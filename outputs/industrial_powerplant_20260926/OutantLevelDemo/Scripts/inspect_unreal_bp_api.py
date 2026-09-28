import os
import unreal


project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
report_path = os.path.join(project_dir, "Saved", "BuildReports", "bp_api_report.txt")

targets = [
    "BlueprintEditorLibrary",
    "K2Node_CallFunction",
    "K2Node_Event",
    "K2Node_VariableGet",
    "K2Node_VariableSet",
    "K2Node_CustomEvent",
    "SubobjectDataSubsystem",
    "BlueprintFactory",
    "AIController",
    "NavigationSystemV1",
]

lines = []
for name in targets:
    value = getattr(unreal, name, None)
    lines.append(f"[{name}] exists={value is not None}")
    if value is not None:
        members = [member for member in dir(value) if not member.startswith("_")]
        lines.extend(members)
    lines.append("")

os.makedirs(os.path.dirname(report_path), exist_ok=True)
with open(report_path, "w", encoding="utf-8") as report:
    report.write("\n".join(lines))

