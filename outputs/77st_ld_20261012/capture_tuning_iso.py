"""Capture a live editor-rendered quarter-view of the saved tuning room."""
import json
import os
import time
import traceback
from pathlib import Path

import unreal

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ue_shots" / "tuning"
OUT.mkdir(parents=True, exist_ok=True)
REPORT = ROOT / "evidence" / "tuning_iso_capture.json"
ROOM = os.environ.get("TUNING_ISO_ROOM", "Workshop")
if ROOM not in {"Hub", "Intake", "Parts", "Workshop", "Dyno", "Dispatch"}:
    raise RuntimeError("unknown room for quarter-view capture")
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
if not level.load_level("/Game/TuningShop/Maps/L_TuningRun"):
    raise RuntimeError("tuning map not loaded")
by_label = {actor.get_actor_label(): actor for actor in actors.get_all_level_actors()}
center_actor = by_label.get(ROOM + "_Floor")
if not center_actor:
    raise RuntimeError("room floor missing: " + ROOM)
c = center_actor.get_actor_location()
world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
target = unreal.RenderingLibrary.create_render_target2d(
    world, 1600, 1000, unreal.TextureRenderTargetFormat.RTF_RGBA8)
capture = actors.spawn_actor_from_class(unreal.SceneCapture2D,
                                        unreal.Vector(c.x - 1200, c.y - 1200, 2200))
capture.set_actor_location_and_rotation(
    unreal.Vector(c.x - 1200, c.y - 1200, 2200),
    unreal.Rotator(0, -55, 45), False, False)
component = capture.get_component_by_class(unreal.SceneCaptureComponent2D)
component.set_editor_property("texture_target", target)
component.set_editor_property("projection_type", unreal.CameraProjectionMode.PERSPECTIVE)
component.set_editor_property("fov_angle", 55.0)
component.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
component.set_editor_property("capture_every_frame", False)
state = {"phase": 0, "next": time.monotonic() + 10}
name = "Tuning_" + ROOM + "_Iso"


def finish(status, **extra):
    REPORT.write_text(json.dumps({"status": status, "room": ROOM, **extra},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    unreal.unregister_slate_post_tick_callback(handle)
    unreal.SystemLibrary.quit_editor()


def tick(_):
    try:
        if time.monotonic() < state["next"]:
            return
        if state["phase"] == 0:
            component.capture_scene()
            state["phase"] = 1
            state["next"] = time.monotonic() + 5
            return
        unreal.RenderingLibrary.export_render_target(world, target, str(OUT), name + ".png")
        finish("PASS", file=str(OUT / (name + ".png")))
    except Exception:
        finish("FAIL", error=traceback.format_exc())


handle = unreal.register_slate_post_tick_callback(tick)
