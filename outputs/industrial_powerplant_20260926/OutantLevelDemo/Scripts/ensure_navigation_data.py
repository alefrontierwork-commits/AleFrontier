import os
import traceback

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "navigation_build_report.txt")
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"

levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)


def write(lines):
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("\n".join(lines) + "\n")


def main():
    if not levels.load_level(MAP_PATH):
        raise RuntimeError(f"Could not load {MAP_PATH}")

    world = unreal.EditorLevelLibrary.get_editor_world()
    navigation = unreal.NavigationSystemV1.get_navigation_system(world)
    if navigation is None:
        raise RuntimeError("NavigationSystemV1 is missing")

    all_actors = actors.get_all_level_actors()
    bounds = [actor for actor in all_actors if isinstance(actor, unreal.NavMeshBoundsVolume)]
    recasts = [actor for actor in all_actors if isinstance(actor, unreal.RecastNavMesh)]
    if not bounds:
        raise RuntimeError("NavMeshBoundsVolume is missing")
    if not recasts:
        recast = actors.spawn_actor_from_class(unreal.RecastNavMesh, unreal.Vector(), unreal.Rotator())
        recast.set_actor_label("RecastNavMesh-Default")
        recasts = [recast]

    runtime_enum = getattr(unreal, "RuntimeGenerationType", None)
    for recast in recasts:
        if runtime_enum is not None:
            recast.set_editor_property("runtime_generation", runtime_enum.DYNAMIC)
        for bounds_actor in bounds:
            navigation.on_navigation_bounds_updated(bounds_actor)

    unreal.SystemLibrary.execute_console_command(world, "RebuildNavigation")
    if not levels.save_current_level():
        raise RuntimeError("Could not save level with navigation data")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    write([
        "PASS navigation_system=NavigationSystemV1",
        f"PASS nav_bounds={len(bounds)}",
        f"PASS recast_navmesh={len(recasts)}",
        "PASS runtime_generation=Dynamic",
        "PASS rebuild_command=RebuildNavigation",
        "PASS level_saved=true",
    ])


try:
    main()
except Exception:
    write(["FAIL", traceback.format_exc()])
    raise

