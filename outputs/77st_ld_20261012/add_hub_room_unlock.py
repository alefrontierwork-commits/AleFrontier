"""Move the playable start to the hub center and add a four-bay access console."""
import json
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "evidence" / "hub_room_unlock_edit.json"
MAP = "/Game/TuningShop/Maps/L_TuningRun"
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def run():
    if not L.load_level(MAP):
        raise RuntimeError("tuning level failed to load")
    actors = {actor.get_actor_label(): actor for actor in A.get_all_level_actors()}
    for label, actor in list(actors.items()):
        if label.startswith(("Visual_Hub_BackBand_", "Visual_Hub_BackPillar_",
                             "Visual_Hub_BackLamp_")) or label == "Visual_Hub_FrontKick":
            A.destroy_actor(actor)
            del actors[label]
    for name in ("PlayerStart_Hub", "Hub_MapTable", "Hub_BlankMap", "Hub_MapLabel"):
        if name not in actors:
            raise RuntimeError("required hub actor missing: " + name)
    # The workbench used to occupy (0, 0), where the player now spawns.
    for name, position in {
        "PlayerStart_Hub": (0, 0, 100),
        "Hub_MapTable": (0, 330, 0),
        "Hub_BlankMap": (0, 330, 100),
        "Hub_MapLabel": (0, 165, 30),
    }.items():
        actors[name].set_actor_location(unreal.Vector(*position), False, False)

    mesh = unreal.load_asset("/Game/TuningShop/Meshes/SM_RecordsTerminal")
    if not isinstance(mesh, unreal.StaticMesh):
        raise RuntimeError("records terminal mesh missing")
    console = actors.get("Hub_AccessConsole")
    if console is None:
        console = A.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(-350, 0, 0))
        console.set_actor_label("Hub_AccessConsole")
    console.set_actor_location(unreal.Vector(-350, 0, 0), False, False)
    console.static_mesh_component.set_static_mesh(mesh)
    _, extent = console.get_actor_bounds(False)
    measured = max(extent.x, extent.y) * 2
    if measured <= 0:
        raise RuntimeError("access console has empty bounds")
    scale = 88 / measured
    console.set_actor_scale3d(unreal.Vector(scale, scale, scale))
    console.set_editor_property("tags", [unreal.Name("TuningRoomUnlock")])

    gate_specs = {
        "North": ((0, 790, 120), (3.9, .8, 2.4)),
        "South": ((0, -790, 120), (3.9, .8, 2.4)),
        "East": ((790, 0, 120), (.8, 3.9, 2.4)),
        "West": ((-790, 0, 120), (.8, 3.9, 2.4)),
    }
    cube = unreal.load_asset("/Engine/BasicShapes/Cube")
    gate_material = unreal.load_asset("/Game/TuningShop/Materials/M_Final")
    if not cube or not gate_material:
        raise RuntimeError("gate mesh or material missing")
    for direction, (position, scale) in gate_specs.items():
        name = "Hub_LockedGate_" + direction
        gate = actors.get(name)
        if gate is None:
            gate = A.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(*position))
            gate.set_actor_label(name)
        gate.set_actor_location(unreal.Vector(*position), False, False)
        gate.set_actor_scale3d(unreal.Vector(*scale))
        gate.static_mesh_component.set_static_mesh(cube)
        gate.static_mesh_component.set_material(0, gate_material)
        gate.static_mesh_component.set_collision_profile_name("BlockAll")
        gate.static_mesh_component.set_editor_property("can_ever_affect_navigation", False)
        gate.set_editor_property("tags", [unreal.Name("TuningRoomGate")])

    # Overlap the hub and corridor floors generously so Recast connects both sides.
    corridor_floors = {
        "North_Corridor_Floor": ((0, 950, -10), (4.8, 13, .2)),
        "South_Corridor_Floor": ((0, -950, -10), (4.8, 13, .2)),
        "East_Corridor_Floor": ((950, 0, -10), (13, 4.8, .2)),
        "West_Corridor_Floor": ((-950, 0, -10), (13, 4.8, .2)),
    }
    for name, (position, scale) in corridor_floors.items():
        floor = actors.get(name)
        if floor is None:
            raise RuntimeError("corridor floor missing: " + name)
        floor.set_actor_location(unreal.Vector(*position), False, False)
        floor.set_actor_scale3d(unreal.Vector(*scale))

    # Explicit links bridge the doorway navmesh seam left by the low wall geometry.
    links = {
        "North": ((0, 650, 0), (0, -140, 0), (0, 300, 0)),
        "South": ((0, -650, 0), (0, 140, 0), (0, -300, 0)),
        "East": ((650, 0, 0), (-140, 0, 0), (300, 0, 0)),
        "West": ((-650, 0, 0), (140, 0, 0), (-300, 0, 0)),
    }
    for direction, (position, start, end) in links.items():
        name = "Hub_NavLink_" + direction
        proxy = actors.get(name)
        if proxy is None:
            proxy = A.spawn_actor_from_class(unreal.NavLinkProxy, unreal.Vector(*position))
            proxy.set_actor_label(name)
        proxy.set_actor_location(unreal.Vector(*position), False, False)
        link = unreal.NavigationLink()
        link.set_editor_property("left", unreal.Vector(*start))
        link.set_editor_property("right", unreal.Vector(*end))
        proxy.set_editor_property("point_links", [link])

    label = actors.get("Hub_AccessLabel")
    if label is None:
        label = A.spawn_actor_from_class(unreal.TextRenderActor, unreal.Vector(-350, -125, 30),
                                         unreal.Rotator(0, 90, -90))
        label.set_actor_label("Hub_AccessLabel")
    label.text_render.set_text("BAY ACCESS CONTROL")
    label.text_render.set_editor_property("world_size", 36)
    label.text_render.set_editor_property("horizontal_alignment", unreal.HorizTextAligment.EHTA_CENTER)
    if not L.save_current_level():
        raise RuntimeError("map save failed")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    REPORT.write_text(json.dumps({"status": "PASS", "player_start": [0, 0, 100],
                                  "console": [-350, 0, 0], "gates": list(gate_specs)}, indent=2),
                      encoding="utf-8")


try:
    run()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()}, indent=2),
                      encoding="utf-8")
    raise
