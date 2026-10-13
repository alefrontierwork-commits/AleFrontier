"""Import the original Blender workshop meshes into the Unreal project."""
import json
import os
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source_meshes"
DEST = "/Game/TuningShop/Meshes"
REPORT = ROOT / "evidence" / "tuning_prop_import.json"

tasks = []
selection = {name.strip() for name in os.environ.get("TUNING_PROP_NAMES", "").split(",") if name.strip()}
for path in sorted(SOURCE.glob("SM_*.fbx")):
    if selection and path.stem not in selection:
        continue
    task = unreal.AssetImportTask()
    task.set_editor_property("filename", str(path))
    task.set_editor_property("destination_path", DEST)
    task.set_editor_property("destination_name", path.stem)
    task.set_editor_property("automated", True)
    task.set_editor_property("replace_existing", True)
    task.set_editor_property("save", True)
    options = unreal.FbxImportUI()
    options.set_editor_property("import_mesh", True)
    options.set_editor_property("import_as_skeletal", False)
    options.set_editor_property("import_materials", False)
    options.set_editor_property("import_textures", False)
    options.set_editor_property("mesh_type_to_import", unreal.FBXImportType.FBXIT_STATIC_MESH)
    task.set_editor_property("options", options)
    tasks.append(task)

if selection and {Path(task.get_editor_property("filename")).stem for task in tasks} != selection:
    raise RuntimeError("requested prop FBX missing: " + ", ".join(sorted(selection)))

unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
result = []
for task in tasks:
    name = Path(task.get_editor_property("filename")).stem
    mesh = unreal.load_asset(f"{DEST}/{name}")
    if not isinstance(mesh, unreal.StaticMesh):
        raise RuntimeError(f"static mesh missing after import: {name}")
    slots = [str(item.get_editor_property("material_slot_name"))
             for item in mesh.get_editor_property("static_materials")]
    result.append({"name": name, "slots": slots,
                   "imported_paths": [str(p) for p in task.get_editor_property("imported_object_paths")]})

REPORT.write_text(json.dumps({"status": "PASS", "meshes": result}, indent=2), encoding="utf-8")
unreal.SystemLibrary.quit_editor()
