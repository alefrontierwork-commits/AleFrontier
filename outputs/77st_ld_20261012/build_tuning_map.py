"""Build the separate five-room illegal tuning workshop blockout in UE 5.7.

Run with UnrealEditor-Cmd -run=pythonscript -script=<this> -NullRHI -unattended.
This creates geometry and gameplay markers. It does not implement combat or UI.
"""
import json
import os
import random
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
MAP = "/Game/TuningShop/Maps/L_TuningRun"
REPORT = ROOT / "evidence" / "tuning_map_build.json"
SEED = int(os.environ.get("TUNING_LAYOUT_SEED", "77"))
ROOMS = ["Intake", "Parts", "Workshop", "Dyno"]
SLOTS = {
    "North": (0, 2600, "S"),
    "East": (2600, 0, "W"),
    "South": (0, -2600, "N"),
    "West": (-2600, 0, "E"),
}
COLORS = {
    "Floor": (.39, .42, .43),
    "Wall": (.10, .13, .16),
    "DarkMetal": (.15, .18, .20),
    "Metal": (.31, .34, .35),
    "Cover": (.23, .28, .28),
    "Vehicle": (.19, .25, .29),
    "Tarp": (.27, .30, .30),
    "Orange": (.82, .34, .08),
    "Interact": (.96, .70, .14),
    "Enemy": (.70, .15, .10),
    "Safe": (.12, .60, .42),
    "Final": (.55, .08, .08),
    "Paper": (.83, .81, .70),
    "Body": (.13, .22, .28),
    "BodyRed": (.42, .07, .055),
    "Rubber": (.025, .03, .035),
    "Glass": (.10, .23, .29),
    "Wood": (.27, .18, .10),
    "Screen": (.08, .46, .53),
}
PROP_LENGTHS = {
    "SM_TunedCar": 435,
    "SM_RedCar": 435,
    "SM_PartsRack": 300,
    "SM_HydraulicLift": 348,
    "SM_DynoRollers": 310,
    "SM_Workbench": 235,
    "SM_RecordsTerminal": 88,
    "SM_ShippingCrate": 130,
    "SM_TireStack": 92,
    "SM_ToolCabinet": 136,
    "SM_AirCompressor": 152,
    "SM_EnginePallet": 162,
    "SM_ExhaustRack": 218,
    "SM_OilDrum": 71,
    "SM_EngineHoist": 220,
}

A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EL = unreal.EditorAssetLibrary
ASSETS = unreal.AssetToolsHelpers.get_asset_tools()
CUBE = unreal.load_asset("/Engine/BasicShapes/Cube")
CYL = unreal.load_asset("/Engine/BasicShapes/Cylinder")
counts = {}
material_cache = {}


def material(name):
    if name in material_cache:
        return material_cache[name]
    path = "/Game/TuningShop/Materials/M_" + name
    if EL.does_asset_exist(path):
        m = EL.load_asset(path)
        created = False
    else:
        m = ASSETS.create_asset("M_" + name, "/Game/TuningShop/Materials",
                                unreal.Material, unreal.MaterialFactoryNew())
        created = True
    lib = unreal.MaterialEditingLibrary
    if created:
        c = lib.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -300, 0)
        c.set_editor_property("constant", unreal.LinearColor(*COLORS[name], 1))
        lib.connect_material_property(c, "", unreal.MaterialProperty.MP_BASE_COLOR)
        r = lib.create_material_expression(m, unreal.MaterialExpressionConstant, -300, 150)
        r.set_editor_property("r", .8)
        lib.connect_material_property(r, "", unreal.MaterialProperty.MP_ROUGHNESS)
    emissive = COLORS[name] if name in {"Interact", "Safe", "Final", "Screen", "Enemy"} else (0, 0, 0)
    e = lib.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -300, -150)
    e.set_editor_property("constant", unreal.LinearColor(*emissive, 1))
    lib.connect_material_property(e, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    lib.recompile_material(m)
    EL.save_loaded_asset(m)
    material_cache[name] = m
    return m


def box(label, mat, x, y, z, sx, sy, sz, mesh=None):
    a = A.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(x, y, z))
    a.set_actor_label(label)
    c = a.static_mesh_component
    c.set_static_mesh(mesh or CUBE)
    c.set_material(0, material(mat))
    a.set_actor_scale3d(unreal.Vector(sx / 100, sy / 100, sz / 100))
    counts[mat] = counts.get(mat, 0) + 1
    return a


def prop(label, asset, x, y, yaw=0):
    mesh = unreal.load_asset("/Game/TuningShop/Meshes/" + asset)
    if not isinstance(mesh, unreal.StaticMesh):
        raise RuntimeError("prop mesh missing: " + asset)
    actor = A.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(x, y, 0))
    actor.set_actor_label(label)
    component = actor.static_mesh_component
    component.set_static_mesh(mesh)
    for index, slot in enumerate(mesh.get_editor_property("static_materials")):
        slot_name = str(slot.get_editor_property("material_slot_name"))
        component.set_material(index, material(slot_name))
    _, extent = actor.get_actor_bounds(False)
    measured = max(extent.x, extent.y) * 2
    if measured <= 0:
        raise RuntimeError("prop has empty bounds: " + asset)
    scale = PROP_LENGTHS[asset] / measured
    actor.set_actor_scale3d(unreal.Vector(scale, scale, scale))
    actor.set_actor_rotation(unreal.Rotator(0, 0, yaw), False)
    counts[asset] = counts.get(asset, 0) + 1
    return actor


def tagged(actor, tag):
    tags = list(actor.get_editor_property("tags"))
    tags.append(unreal.Name(tag))
    actor.set_editor_property("tags", tags)
    return actor


def label(name, caption, x, y, z, size=50):
    a = A.spawn_actor_from_class(unreal.TextRenderActor, unreal.Vector(x, y, z), unreal.Rotator(0, 90, -90))
    a.set_actor_label(name)
    t = a.text_render
    t.set_text(caption)
    t.set_editor_property("world_size", size)
    t.set_editor_property("horizontal_alignment", unreal.HorizTextAligment.EHTA_CENTER)
    t.set_editor_property("text_render_color", unreal.Color(255, 255, 255, 255))
    return a


def shell(name, cx, cy, w, d, doors):
    thickness, height = 80, 380
    floor = box(name + "_Floor", "Floor", cx, cy, -10,
                w + thickness * 2, d + thickness * 2, 20)
    if name in ROOMS:
        tagged(floor, "TuningRoom_" + name)
    sides = {
        "S": (cx, cy - d / 2 - thickness / 2, w + thickness * 2, thickness),
        "N": (cx, cy + d / 2 + thickness / 2, w + thickness * 2, thickness),
        "W": (cx - w / 2 - thickness / 2, cy, thickness, d),
        "E": (cx + w / 2 + thickness / 2, cy, thickness, d),
    }
    for side, (px, py, sx, sy) in sides.items():
        # The fixed southwest quarter view looks over these near-side walls.
        wall_height = 110 if side in ("S", "W") else height
        gap = doors.get(side, 0)
        if not gap:
            box(f"{name}_Wall_{side}", "Wall", px, py, wall_height / 2, sx, sy, wall_height)
            continue
        horizontal = side in ("N", "S")
        length = sx if horizontal else sy
        segment = (length - gap) / 2
        for sign in (-1, 1):
            offset = sign * (gap / 2 + segment / 2)
            xx, yy = (px + offset, py) if horizontal else (px, py + offset)
            wx, wy = (segment, sy) if horizontal else (sx, segment)
            box(f"{name}_Wall_{side}_{sign}", "Wall", xx, yy, wall_height / 2, wx, wy, wall_height)
        if side not in ("S", "W"):
            box(f"{name}_Lintel_{side}", "Wall", px, py, height - 55,
                gap if horizontal else sx, sy if horizontal else gap, 110)


def corridor(name, cx, cy, horizontal, length):
    floor_cx, floor_cy, floor_length = cx, cy, length
    if name in {"North_Corridor", "South_Corridor", "East_Corridor", "West_Corridor"}:
        floor_length += 300
        if horizontal:
            floor_cx += -150 if cx > 0 else 150
        else:
            floor_cy += -150 if cy > 0 else 150
    if horizontal:
        box(name + "_Floor", "Floor", floor_cx, floor_cy, -10, floor_length, 480, 20)
        for sign in (-1, 1):
            wall_height = 110 if sign < 0 else 380
            box(f"{name}_Wall_{sign}", "Wall", cx, cy + sign * 280,
                wall_height / 2, length, 80, wall_height)
    else:
        box(name + "_Floor", "Floor", floor_cx, floor_cy, -10, 480, floor_length, 20)
        for sign in (-1, 1):
            wall_height = 110 if sign < 0 else 380
            box(f"{name}_Wall_{sign}", "Wall", cx + sign * 280, cy,
                wall_height / 2, 80, length, wall_height)


def motif(name, cx, cy, x, y, caption):
    px, py = cx + x, cy + y
    tagged(prop(name + "_MotifConsole", "SM_RecordsTerminal", px, py),
           "TuningMotif_" + name)
    label(name + "_MotifLabel", caption, px, py - 135, 30, 38)
    box(name + "_RestMarker", "Safe", cx - 750, cy - 750, 5, 130, 130, 10, CYL)
    label(name + "_RestLabel", "REST AFTER CLEAR", cx - 600, cy - 750, 20, 30)


def enemy_markers(name, cx, cy):
    for i, (dx, dy) in enumerate(((-480, 420), (500, 450), (250, -230))):
        tagged(box(f"{name}_EnemyMarker_{i + 1}", "Enemy", cx + dx, cy + dy,
                   5, 100, 100, 10, CYL), "TuningEnemy_" + name)


def furnish(name, cx, cy):
    enemy_markers(name, cx, cy)
    if name == "Intake":
        prop(name + "_InspectionCar", "SM_TunedCar", cx - 100, cy + 150)
        prop(name + "_Container", "SM_ShippingCrate", cx + 620, cy + 250)
        prop(name + "_Carrier", "SM_Workbench", cx - 580, cy - 400)
        prop(name + "_TireDelivery", "SM_TireStack", cx + 730, cy - 260)
        prop(name + "_AirStation", "SM_AirCompressor", cx - 730, cy + 20)
        prop(name + "_ServiceCabinet", "SM_ToolCabinet", cx - 710, cy + 680)
        prop(name + "_OilStorage", "SM_OilDrum", cx + 790, cy + 720)
        motif(name, cx, cy, 650, -650, "INTAKE MARK")
    elif name == "Parts":
        for i, x in enumerate((-450, 50, 550)):
            prop(f"{name}_Rack_{i}", "SM_PartsRack", cx + x, cy + 100, 90)
        prop(name + "_EngineCrate", "SM_ShippingCrate", cx - 570, cy - 570)
        prop(name + "_LooseEngine", "SM_EnginePallet", cx + 570, cy + 700)
        prop(name + "_ExhaustStock", "SM_ExhaustRack", cx - 670, cy + 700)
        prop(name + "_TireStock", "SM_TireStack", cx - 740, cy - 220)
        prop(name + "_FluidStock", "SM_OilDrum", cx + 800, cy - 170)
        motif(name, cx, cy, 700, -650, "PARTS MARK")
    elif name == "Workshop":
        prop(name + "_ProjectCar", "SM_RedCar", cx, cy + 160)
        prop(name + "_Lift", "SM_HydraulicLift", cx, cy + 160, 90)
        box(name + "_WeldingScreen", "Orange", cx - 600, cy - 340, 85, 200, 35, 170)
        prop(name + "_WorkBench", "SM_Workbench", cx + 530, cy - 420)
        prop(name + "_SparePartsRack", "SM_PartsRack", cx - 650, cy + 690)
        prop(name + "_DeliveryCrate", "SM_ShippingCrate", cx + 680, cy + 670)
        prop(name + "_ToolBench", "SM_Workbench", cx - 660, cy + 80, 90)
        prop(name + "_EngineHoist", "SM_EngineHoist", cx + 650, cy + 180)
        prop(name + "_AirCompressor", "SM_AirCompressor", cx + 760, cy - 160)
        prop(name + "_ToolCabinet", "SM_ToolCabinet", cx - 760, cy + 350)
        prop(name + "_UsedTires", "SM_TireStack", cx + 760, cy - 720)
        for i, y in enumerate((-270, -80, 100, 280)):
            box(f"{name}_LiftSafetyStripe_{i + 1}", "Orange", cx + 390, cy + y, 1, 16, 105, 2)
        motif(name, cx, cy, -700, -650, "TUNE MARK")
    else:
        prop(name + "_Rollers", "SM_DynoRollers", cx, cy + 160)
        box(name + "_FanHousing", "Metal", cx + 650, cy + 350, 115, 220, 220, 230, CYL)
        prop(name + "_Monitor", "SM_RecordsTerminal", cx - 600, cy + 350)
        prop(name + "_TestTires", "SM_TireStack", cx - 640, cy + 730)
        prop(name + "_SensorCabinet", "SM_ToolCabinet", cx + 760, cy - 120)
        prop(name + "_FluidDrum", "SM_OilDrum", cx - 760, cy - 350)
        prop(name + "_ExhaustTestRack", "SM_ExhaustRack", cx + 690, cy + 730)
        motif(name, cx, cy, 650, -650, "DYNO MARK")
    label(name + "_Title", name.upper() + " BAY", cx, cy + 800, 25, 70)


def build():
    random_order = ROOMS[:]
    random.Random(SEED).shuffle(random_order)
    if not (L.load_level(MAP) if EL.does_asset_exist(MAP) else L.new_level(MAP)):
        raise RuntimeError("unable to create tuning shop map")
    for actor in A.get_all_level_actors():
        if isinstance(actor, (unreal.StaticMeshActor, unreal.TextRenderActor, unreal.CameraActor,
                              unreal.PointLight, unreal.DirectionalLight, unreal.SkyLight,
                              unreal.PlayerStart, unreal.NavMeshBoundsVolume)):
            A.destroy_actor(actor)

    shell("Hub", 0, 0, 1200, 1200, {"N": 400, "S": 400, "E": 400, "W": 400})
    tagged(prop("Hub_MapTable", "SM_Workbench", 0, 330), "TuningMapPickup")
    tagged(prop("Hub_AccessConsole", "SM_RecordsTerminal", -350, 0), "TuningRoomUnlock")
    prop("Hub_ReceivedTires", "SM_TireStack", -420, 400)
    prop("Hub_ServiceCabinet", "SM_ToolCabinet", 420, 400)
    prop("Hub_IncomingCrate", "SM_ShippingCrate", -420, -400)
    prop("Hub_OilDrum", "SM_OilDrum", 420, -400)
    box("Hub_BlankMap", "Paper", 0, 330, 100, 80, 55, 3)
    label("Hub_MapLabel", "BLANK MAP PICKUP", 0, 165, 30, 42)
    label("Hub_AccessLabel", "BAY ACCESS CONTROL", -350, -125, 30, 36)
    for direction, (x, y, sx, sy) in {
        "North": (0, 790, 390, 80),
        "South": (0, -790, 390, 80),
        "East": (790, 0, 80, 390),
        "West": (-790, 0, 80, 390),
    }.items():
        gate = tagged(box("Hub_LockedGate_" + direction, "Final", x, y, 120,
                          sx, sy, 240), "TuningRoomGate")
        gate.static_mesh_component.set_editor_property("can_ever_affect_navigation", False)
    label("Hub_Title", "HIDDEN TUNING SHOP", 0, 430, 25, 75)
    for slot, name in zip(SLOTS, random_order):
        cx, cy, entry = SLOTS[slot]
        doors = {entry: 400}
        if slot == "North":
            doors["N"] = 400
        shell(name, cx, cy, 2000, 2000, doors)
        furnish(name, cx, cy)
        if slot == "North":
            corridor(slot + "_Corridor", 0, 1100, False, 1000)
        elif slot == "South":
            corridor(slot + "_Corridor", 0, -1100, False, 1000)
        elif slot == "East":
            corridor(slot + "_Corridor", 1100, 0, True, 1000)
        else:
            corridor(slot + "_Corridor", -1100, 0, True, 1000)
        label(slot + "_SlotLabel", f"{slot.upper()}: {name.upper()}", cx, cy - 900, 25, 40)

    for direction, (position, start, end) in {
        "North": ((0, 650, 0), (0, -140, 0), (0, 300, 0)),
        "South": ((0, -650, 0), (0, 140, 0), (0, -300, 0)),
        "East": ((650, 0, 0), (-140, 0, 0), (300, 0, 0)),
        "West": ((-650, 0, 0), (140, 0, 0), (-300, 0, 0)),
    }.items():
        link_actor = A.spawn_actor_from_class(unreal.NavLinkProxy, unreal.Vector(*position))
        link_actor.set_actor_label("Hub_NavLink_" + direction)
        link = unreal.NavigationLink()
        link.set_editor_property("left", unreal.Vector(*start))
        link.set_editor_property("right", unreal.Vector(*end))
        link_actor.set_editor_property("point_links", [link])

    corridor("FinalCorridor", 0, 4000, False, 800)
    box("FinalGateMarker", "Final", 0, 4000, 5, 390, 80, 10)
    label("FinalGateLabel", "FOUR MARKS REQUIRED", 0, 4000, 25, 38)
    shell("Dispatch", 0, 5600, 2600, 2400, {"S": 400})
    prop("Dispatch_ModifiedCar", "SM_RedCar", 0, 6000)
    prop("Dispatch_EngineHoist", "SM_EngineHoist", -930, 5850)
    prop("Dispatch_ExhaustStock", "SM_ExhaustRack", -960, 6450)
    prop("Dispatch_TireShipment", "SM_TireStack", 980, 5880)
    prop("Dispatch_OilShipment", "SM_OilDrum", 1000, 6370)
    prop("Dispatch_EngineShipment", "SM_EnginePallet", 920, 6720)
    for i, (x, y) in enumerate(((-700, 5400), (700, 5400), (-580, 6000), (580, 6000))):
        tagged(box(f"Dispatch_EnemyMarker_{i + 1}", "Enemy", x, y,
                   5, 120, 120, 10, CYL), "TuningEnemy_Final")
    tagged(prop("Dispatch_ExitConsole", "SM_RecordsTerminal", 0, 6560), "TuningExit")
    label("Dispatch_ExitLabel", "EXIT AFTER ALL ENEMIES", 0, 6340, 25, 42)
    label("Dispatch_Title", "FINAL DISPATCH BAY", 0, 6650, 25, 70)
    box("Dispatch_NoReturnThreshold", "Final", 0, 4380, 5, 390, 70, 10)

    sun = A.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 3000), unreal.Rotator(0, -55, 35))
    sun.set_actor_label("OverheadWorkLights")
    sun.light_component.set_editor_property("intensity", 2.5)
    sky = A.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 2000))
    sky.set_actor_label("AmbientFill")
    sky.light_component.set_editor_property("intensity", .6)
    player = A.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(0, 0, 100), unreal.Rotator(0, 0, 90))
    player.set_actor_label("PlayerStart_Hub")
    nav = A.spawn_actor_from_class(unreal.NavMeshBoundsVolume, unreal.Vector(0, 1500, 200))
    nav.set_actor_label("NavBounds_AllRooms")
    nav.set_actor_scale3d(unreal.Vector(75, 100, 8))
    gm = unreal.load_class(None, "/Script/Foundry.TuningGameMode")
    if not gm:
        raise RuntimeError("compiled TuningGameMode class missing")
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    world.get_world_settings().set_editor_property("default_game_mode", gm)
    cams = {
        "Tuning_Top_All": ((0, 1500, 10500), -90, 0),
        "Tuning_Iso_Hub": ((-1800, -2000, 3100), -55, 45),
        "Tuning_Iso_Final": ((-1800, 3900, 3100), -55, 45),
    }
    for name, (loc, pitch, yaw) in cams.items():
        camera = A.spawn_actor_from_class(unreal.CameraActor, unreal.Vector(*loc), unreal.Rotator(0, pitch, yaw))
        camera.set_actor_label(name)
    if not L.save_current_level():
        raise RuntimeError("map save failed")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps({"status": "PASS", "map": MAP, "layout_seed": SEED,
                                  "slot_rooms": dict(zip(SLOTS, random_order)),
                                  "actor_count": len(A.get_all_level_actors()), "geometry": counts,
                                  "view_design": "southwest fixed quarter view; south/west walls 110 cm, north/east walls 380 cm",
                                  "gameplay": "TuningGameMode reads tagged spawn markers and consoles at runtime"},
                                 ensure_ascii=False, indent=2), encoding="utf-8")


try:
    build()
except Exception:
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()}, indent=2), encoding="utf-8")
    raise
