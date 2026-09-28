import os
import traceback

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "dummy_bp_report.txt")
ASSET_DIR = "/Game/Outant/Blueprints"
ASSET_PATH = f"{ASSET_DIR}/BP_DummyMonster"


def write_report(lines):
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("\n".join(lines) + "\n")


def main():
    unreal.EditorAssetLibrary.make_directory(ASSET_DIR)
    if unreal.EditorAssetLibrary.does_asset_exist(ASSET_PATH):
        unreal.EditorAssetLibrary.delete_asset(ASSET_PATH)

    parent_class = getattr(unreal, "OutantPatrolDummy", None)
    if parent_class is None:
        raise RuntimeError("Native class OutantPatrolDummy is not available")

    factory = unreal.BlueprintFactory()
    factory.set_editor_property("parent_class", parent_class)
    blueprint = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        "BP_DummyMonster",
        ASSET_DIR,
        unreal.Blueprint,
        factory,
    )
    if blueprint is None:
        raise RuntimeError("Could not create BP_DummyMonster")

    unreal.BlueprintEditorLibrary.compile_blueprint(blueprint)
    unreal.EditorAssetLibrary.save_loaded_asset(blueprint)
    generated_class = unreal.EditorAssetLibrary.load_blueprint_class(ASSET_PATH)
    if generated_class is None:
        raise RuntimeError("Generated class could not be loaded")

    write_report([
        "PASS BP_DummyMonster created",
        f"asset={ASSET_PATH}",
        f"parent={parent_class.__name__}",
        f"generated_class={generated_class.get_name()}",
    ])


try:
    main()
except Exception:
    write_report(["FAIL", traceback.format_exc()])
    raise
