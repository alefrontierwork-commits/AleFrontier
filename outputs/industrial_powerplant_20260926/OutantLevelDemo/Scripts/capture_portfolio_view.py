import os
import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUTPUT_PATH = os.path.join(
    PROJECT_DIR,
    "Portfolio_Output",
    "assets",
    "blockout_current_isometric.png",
)
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"


levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

if not levels.load_level(MAP_PATH):
    raise RuntimeError(f"Could not load level: {MAP_PATH}")

camera = None
for actor in actors.get_all_level_actors():
    if actor.get_actor_label() == "CAM_Portfolio_Isometric":
        camera = actor
        break

if camera is None:
    raise RuntimeError("CAM_Portfolio_Isometric was not found")

camera.set_editor_property("auto_activate_for_player", unreal.AutoReceiveInput.PLAYER0)
if not levels.save_current_level():
    raise RuntimeError("Could not save camera activation to the level")
unreal.log("PORTFOLIO_CAMERA_ACTIVATED")
