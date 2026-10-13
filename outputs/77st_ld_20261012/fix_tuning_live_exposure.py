"""Lock the tuning map's playable camera exposure for its warm garage surfaces."""
import json
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "evidence" / "tuning_live_exposure.json"
LEVEL = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
ACTORS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)


def run():
    if not LEVEL.load_level("/Game/TuningShop/Maps/L_TuningRun"):
        raise RuntimeError("tuning map failed to load")
    by_label = {actor.get_actor_label(): actor for actor in ACTORS.get_all_level_actors()}
    volume = by_label.get("Visual_LiveExposure")
    if volume is None:
        volume = ACTORS.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0))
        volume.set_actor_label("Visual_LiveExposure")
    volume.set_editor_property("unbound", True)
    settings = volume.get_editor_property("settings")
    settings.set_editor_property("override_auto_exposure_bias", True)
    settings.set_editor_property("auto_exposure_bias", -2.0)
    volume.set_editor_property("settings", settings)
    title = by_label.get("Hub_Title")
    if title and isinstance(title, unreal.TextRenderActor):
        title.text_render.set_text("ZERO CHOP SHOP")
    if not LEVEL.save_current_level():
        raise RuntimeError("exposure map save failed")
    REPORT.write_text(json.dumps({"status": "PASS", "map": "/Game/TuningShop/Maps/L_TuningRun",
                                  "exposure_bias": -2.0, "unbound": True}, indent=2),
                      encoding="utf-8")


try:
    run()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()},
                                 indent=2), encoding="utf-8")
    raise
