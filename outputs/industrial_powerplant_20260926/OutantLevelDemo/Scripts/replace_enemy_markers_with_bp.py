import os
import traceback

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "enemy_bp_replace_report.txt")
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"
BP_PATH = "/Game/Outant/Blueprints/BP_DummyMonster"

PLACEMENTS = [
    ("M01", -1350, -3050, 20, "melee"),
    ("M02", 1350, -3050, 20, "melee"),
    ("R01", 0, -4200, 20, "ranged"),
    ("M03", -1450, -300, 300, "melee"),
    ("M04", 1250, 800, 300, "melee"),
    ("R02", 1200, -850, 300, "ranged"),
    ("E01", -700, 700, 300, "elite"),
    ("R03", -3050, 950, 600, "ranged"),
    ("M05", 2850, -1300, -90, "melee"),
    ("R04", 2850, -500, -90, "ranged"),
    ("M06", -500, 2700, 720, "melee"),
    ("R05", 900, 2600, 720, "ranged"),
]

MATERIAL_PATHS = {
    "melee": "/Game/Outant/Materials/M_Enemy_Melee",
    "ranged": "/Game/Outant/Materials/M_Enemy_Ranged",
    "elite": "/Game/Outant/Materials/M_Enemy_Elite",
}

ACTORS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
LEVELS = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def write_report(lines):
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("\n".join(lines) + "\n")


def main():
    if not LEVELS.load_level(MAP_PATH):
        raise RuntimeError(f"Could not load {MAP_PATH}")

    remove = []
    for actor in ACTORS.get_all_level_actors():
        label = actor.get_actor_label()
        if label.startswith("ENEMY_") or isinstance(actor, unreal.LevelSequenceActor):
            remove.append(actor)
    if remove:
        ACTORS.destroy_actors(remove)

    monster_class = unreal.EditorAssetLibrary.load_blueprint_class(BP_PATH)
    if monster_class is None:
        raise RuntimeError("BP_DummyMonster generated class is missing")

    materials = {
        key: unreal.EditorAssetLibrary.load_asset(path)
        for key, path in MATERIAL_PATHS.items()
    }
    if any(material is None for material in materials.values()):
        raise RuntimeError("One or more enemy materials are missing")

    lines = [f"removed={len(remove)}"]
    for marker_id, x, y, base_z, enemy_type in PLACEMENTS:
        actor = ACTORS.spawn_actor_from_class(
            monster_class,
            unreal.Vector(x, y, base_z + 90.0),
            unreal.Rotator(),
        )
        if actor is None:
            raise RuntimeError(f"Could not spawn {marker_id}")
        actor.set_actor_label(f"ENEMY_{marker_id}_{enemy_type}")
        actor.set_editor_property("patrol_radius", 100.0)
        actor.set_editor_property("wait_time", 2.0)
        actor.set_editor_property("move_speed", 90.0)
        actor.set_editor_property("patrol_enabled", True)
        marker_mesh = actor.get_component_by_class(unreal.StaticMeshComponent)
        marker_mesh.set_material(0, materials[enemy_type])
        lines.append(
            f"PASS {marker_id} type={enemy_type} home=({x},{y},{base_z + 90.0}) radius=100"
        )

    if not LEVELS.save_current_level():
        raise RuntimeError("Could not save level")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    lines.append("PASS level_sequence_actor=none")
    lines.append(f"PASS spawned={len(PLACEMENTS)}")
    write_report(lines)


try:
    main()
except Exception:
    write_report(["FAIL", traceback.format_exc()])
    raise
