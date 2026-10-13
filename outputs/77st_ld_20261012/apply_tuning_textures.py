"""Import original surface textures and apply them to the saved visual pass."""
import json
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Foundry" / "SourceAssets" / "Textures"
DEST = "/Game/TuningShop/Textures"
MATERIAL_DEST = "/Game/TuningShop/Materials"
REPORT = ROOT / "evidence" / "tuning_texture_pass.json"
ASSETS = unreal.EditorAssetLibrary
TOOLS = unreal.AssetToolsHelpers.get_asset_tools()
LIB = unreal.MaterialEditingLibrary


def texture(stem):
    source = SOURCE / (stem + ".png")
    if not source.is_file():
        raise RuntimeError("source texture missing: " + str(source))
    task = unreal.AssetImportTask()
    task.set_editor_property("filename", str(source))
    task.set_editor_property("destination_path", DEST)
    task.set_editor_property("destination_name", stem)
    task.set_editor_property("automated", True)
    task.set_editor_property("replace_existing", True)
    task.set_editor_property("save", True)
    TOOLS.import_asset_tasks([task])
    asset = unreal.load_asset(DEST + "/" + stem)
    if not isinstance(asset, unreal.Texture2D):
        raise RuntimeError("texture import failed: " + stem)
    return asset


def material(stem, image, roughness):
    path = MATERIAL_DEST + "/" + stem
    if ASSETS.does_asset_exist(path):
        return ASSETS.load_asset(path)
    m = TOOLS.create_asset(stem, MATERIAL_DEST, unreal.Material,
                           unreal.MaterialFactoryNew())
    sample = LIB.create_material_expression(m, unreal.MaterialExpressionTextureSample,
                                            -420, 0)
    sample.set_editor_property("texture", image)
    LIB.connect_material_property(sample, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
    rough = LIB.create_material_expression(m, unreal.MaterialExpressionConstant,
                                           -420, 180)
    rough.set_editor_property("r", roughness)
    LIB.connect_material_property(rough, "", unreal.MaterialProperty.MP_ROUGHNESS)
    LIB.recompile_material(m)
    ASSETS.save_loaded_asset(m)
    return m


def run():
    concrete = texture("T_ZeroGarageConcrete")
    steel = texture("T_ZeroPaintedSteel")
    floor_mat = material("M_Visual_GarageConcrete", concrete, .89)
    wall_mat = material("M_Visual_PaintedSteel", steel, .72)
    level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not level.load_level("/Game/TuningShop/Maps/L_TuningRun"):
        raise RuntimeError("tuning map not loaded")
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    floor_count = wall_count = 0
    for actor in actors:
        if not isinstance(actor, unreal.StaticMeshActor):
            continue
        label = actor.get_actor_label()
        if label.endswith("_Floor") or ("Visual_" in label and "_FloorPlate_" in label):
            actor.static_mesh_component.set_material(0, floor_mat)
            floor_count += 1
        elif "_Wall_" in label or (label.startswith("Visual_") and
                ("_BackBand_" in label or "_BackPillar_" in label)):
            actor.static_mesh_component.set_material(0, wall_mat)
            wall_count += 1
    if floor_count < 70 or wall_count < 70:
        raise RuntimeError(f"too few surface assignments: floor={floor_count} wall={wall_count}")
    if not level.save_current_level():
        raise RuntimeError("textured map failed to save")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    REPORT.write_text(json.dumps({"status": "PASS", "floor_actors": floor_count,
                                  "wall_actors": wall_count,
                                  "texture_assets": [str(concrete.get_path_name()),
                                                     str(steel.get_path_name())]},
                                 ensure_ascii=False, indent=2), encoding="utf-8")


try:
    run()
    unreal.SystemLibrary.quit_editor()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    raise
