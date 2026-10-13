"""Capture the saved tuning shop level from top and quarter-view cameras."""
import json
import os
import time
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ue_shots" / "tuning"
OUT.mkdir(parents=True, exist_ok=True)
REPORT = ROOT / "evidence" / "tuning_map_capture.json"
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
if not level.load_level("/Game/TuningShop/Maps/L_TuningRun"):
    raise RuntimeError("cannot load tuning shop map")

world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
target = unreal.RenderingLibrary.create_render_target2d(
    world, 1600, 1000, unreal.TextureRenderTargetFormat.RTF_RGBA8)
capture = actors.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(0, 0, 0))
component = capture.get_component_by_class(unreal.SceneCaptureComponent2D)
component.set_editor_property("texture_target", target)
component.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
component.set_editor_property("capture_every_frame", False)

shots = [
    ("Tuning_Top_All", 0, 1500, 11000, 17500),
    ("Tuning_Hub", 0, 0, 3200, 3200),
    ("Tuning_Intake", 2600, 0, 3400, 3400),
    ("Tuning_Parts", 0, -2600, 3400, 3400),
    ("Tuning_Workshop", -2600, 0, 3400, 3400),
    ("Tuning_Dyno", 0, 2600, 3400, 3400),
    ("Tuning_Final", 0, 5600, 3800, 4200),
]
requested = {item.strip() for item in os.environ.get("TUNING_CAPTURE_NAMES", "").split(",") if item.strip()}
if requested:
    shots = [shot for shot in shots if shot[0] in requested]
if not shots:
    raise RuntimeError("no capture shots selected")
queue = [shots[0]] + shots
state = {"pending": None, "files": [], "next": time.monotonic() + 15}


def finish(status, **more):
    REPORT.write_text(json.dumps({"status": status, **more}, indent=2), encoding="utf-8")
    unreal.unregister_slate_post_tick_callback(handle)
    unreal.SystemLibrary.quit_editor()


def tick(_):
    try:
        if time.monotonic() < state["next"]:
            return
        if state["pending"]:
            unreal.RenderingLibrary.export_render_target(world, target, str(OUT), state["pending"] + ".png")
            state["files"].append(state["pending"])
            state["pending"] = None
        if not queue:
            finish("PASS", files=state["files"], output=str(OUT))
            return
        name, x, y, z, width = queue.pop(0)
        capture.set_actor_location_and_rotation(unreal.Vector(x, y, z), unreal.Rotator(0, -90, 0), False, False)
        component.set_editor_property("projection_type", unreal.CameraProjectionMode.ORTHOGRAPHIC)
        component.set_editor_property("ortho_width", float(width))
        component.capture_scene()
        state["pending"] = name
        state["next"] = time.monotonic() + 4
    except Exception:
        finish("FAIL", error=traceback.format_exc())


handle = unreal.register_slate_post_tick_callback(tick)
