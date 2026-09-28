import os

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "navigation_state_report.txt")
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"

levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
levels.load_level(MAP_PATH)
world = unreal.EditorLevelLibrary.get_editor_world()
navigation = unreal.NavigationSystemV1.get_navigation_system(world)

lines = [
    f"world={world.get_name() if world else 'none'}",
    f"navigation_system={navigation.get_name() if navigation else 'none'}",
]
for actor in actors.get_all_level_actors():
    if isinstance(actor, unreal.NavMeshBoundsVolume) or isinstance(actor, unreal.RecastNavMesh):
        lines.append(
            f"actor label={actor.get_actor_label()} class={actor.get_class().get_name()} "
            f"location={actor.get_actor_location()} scale={actor.get_actor_scale3d()}"
        )

if navigation:
    lines.append(f"navigation_members={','.join(member for member in dir(navigation) if 'build' in member.lower() or 'nav' in member.lower())}")

os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
with open(REPORT_PATH, "w", encoding="utf-8") as report:
    report.write("\n".join(lines) + "\n")

