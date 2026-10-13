"""Create original low-poly workshop props for the tuning-shop level.

Run with Blender 5.1 in background mode. Dimensions are in metres; FBX import
converts them to Unreal centimetres. Each asset keeps named material slots.
"""
from pathlib import Path

import bpy
from math import pi


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "source_meshes"
OUT.mkdir(exist_ok=True)

PALETTE = {
    "Body": (0.13, 0.22, 0.28, 1),
    "BodyRed": (0.42, 0.07, 0.055, 1),
    "Rubber": (0.025, 0.03, 0.035, 1),
    "Metal": (0.38, 0.42, 0.44, 1),
    "DarkMetal": (0.10, 0.13, 0.15, 1),
    "Glass": (0.10, 0.23, 0.29, 1),
    "Orange": (0.8, 0.27, 0.04, 1),
    "Wood": (0.27, 0.18, 0.10, 1),
    "Screen": (0.08, 0.46, 0.53, 1),
    "Paper": (0.81, 0.79, 0.66, 1),
}
MATS = {}
for name, color in PALETTE.items():
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color
    MATS[name] = mat


def clear():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)


def finish(obj, name, mat, bevel=0.0):
    obj.name = name
    obj.data.materials.append(MATS[mat])
    if bevel:
        modifier = obj.modifiers.new("SoftEdges", "BEVEL")
        modifier.width = bevel
        modifier.segments = 2
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        modifier = obj.modifiers.new("WeightedNormals", "WEIGHTED_NORMAL")
        bpy.ops.object.modifier_apply(modifier=modifier.name)
    return obj


def box(name, loc, dims, mat, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(obj, name, mat, bevel)


def cyl(name, loc, radius, depth, mat, rotation=(0, 0, 0), vertices=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth,
                                        location=loc, rotation=rotation)
    return finish(bpy.context.object, name, mat, 0.015)


def export(name):
    bpy.ops.object.select_all(action="SELECT")
    bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = name
    bpy.context.scene.cursor.location = (0, 0, 0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    bpy.ops.export_scene.fbx(filepath=str(OUT / (name + ".fbx")), use_selection=True,
                             object_types={"MESH"}, add_leaf_bones=False,
                             apply_unit_scale=True, axis_forward="-Y", axis_up="Z")
    print(f"EXPORTED {name} vertices={len(obj.data.vertices)}")
    clear()


def car(name, body):
    box("Chassis", (0, 0, 0.64), (4.35, 1.82, 0.52), body, 0.17)
    box("Hood", (1.25, 0, 0.93), (1.75, 1.74, 0.21), body, 0.07)
    box("Cabin", (-0.42, 0, 1.13), (1.95, 1.55, 0.66), body, 0.19)
    box("Windscreen", (0.41, 0, 1.25), (0.13, 1.37, 0.48), "Glass", 0.03)
    box("RearWindow", (-1.28, 0, 1.25), (0.12, 1.37, 0.42), "Glass", 0.03)
    for side in (-1, 1):
        box(f"SideWindow_{side}", (-0.45, side * 0.795, 1.25),
            (1.25, 0.035, 0.36), "Glass", 0.03)
        box(f"SideSkirt_{side}", (0, side * 0.88, 0.43), (3.25, 0.10, 0.13),
            "DarkMetal", 0.025)
        for axle in (-1.35, 1.35):
            cyl(f"Tire_{axle}_{side}", (axle, side * 0.94, 0.43), 0.42, 0.22,
                "Rubber", (pi / 2, 0, 0), 32)
            cyl(f"Rim_{axle}_{side}", (axle, side * 1.07, 0.43), 0.23, 0.025,
                "Metal", (pi / 2, 0, 0), 16)
        box(f"Headlight_{side}", (2.16, side * 0.60, 0.76),
            (0.045, 0.43, 0.14), "Paper", 0.015)
        box(f"Taillight_{side}", (-2.17, side * 0.62, 0.77),
            (0.045, 0.38, 0.12), "BodyRed", 0.015)
    box("FrontGrille", (2.19, 0, 0.58), (0.04, 0.95, 0.22), "DarkMetal", 0.02)
    box("RearSpoiler", (-1.96, 0, 1.24), (0.23, 1.70, 0.10), "DarkMetal", 0.035)
    export(name)


def rack():
    for x in (-1.45, 1.45):
        for y in (-0.39, 0.39):
            box(f"Post_{x}_{y}", (x, y, 1.15), (0.08, 0.08, 2.3), "Orange", 0.015)
    for z in (0.28, 0.89, 1.50, 2.12):
        box(f"Shelf_{z}", (0, 0, z), (3.0, 0.86, 0.075), "Metal", 0.015)
    for x, y, z in ((-0.95, 0, 0.51), (0.05, 0, 0.51), (0.93, 0, 1.13),
                    (-0.75, 0, 1.74), (0.55, 0, 1.74)):
        box(f"Crate_{x}_{z}", (x, y, z), (0.62, 0.62, 0.38), "Wood", 0.035)
    export("SM_PartsRack")


def lift():
    for x in (-1.62, 1.62):
        box(f"Column_{x}", (x, 0, 1.4), (0.24, 0.32, 2.8), "Orange", 0.03)
        box(f"Foot_{x}", (x, 0, 0.09), (0.70, 1.25, 0.18), "DarkMetal", 0.03)
        box(f"Carriage_{x}", (x, 0, 0.8), (0.4, 0.6, 0.3), "Metal", 0.03)
        for y in (-0.55, 0.55):
            box(f"Arm_{x}_{y}", (x * 0.50, y, 0.69), (1.42, 0.14, 0.12),
                "DarkMetal", 0.02)
    box("TopBeam", (0, 0, 2.76), (3.48, 0.25, 0.18), "Metal", 0.02)
    box("ControlBox", (-1.80, -0.28, 1.5), (0.28, 0.18, 0.48), "DarkMetal", 0.025)
    box("ControlLight", (-1.95, -0.39, 1.58), (0.025, 0.04, 0.11), "Screen")
    export("SM_HydraulicLift")


def dyno():
    box("Base", (0, 0, 0.12), (3.1, 2.2, 0.24), "DarkMetal", 0.08)
    for x in (-0.64, 0.64):
        for y in (-0.57, 0.57):
            cyl(f"Roller_{x}_{y}", (x, y, 0.27), 0.22, 0.72,
                "Metal", (pi / 2, 0, 0), 24)
    for x in (-1.48, 1.48):
        box(f"Rail_{x}", (x, 0, 0.28), (0.08, 2.18, 0.20), "Orange", 0.02)
    box("SafetyStripe", (0, -1.07, 0.26), (2.86, 0.06, 0.03), "Orange")
    export("SM_DynoRollers")


def workbench():
    box("Surface", (0, 0, 0.91), (2.35, 0.76, 0.12), "Metal", 0.025)
    for x in (-1.02, 1.02):
        for y in (-0.29, 0.29):
            box(f"Leg_{x}_{y}", (x, y, 0.44), (0.09, 0.09, 0.88), "DarkMetal", 0.012)
    box("Backboard", (0, 0.34, 1.34), (2.35, 0.08, 0.72), "Wood", 0.025)
    box("Toolbox", (-0.63, -0.08, 1.11), (0.64, 0.38, 0.28), "BodyRed", 0.035)
    for i in range(5):
        box(f"Tool_{i}", (-0.81 + i * 0.35, 0.30, 1.45),
            (0.06, 0.06, 0.36), "Metal", 0.015)
    export("SM_Workbench")


def terminal():
    box("Pedestal", (0, 0, 0.53), (0.43, 0.35, 1.05), "DarkMetal", 0.045)
    box("ConsoleHousing", (0, -0.05, 1.23), (0.88, 0.55, 0.45), "Orange", 0.055)
    box("Display", (0, -0.338, 1.28), (0.67, 0.025, 0.27), "Screen", 0.01)
    box("Keypad", (0, -0.30, 1.02), (0.54, 0.08, 0.06), "Metal", 0.01)
    box("Base", (0, 0, 0.04), (0.70, 0.62, 0.08), "DarkMetal", 0.02)
    export("SM_RecordsTerminal")


def shipping_crate():
    box("Crate", (0, 0, 0.51), (1.28, 0.98, 1.02), "Wood", 0.035)
    for x in (-0.56, 0.56):
        box(f"Corner_{x}", (x, 0, 0.51), (0.075, 1.02, 1.03), "Metal", 0.01)
    for z in (0.10, 0.92):
        box(f"Band_{z}", (0, 0, z), (1.30, 1.0, 0.08), "Metal", 0.01)
    export("SM_ShippingCrate")


def tire_stack():
    for i in range(3):
        z = 0.19 + i * 0.31
        cyl(f"Tire_{i}", (0, 0, z), 0.46, 0.30, "Rubber", vertices=32)
        cyl(f"Rim_{i}", (0, 0, z + 0.155), 0.25, 0.025, "Metal", vertices=24)
        cyl(f"Hub_{i}", (0, 0, z + 0.17), 0.09, 0.028, "DarkMetal", vertices=16)
    export("SM_TireStack")


def tool_cabinet():
    box("Shell", (0, 0, 0.75), (1.28, 0.55, 1.38), "BodyRed", 0.055)
    box("Top", (0, 0, 1.47), (1.36, 0.64, 0.065), "DarkMetal", 0.025)
    for i in range(5):
        z = 0.38 + i * 0.235
        box(f"Drawer_{i}", (0, -0.288, z), (1.12, 0.025, 0.19), "Metal", 0.015)
        box(f"Handle_{i}", (0, -0.325, z), (0.48, 0.035, 0.03), "DarkMetal", 0.01)
    for x in (-0.48, 0.48):
        for y in (-0.20, 0.20):
            cyl(f"Caster_{x}_{y}", (x, y, 0.10), 0.10, 0.07,
                "Rubber", (pi / 2, 0, 0), 16)
    export("SM_ToolCabinet")


def compressor():
    cyl("AirTank", (0, 0, 0.69), 0.40, 1.52, "Body", (0, pi / 2, 0), 32)
    for x in (-0.50, 0.50):
        box(f"Foot_{x}", (x, 0, 0.20), (0.22, 0.72, 0.25), "DarkMetal", 0.025)
    box("Motor", (-0.33, 0, 1.21), (0.55, 0.50, 0.35), "DarkMetal", 0.045)
    cyl("PressureGauge", (0.51, -0.26, 1.17), 0.14, 0.06,
        "Paper", (pi / 2, 0, 0), 24)
    cyl("GaugeNeedle", (0.51, -0.30, 1.17), 0.025, 0.015,
        "BodyRed", (pi / 2, 0, 0), 12)
    box("Valve", (0.64, 0, 1.10), (0.12, 0.22, 0.16), "Orange", 0.015)
    export("SM_AirCompressor")


def engine_pallet():
    for y in (-0.43, 0, 0.43):
        box(f"PalletSlat_{y}", (0, y, 0.14), (1.62, 0.32, 0.12), "Wood", 0.012)
    for x in (-0.57, 0.57):
        box(f"PalletRunner_{x}", (x, 0, 0.06), (0.15, 1.36, 0.12), "Wood", 0.01)
    box("EngineBlock", (0, 0, 0.65), (1.17, 0.86, 0.72), "DarkMetal", 0.07)
    box("CylinderHead", (0, 0, 1.10), (1.30, 0.75, 0.24), "Metal", 0.04)
    for x in (-0.38, 0, 0.38):
        cyl(f"Intake_{x}", (x, 0.23, 1.33), 0.11, 0.27, "Metal", vertices=16)
    cyl("Flywheel", (-0.64, 0, 0.63), 0.34, 0.09, "Metal", (0, pi / 2, 0), 24)
    export("SM_EnginePallet")


def exhaust_rack():
    for x in (-1.05, 1.05):
        for y in (-0.32, 0.32):
            box(f"Post_{x}_{y}", (x, y, 0.92), (0.07, 0.07, 1.84), "Orange", 0.01)
    for z in (0.35, 1.05, 1.72):
        box(f"Rail_{z}", (0, 0, z), (2.18, 0.70, 0.07), "Metal", 0.012)
    for z in (0.55, 1.27):
        for y in (-0.18, 0.18):
            cyl(f"Pipe_{z}_{y}", (0, y, z), 0.10, 1.87,
                "DarkMetal", (0, pi / 2, 0), 16)
        cyl(f"Muffler_{z}", (0.35, 0, z + 0.20), 0.17, 0.70,
            "Metal", (0, pi / 2, 0), 20)
    export("SM_ExhaustRack")


def oil_drum():
    cyl("Barrel", (0, 0, 0.49), 0.34, 0.98, "Body", vertices=24)
    for z in (0.10, 0.49, 0.88):
        cyl(f"Rib_{z}", (0, 0, z), 0.355, 0.055, "Metal", vertices=24)
    cyl("Lid", (0, 0, 0.995), 0.345, 0.025, "DarkMetal", vertices=24)
    box("HazardStripe", (0, -0.344, 0.60), (0.45, 0.018, 0.16), "Orange", 0.01)
    export("SM_OilDrum")


def engine_hoist():
    box("Spine", (-0.55, 0, 1.12), (0.20, 0.22, 2.24), "Orange", 0.025)
    for y in (-0.50, 0.50):
        box(f"BaseArm_{y}", (0.22, y, 0.12), (1.80, 0.15, 0.18), "DarkMetal", 0.02)
        cyl(f"Caster_{y}", (0.94, y, 0.075), 0.075, 0.10,
            "Rubber", (pi / 2, 0, 0), 16)
    boom = box("Boom", (0.23, 0, 2.09), (1.75, 0.17, 0.17), "Orange", 0.025)
    boom.rotation_euler[1] = -0.16
    cyl("Winch", (-0.40, -0.17, 1.58), 0.20, 0.12,
        "Metal", (pi / 2, 0, 0), 20)
    cyl("Chain", (1.09, 0, 1.74), 0.025, 0.52, "Metal", vertices=8)
    box("Hook", (1.09, 0, 1.43), (0.13, 0.08, 0.13), "DarkMetal", 0.015)
    export("SM_EngineHoist")


def rogue_mechanic():
    box("Torso", (0, 0, 1.11), (0.70, 0.43, 0.78), "BodyRed", 0.11)
    box("Armor", (0.10, -0.24, 1.22), (0.46, 0.06, 0.39), "DarkMetal", 0.025)
    box("Visor", (0.10, -0.22, 1.73), (0.43, 0.08, 0.16), "Screen", 0.03)
    box("Head", (0, 0, 1.68), (0.48, 0.43, 0.38), "DarkMetal", 0.07)
    box("EyeBar", (0.02, -0.226, 1.71), (0.32, 0.025, 0.07), "Orange", 0.015)
    box("PowerPack", (-0.13, 0.27, 1.15), (0.48, 0.19, 0.57), "Metal", 0.045)
    for side in (-1, 1):
        x = side * 0.48
        cyl(f"Shoulder_{side}", (x, 0, 1.42), 0.20, 0.27,
            "Metal", (0, pi / 2, 0), 16)
        box(f"Arm_{side}", (side * 0.57, 0, 0.98),
            (0.24, 0.25, 0.68), "BodyRed", 0.07)
        box(f"Claw_{side}", (side * 0.57, -0.09, 0.59),
            (0.20, 0.33, 0.19), "DarkMetal", 0.035)
        box(f"Leg_{side}", (side * 0.22, 0, 0.39),
            (0.29, 0.33, 0.72), "DarkMetal", 0.055)
        box(f"Boot_{side}", (side * 0.22, -0.10, 0.08),
            (0.34, 0.51, 0.16), "Rubber", 0.035)
    export("SM_RogueMechanic")


clear()
car("SM_TunedCar", "Body")
car("SM_RedCar", "BodyRed")
rack()
lift()
dyno()
workbench()
terminal()
shipping_crate()
tire_stack()
tool_cabinet()
compressor()
engine_pallet()
exhaust_rack()
oil_drum()
engine_hoist()
rogue_mechanic()
