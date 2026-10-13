"""Apply a non-blocking industrial visual pass to the saved tuning run map.

Run in UE 5.7 editor Python commandlet. Gameplay actors, positions and collision
are not changed. Visual_* actors are rebuilt idempotently.
"""
import json
import traceback
from pathlib import Path

import unreal


ROOT = Path(__file__).resolve().parent
MAP = "/Game/TuningShop/Maps/L_TuningRun"
REPORT = ROOT / "evidence" / "tuning_visual_pass.json"
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EL = unreal.EditorAssetLibrary
TOOLS = unreal.AssetToolsHelpers.get_asset_tools()
CUBE = unreal.load_asset("/Engine/BasicShapes/Cube")
CYL = unreal.load_asset("/Engine/BasicShapes/Cylinder")
if not CUBE or not CYL:
    raise RuntimeError("Engine primitive meshes unavailable")

PALETTE = {
    "ConcreteMid": ((0.19, 0.205, 0.210), .94, (0, 0, 0)),
    "ConcreteMidAlt": ((0.215, 0.230, 0.235), .92, (0, 0, 0)),
    "ConcreteEdgeMid": ((0.115, 0.130, 0.140), .95, (0, 0, 0)),
    "WallSteel": ((0.105, 0.130, 0.144), .75, (0, 0, 0)),
    "WallInset": ((0.066, 0.085, 0.100), .70, (0, 0, 0)),
    "Steel": ((0.190, 0.224, 0.236), .55, (0, 0, 0)),
    "DarkSteel": ((0.077, 0.093, 0.105), .62, (0, 0, 0)),
    "Hazard": ((0.72, 0.33, 0.055), .70, (0, 0, 0)),
    "Red": ((0.34, 0.075, 0.055), .66, (0, 0, 0)),
    "CyanDim": ((0.05, 0.26, 0.32), .52, (0.012, 0.09, 0.12)),
    "AmberDim": ((0.55, 0.24, 0.05), .55, (0.18, 0.08, 0.012)),
}
materials = {}
created = []


def mat(name):
    if name in materials:
        return materials[name]
    asset = "/Game/TuningShop/Materials/M_Visual_" + name
    if EL.does_asset_exist(asset):
        m = EL.load_asset(asset)
    else:
        m = TOOLS.create_asset("M_Visual_" + name, "/Game/TuningShop/Materials",
                               unreal.Material, unreal.MaterialFactoryNew())
        color, roughness, emission = PALETTE[name]
        lib = unreal.MaterialEditingLibrary
        base = lib.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -360, 0)
        base.set_editor_property("constant", unreal.LinearColor(*color, 1))
        lib.connect_material_property(base, "", unreal.MaterialProperty.MP_BASE_COLOR)
        rough = lib.create_material_expression(m, unreal.MaterialExpressionConstant, -360, 160)
        rough.set_editor_property("r", roughness)
        lib.connect_material_property(rough, "", unreal.MaterialProperty.MP_ROUGHNESS)
        glow = lib.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -360, -160)
        glow.set_editor_property("constant", unreal.LinearColor(*emission, 1))
        lib.connect_material_property(glow, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
        lib.recompile_material(m)
        EL.save_loaded_asset(m)
    materials[name] = m
    return m


def block(name, kind, x, y, z, sx, sy, sz, cylinder=False, yaw=0):
    actor = A.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(x, y, z))
    actor.set_actor_label("Visual_" + name)
    mesh = actor.static_mesh_component
    mesh.set_static_mesh(CYL if cylinder else CUBE)
    mesh.set_material(0, mat(kind))
    mesh.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    actor.set_actor_scale3d(unreal.Vector(sx / 100, sy / 100, sz / 100))
    if yaw:
        actor.set_actor_rotation(unreal.Rotator(0, 0, yaw), False)
    mesh.set_collision_profile_name("NoCollision")
    mesh.set_editor_property("can_ever_affect_navigation", False)
    actor.set_actor_enable_collision(False)
    created.append(actor)
    return actor


def light(name, x, y, z, rgb, intensity=400, radius=1200):
    actor = A.spawn_actor_from_class(unreal.PointLight, unreal.Vector(x, y, z))
    actor.set_actor_label("Visual_" + name)
    component = actor.light_component
    component.set_editor_property("intensity", float(intensity))
    component.set_editor_property("attenuation_radius", float(radius))
    component.set_editor_property("light_color", unreal.Color(*rgb, 255))
    component.set_editor_property("cast_shadows", False)
    created.append(actor)


def frame(name, cx, cy, width, depth, kind="Hazard", z=1.6, thickness=15):
    block(name + "_N", kind, cx, cy + depth / 2, z, width, thickness, 2)
    block(name + "_S", kind, cx, cy - depth / 2, z, width, thickness, 2)
    block(name + "_E", kind, cx + width / 2, cy, z, thickness, depth, 2)
    block(name + "_W", kind, cx - width / 2, cy, z, thickness, depth, 2)


def floor_detail(name, cx, cy, w, d):
    # Narrow gaps expose the darker original floor and give each bay a scale grid.
    cols, rows = (4, 4) if w >= 1800 else (2, 2)
    sx = (w - 220) / cols
    sy = (d - 220) / rows
    for ix in range(cols):
        for iy in range(rows):
            x = cx - (cols - 1) * sx / 2 + ix * sx
            y = cy - (rows - 1) * sy / 2 + iy * sy
            kind = "ConcreteMidAlt" if (ix + iy) % 4 == 0 else "ConcreteMid"
            block(f"{name}_FloorPlate_{ix}_{iy}", kind, x, y, .7,
                  sx - 7, sy - 7, 1.4)
    # Drain and traffic line at the room edge, away from the combat center.
    block(name + "_Drain", "DarkSteel", cx - w * .34, cy, 1.6, 22, d * .70, 3)
    for n in range(9):
        y = cy - d * .35 + n * d * .0875
        block(f"{name}_DrainCross_{n}", "Steel", cx - w * .34, y, 3.4, 28, 4, 2)


def rear_wall(name, cx, cy, w, d):
    # Back-wall bands remain behind the quarter-view combat silhouette.
    if name == "Hub":
        return  # The hub's north and south openings must stay clear for navigation.
    y = cy + d / 2 + 34
    labels = {a.get_actor_label() for a in A.get_all_level_actors()}
    north_open = name + "_Wall_N_-1" in labels
    south_open = name + "_Wall_S_-1" in labels
    def trim(label, kind, py, z, width, depth, height, opening):
        if opening:
            segment = width / 2 - 240
            for suffix, sign in (("Left", -1), ("Right", 1)):
                block(label + "_" + suffix, kind, cx + sign * (240 + segment / 2),
                      py, z, segment, depth, height)
        else:
            block(label, kind, cx, py, z, width, depth, height)
    for z, height, kind in [(60, 18, "DarkSteel"), (210, 25, "Steel"),
                            (340, 18, "DarkSteel")]:
        trim(f"{name}_BackBand_{z}", kind, y - 9, z, w - 185, 11, height, north_open)
    for i, xoff in enumerate((-w * .32, 0, w * .32)):
        if i == 1 and north_open:
            xoff = -290
        block(f"{name}_BackPillar_{i}", "DarkSteel", cx + xoff, y - 16,
              185, 30, 35, 370)
        block(f"{name}_BackLamp_{i}", "AmberDim", cx + xoff, y - 38,
              285, 92, 14, 18)
    # Low front edge gains a kick plate without blocking the player view.
    trim(name + "_FrontKick", "Steel", cy - d / 2 - 29,
         43, w - 240, 9, 28, south_open)


def bay_lights(name, cx, cy, blue=False):
    light(name + "_Neutral", cx, cy, 650, (237, 227, 214), 670, 2250)
    light(name + "_WarmA", cx - 540, cy + 390, 360, (255, 170, 98), 260, 1200)
    light(name + "_WarmB", cx + 580, cy - 160, 360, (255, 173, 103), 220, 1150)
    light(name + "_Blue", cx + 650, cy + 620, 300, (90, 190, 230),
          45 if blue else 25, 920)
    for i, dx in enumerate((-540, 580)):
        block(f"{name}_CeilingStrip_{i}", "AmberDim", cx + dx,
              cy + (390 if i == 0 else -160), 344, 150, 25, 8)


def style_bay(name, cx, cy):
    floor_detail(name, cx, cy, 2000, 2000)
    rear_wall(name, cx, cy, 2000, 2000)
    bay_lights(name, cx, cy, name == "Dyno")
    # Identifiable work zones are painted under existing modeled props.
    if name == "Intake":
        frame("Intake_InspectionPad", cx - 100, cy + 135, 690, 680)
        for i in range(4):
            block(f"Intake_CheckStripe_{i}", "Hazard", cx - 520 + i * 165,
                  cy - 315, 2.3, 75, 17, 2)
        block("Intake_TestCable", "DarkSteel", cx + 285, cy + 270, 4, 19, 540, 8)
    elif name == "Parts":
        for i, dx in enumerate((-450, 50, 550)):
            frame(f"Parts_StorageLane_{i}", cx + dx, cy + 80, 395, 750,
                  "Steel", thickness=7)
            block(f"Parts_RackLight_{i}", "CyanDim", cx + dx, cy + 390,
                  250, 240, 14, 10)
        block("Parts_PickLane", "Hazard", cx - 60, cy - 570, 2,
              1250, 14, 2)
    elif name == "Workshop":
        frame("Workshop_LiftSafety", cx, cy + 150, 805, 810)
        for i in range(6):
            block(f"Workshop_WeldSparks_{i}", "AmberDim",
                  cx - 590 + i * 25, cy - 290 + i * 12, 50 + i * 15,
                  5, 5, 5)
        block("Workshop_HoistRail", "Steel", cx + 555, cy + 110,
              320, 35, 840, 24)
        block("Workshop_HoistHead", "DarkSteel", cx + 555, cy + 110,
              270, 80, 70, 70)
    elif name == "Dyno":
        frame("Dyno_TestPad", cx, cy + 110, 780, 830, "CyanDim", thickness=10)
        for i, dx in enumerate((-240, 240)):
            block(f"Dyno_TestLane_{i}", "Steel", cx + dx, cy - 240,
                  2, 12, 465, 2)
        block("Dyno_FanSpindle", "Steel", cx + 650, cy + 350,
              119, 30, 30, 25, cylinder=True)
        for i, (dx, dy, yaw) in enumerate(((0, 70, 0), (70, 0, 90),
                                            (0, -70, 0), (-70, 0, 90))):
            block(f"Dyno_FanBlade_{i}", "DarkSteel", cx + 650 + dx,
                  cy + 350 + dy, 125, 25, 125, 5, yaw=yaw)


def run():
    if not L.load_level(MAP):
        raise RuntimeError("saved tuning run map did not load")
    original = A.get_all_level_actors()
    for actor in original:
        if actor.get_actor_label().startswith("Visual_"):
            A.destroy_actor(actor)
    actors = {actor.get_actor_label(): actor for actor in A.get_all_level_actors()}
    needed = ["Hub_Floor", "Intake_Floor", "Parts_Floor",
              "Workshop_Floor", "Dyno_Floor", "Dispatch_Floor"]
    if any(key not in actors for key in needed):
        raise RuntimeError("required room floor absent")
    for key in needed:
        actors[key].static_mesh_component.set_material(0, mat("ConcreteEdgeMid"))
    for label, actor in actors.items():
        if ("_Wall_" in label and label.split("_")[0] in
                {"Hub", "Intake", "Parts", "Workshop", "Dyno", "Dispatch"}):
            actor.static_mesh_component.set_material(0, mat("WallSteel"))
    for name in ("Hub", "Intake", "Parts", "Workshop", "Dyno", "Dispatch"):
        c = actors[name + "_Floor"].get_actor_location()
        if name in ("Intake", "Parts", "Workshop", "Dyno"):
            style_bay(name, c.x, c.y)
        elif name == "Hub":
            floor_detail(name, c.x, c.y, 1200, 1200)
            rear_wall(name, c.x, c.y, 1200, 1200)
            frame("Hub_MapFocus", c.x, c.y, 415, 340, "AmberDim", thickness=8)
            light("Hub_Neutral", c.x, c.y, 550, (238, 228, 216), 520, 1500)
            light("Hub_MapWorklight", c.x, c.y, 350, (255, 181, 102), 250, 900)
            for dx, dy, label in [(0, 480, "North"), (480, 0, "East"),
                                   (0, -480, "South"), (-480, 0, "West")]:
                block("Hub_Direction_" + label, "CyanDim", c.x + dx,
                      c.y + dy, 2.1, 90 if dx else 15, 90 if dy else 15, 2)
        else:
            floor_detail(name, c.x, c.y, 2600, 2400)
            rear_wall(name, c.x, c.y, 2600, 2400)
            frame("Dispatch_LoadingLane", c.x, c.y + 260, 1380, 1180,
                  "Hazard", thickness=21)
            for i, dx in enumerate((-930, 930)):
                block(f"Dispatch_ShutterPillar_{i}", "DarkSteel", c.x + dx,
                      c.y + 1000, 240, 55, 70, 480)
                block(f"Dispatch_GateLED_{i}", "CyanDim", c.x + dx,
                      c.y + 950, 290, 20, 20, 170)
                light(f"Dispatch_GateLight_{i}", c.x + dx, c.y + 750,
                      350, (255, 138, 79), 520, 1450)
            block("Dispatch_GateBeam", "Steel", c.x, c.y + 1040,
                  450, 1960, 70, 60)
            block("Dispatch_CarSpotlight", "AmberDim", c.x, c.y + 420,
                  350, 175, 26, 12)
            light("Dispatch_Neutral", c.x, c.y, 700,
                  (237, 224, 209), 850, 2500)
            light("Dispatch_CarWarm", c.x, c.y + 390, 450,
                  (255, 132, 73), 360, 1450)
    sun = actors.get("OverheadWorkLights")
    sky = actors.get("AmbientFill")
    if sun:
        sun.light_component.set_editor_property("intensity", 1.2)
    if sky:
        sky.light_component.set_editor_property("intensity", .45)
    if not L.save_current_level():
        raise RuntimeError("decorated map failed to save")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    REPORT.write_text(json.dumps({
        "status": "PASS", "map": MAP, "visual_actor_count": len(created),
        "materials": sorted(materials), "total_actor_count": len(A.get_all_level_actors()),
        "gameplay_actor_positions_changed": False,
        "decoration_collision": "NoCollision",
        "lighting": {"directional": 1.2, "sky": .45, "local": "neutral with warm and low blue accents"}
    }, ensure_ascii=False, indent=2), encoding="utf-8")


try:
    run()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()},
                                  ensure_ascii=False, indent=2), encoding="utf-8")
    raise
