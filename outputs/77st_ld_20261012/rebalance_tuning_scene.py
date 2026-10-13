"""Warm the workshop lighting and add nonblocking modeled edge clutter."""
import json
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "evidence" / "tuning_warm_pass.json"
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def run():
    if not L.load_level("/Game/TuningShop/Maps/L_TuningRun"):
        raise RuntimeError("tuning map did not load")
    actors = {actor.get_actor_label(): actor for actor in A.get_all_level_actors()}
    for label, actor in list(actors.items()):
        if label.startswith("Visual_Clutter_"):
            A.destroy_actor(actor)
    actors = {actor.get_actor_label(): actor for actor in A.get_all_level_actors()}
    adjusted = 0
    for label, actor in actors.items():
        if not isinstance(actor, unreal.PointLight):
            continue
        value = None
        if label.endswith("_Neutral"):
            value = 690
            actor.light_component.set_editor_property("light_color", unreal.Color(255, 227, 199, 255))
        elif label.endswith("_WarmA"):
            value = 640
        elif label.endswith("_WarmB"):
            value = 560
        elif label.endswith("_Blue"):
            value = 65 if "Dyno" in label else 0
        elif label == "Visual_Hub_MapWorklight":
            value = 390
        elif "Dispatch_GateLight" in label:
            value = 650
        elif label == "Visual_Dispatch_CarWarm":
            value = 520
        if value is not None:
            actor.light_component.set_editor_property("intensity", float(value))
            adjusted += 1
    sun = actors.get("OverheadWorkLights")
    sky = actors.get("AmbientFill")
    if sun:
        sun.light_component.set_editor_property("light_color", unreal.Color(255, 225, 199, 255))
        sun.light_component.set_editor_property("intensity", 1.3)
    if sky:
        sky.light_component.set_editor_property("light_color", unreal.Color(225, 213, 202, 255))
        sky.light_component.set_editor_property("intensity", .32)
    # Duplicate original modeled props along the rear and side walls. They are
    # visual only, so they cannot alter paths, enemy sensing, or console access.
    placements = [
        ("Hub", "Hub_ReceivedTires", -520, 235),
        ("Hub", "Hub_ServiceCabinet", 490, -315),
        ("Hub", "Hub_IncomingCrate", -520, 60),
        ("Hub", "Hub_OilDrum", 500, 105),
        ("Intake", "Hub_ReceivedTires", -820, -680),
        ("Intake", "Parts_LooseEngine", 130, 820),
        ("Intake", "Workshop_ToolCabinet", 760, 560),
        ("Intake", "Hub_OilDrum", -800, 370),
        ("Intake", "Hub_IncomingCrate", 840, -520),
        ("Parts", "Hub_IncomingCrate", 835, 700),
        ("Parts", "Hub_ReceivedTires", -845, 620),
        ("Parts", "Hub_OilDrum", 850, -650),
        ("Parts", "Workshop_ToolCabinet", -840, -630),
        ("Parts", "Parts_LooseEngine", 550, 815),
        ("Workshop", "Hub_OilDrum", -840, 220),
        ("Workshop", "Parts_LooseEngine", 120, 820),
        ("Workshop", "Hub_ReceivedTires", -840, -80),
        ("Workshop", "Workshop_SparePartsRack", -820, 800),
        ("Workshop", "Workshop_ToolCabinet", 790, 700),
        ("Workshop", "Hub_IncomingCrate", -790, -680),
        ("Workshop", "Hub_OilDrum", 800, -670),
        ("Dyno", "Hub_IncomingCrate", 130, 805),
        ("Dyno", "Hub_ReceivedTires", 800, 630),
        ("Dyno", "Hub_OilDrum", -810, 540),
        ("Dyno", "Workshop_ToolCabinet", 790, -670),
        ("Dispatch", "Hub_ReceivedTires", -1050, 615),
        ("Dispatch", "Hub_IncomingCrate", 1080, 660),
        ("Dispatch", "Hub_OilDrum", -1100, -650),
        ("Dispatch", "Workshop_ToolCabinet", 1110, -680),
        ("Dispatch", "Parts_LooseEngine", 0, 1040),
    ]
    added = []
    for index, (room, source_label, dx, dy) in enumerate(placements):
        source = actors.get(source_label)
        floor = actors.get(room + "_Floor")
        if not isinstance(source, unreal.StaticMeshActor) or floor is None:
            raise RuntimeError(f"clone source/room missing: {source_label} {room}")
        center = floor.get_actor_location()
        actor = A.spawn_actor_from_class(
            unreal.StaticMeshActor, unreal.Vector(center.x + dx, center.y + dy, 0))
        actor.set_actor_label(f"Visual_Clutter_{room}_{index}")
        dst = actor.static_mesh_component
        src = source.static_mesh_component
        dst.set_static_mesh(src.get_editor_property("static_mesh"))
        for slot in range(src.get_num_materials()):
            dst.set_material(slot, src.get_material(slot))
        dst.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        actor.set_actor_scale3d(source.get_actor_scale3d())
        actor.set_actor_rotation(source.get_actor_rotation(), False)
        dst.set_collision_profile_name("NoCollision")
        dst.set_editor_property("can_ever_affect_navigation", False)
        actor.set_actor_enable_collision(False)
        added.append(actor.get_actor_label())
    if not L.save_current_level():
        raise RuntimeError("warm visual pass save failed")
    REPORT.write_text(json.dumps({"status": "PASS", "lights_adjusted": adjusted,
                                  "modeled_props_added": added,
                                  "collision": "NoCollision"},
                                 ensure_ascii=False, indent=2), encoding="utf-8")


try:
    run()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    raise
