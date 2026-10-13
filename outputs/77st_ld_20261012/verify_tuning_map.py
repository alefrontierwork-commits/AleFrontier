"""Independent UE editor check for the saved tuning workshop blockout."""
import json
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "evidence" / "tuning_map_verify.json"
MAP = "/Game/TuningShop/Maps/L_TuningRun"


def verify():
    assets = unreal.EditorAssetLibrary
    if not assets.does_asset_exist("/Game/Foundry/Maps/L_FoundryRooms"):
        raise AssertionError("existing Foundry map missing")
    if not assets.does_asset_exist(MAP):
        raise AssertionError("new map missing")
    level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not level.load_level(MAP):
        raise AssertionError("new map does not load")
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors()
    names = {actor.get_actor_label() for actor in actors}
    required = {
        "Hub_MapTable", "Hub_AccessConsole", "PlayerStart_Hub", "Dispatch_Floor", "Dispatch_ExitConsole",
        "Intake_MotifConsole", "Parts_MotifConsole", "Workshop_MotifConsole", "Dyno_MotifConsole",
        "Intake_RestMarker", "Parts_RestMarker", "Workshop_RestMarker", "Dyno_RestMarker",
        "FinalGateMarker", "Dispatch_NoReturnThreshold",
        "Hub_LockedGate_North", "Hub_LockedGate_South",
        "Hub_LockedGate_East", "Hub_LockedGate_West",
        "Hub_NavLink_North", "Hub_NavLink_South",
        "Hub_NavLink_East", "Hub_NavLink_West",
    }
    missing = sorted(required - names)
    if missing:
        raise AssertionError("missing actors: " + ", ".join(missing))
    rooms = [name for name in names if name.endswith("_Floor") and name.split("_")[0] in
             {"Intake", "Parts", "Workshop", "Dyno"}]
    if len(rooms) != 4:
        raise AssertionError(f"expected four workshop floors, found {rooms}")
    by_name = {actor.get_actor_label(): actor for actor in actors}
    for name, actor in by_name.items():
        if name.startswith("Visual_") and isinstance(actor, unreal.StaticMeshActor):
            mesh = actor.static_mesh_component
            if (mesh.get_collision_enabled() != unreal.CollisionEnabled.NO_COLLISION or
                    mesh.get_editor_property("can_ever_affect_navigation")):
                raise AssertionError("decorative actor blocks movement/navigation: " + name)
    for prefix in ("Visual_Dyno_FrontKick", "Visual_Parts_BackBand_60",
                   "Visual_Dispatch_FrontKick"):
        if prefix in by_name:
            raise AssertionError("uncut doorway trim: " + prefix)
        for suffix in ("_Left", "_Right"):
            actor = by_name[prefix + suffix]
            center, extent = actor.get_actor_bounds(False)
            if abs(center.x) - extent.x < 239:
                raise AssertionError("trim intrudes into doorway: " + prefix + suffix)
    start = by_name["PlayerStart_Hub"].get_actor_location()
    if abs(start.x) > 1 or abs(start.y) > 1:
        raise AssertionError(f"player does not start in hub center: {start}")
    if any(name in names for name in ("Visual_Hub_BackPillar_1", "Visual_Hub_FrontKick")):
        raise AssertionError("hub doorway still contains blocking decorative geometry")
    near_wall = by_name["Hub_Wall_S_-1"].get_actor_scale3d().z * 100
    far_wall = by_name["Hub_Wall_N_-1"].get_actor_scale3d().z * 100
    if abs(near_wall - 110) > 1 or abs(far_wall - 380) > 1:
        raise AssertionError(f"quarter-view wall heights incorrect: {near_wall}, {far_wall}")
    if "Tuning_Iso_Hub" not in names or "Tuning_Iso_Final" not in names:
        raise AssertionError("quarter-view review cameras missing")
    game_mode = unreal.load_class(None, "/Script/Foundry.TuningGameMode")
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    if not game_mode or world.get_world_settings().get_editor_property("default_game_mode") != game_mode:
        raise AssertionError("TuningGameMode is not assigned to map")
    if not assets.does_asset_exist("/Game/TuningShop/Meshes/SM_RogueMechanic"):
        raise AssertionError("rogue mechanic mesh missing")
    expected_tags = {"Hub_MapTable": "TuningMapPickup",
                     "Hub_AccessConsole": "TuningRoomUnlock",
                     "Dispatch_ExitConsole": "TuningExit"}
    for direction in ("North", "South", "East", "West"):
        expected_tags[f"Hub_LockedGate_{direction}"] = "TuningRoomGate"
    for room in ("Intake", "Parts", "Workshop", "Dyno"):
        expected_tags[f"{room}_Floor"] = f"TuningRoom_{room}"
        expected_tags[f"{room}_MotifConsole"] = f"TuningMotif_{room}"
        for number in (1, 2, 3):
            expected_tags[f"{room}_EnemyMarker_{number}"] = f"TuningEnemy_{room}"
    for number in (1, 2, 3, 4):
        expected_tags[f"Dispatch_EnemyMarker_{number}"] = "TuningEnemy_Final"
    for actor_name, tag in expected_tags.items():
        actor = by_name.get(actor_name)
        if actor is None or tag not in [str(value) for value in actor.get_editor_property("tags")]:
            raise AssertionError(f"missing gameplay tag {tag}: {actor_name}")
    for direction in ("North", "South", "East", "West"):
        gate = by_name[f"Hub_LockedGate_{direction}"]
        if gate.static_mesh_component.get_editor_property("can_ever_affect_navigation"):
            raise AssertionError(f"gate should not permanently cut the navmesh: {direction}")
    expected_props = {
        "Hub_MapTable": ("SM_Workbench", 235),
        "Hub_AccessConsole": ("SM_RecordsTerminal", 88),
        "Hub_ReceivedTires": ("SM_TireStack", 92),
        "Hub_ServiceCabinet": ("SM_ToolCabinet", 136),
        "Hub_IncomingCrate": ("SM_ShippingCrate", 130),
        "Hub_OilDrum": ("SM_OilDrum", 71),
        "Intake_InspectionCar": ("SM_TunedCar", 435),
        "Intake_Container": ("SM_ShippingCrate", 130),
        "Intake_TireDelivery": ("SM_TireStack", 92),
        "Intake_AirStation": ("SM_AirCompressor", 152),
        "Intake_ServiceCabinet": ("SM_ToolCabinet", 136),
        "Intake_OilStorage": ("SM_OilDrum", 71),
        "Parts_Rack_0": ("SM_PartsRack", 300),
        "Parts_LooseEngine": ("SM_EnginePallet", 162),
        "Parts_ExhaustStock": ("SM_ExhaustRack", 218),
        "Workshop_ProjectCar": ("SM_RedCar", 435),
        "Workshop_Lift": ("SM_HydraulicLift", 348),
        "Workshop_EngineHoist": ("SM_EngineHoist", 220),
        "Workshop_SparePartsRack": ("SM_PartsRack", 300),
        "Workshop_DeliveryCrate": ("SM_ShippingCrate", 130),
        "Workshop_ToolBench": ("SM_Workbench", 235),
        "Dyno_Rollers": ("SM_DynoRollers", 310),
        "Dispatch_ExitConsole": ("SM_RecordsTerminal", 88),
    }
    prop_sizes = {}
    for label, (asset_name, expected_cm) in expected_props.items():
        actor = by_name.get(label)
        if not isinstance(actor, unreal.StaticMeshActor):
            raise AssertionError(f"missing mesh prop: {label}")
        mesh = actor.static_mesh_component.get_editor_property("static_mesh")
        if mesh.get_name() != asset_name:
            raise AssertionError(f"wrong mesh for {label}: {mesh.get_name()}")
        _, extent = actor.get_actor_bounds(False)
        size = max(extent.x, extent.y) * 2
        if abs(size - expected_cm) > expected_cm * 0.1:
            raise AssertionError(f"wrong scale for {label}: {size:.1f} cm")
        prop_sizes[label] = round(size, 1)
    REPORT.write_text(json.dumps({"status": "PASS", "map": MAP, "actor_count": len(actors),
                                  "rooms": sorted(rooms), "required_markers": len(required),
                                  "near_wall_cm": near_wall, "far_wall_cm": far_wall,
                                  "prop_sizes_cm": prop_sizes,
                                  "gameplay_tag_count": len(expected_tags),
                                  "scope": "saved gameplay markers and native game mode; runtime play not verified"},
                                 indent=2), encoding="utf-8")


try:
    verify()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()}, indent=2), encoding="utf-8")
    raise
