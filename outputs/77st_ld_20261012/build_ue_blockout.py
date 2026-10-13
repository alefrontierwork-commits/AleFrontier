"""R2 전투룸(20m)과 R3 분기룸(12x10m) 그레이박스를 UE 5.7 맵으로 생성한다.
엔진 기본 도형(Cube/Cylinder)만 사용한다. 게임플레이(이동·AI·문 동작)는 없다.
실행: UnrealEditor-Cmd Foundry.uproject -run=pythonscript -script=<this> -NullRHI -unattended
단위: UE cm. 룸 R2 중심 (0,0), 진입은 남쪽(-Y). R3은 북쪽 복도 끝.
"""
import json
import traceback
from pathlib import Path
import unreal

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "evidence" / "ue_build.json"
MAP = "/Game/Foundry/Maps/L_FoundryRooms"
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EL = unreal.EditorAssetLibrary
TOOLS = unreal.AssetToolsHelpers.get_asset_tools()
CUBE = unreal.load_asset("/Engine/BasicShapes/Cube")
CYL = unreal.load_asset("/Engine/BasicShapes/Cylinder")
PALETTE = {"Floor": (.55, .60, .63), "Wall": (.16, .20, .24), "CoverLow": (.12, .55, .47), "CoverHigh": (.08, .10, .12),
           "Hazard": (.88, .47, .18), "SpawnA": (.75, .22, .17), "SpawnB": (.56, .27, .68), "SpawnC": (.17, .50, .72),
           "Player": (.95, .95, .95), "Terminal": (.10, .12, .14), "DoorA": (.88, .30, .12), "DoorB": (.12, .62, .55)}
actors = []
counts = {}


def material(name):
    path = "/Game/Foundry/Materials/M_" + name
    if EL.does_asset_exist(path):
        return EL.load_asset(path)
    m = TOOLS.create_asset("M_" + name, "/Game/Foundry/Materials", unreal.Material, unreal.MaterialFactoryNew())
    lib = unreal.MaterialEditingLibrary
    c = lib.create_material_expression(m, unreal.MaterialExpressionConstant3Vector, -300, 0)
    c.set_editor_property("constant", unreal.LinearColor(*PALETTE[name], 1))
    lib.connect_material_property(c, "", unreal.MaterialProperty.MP_BASE_COLOR)
    r = lib.create_material_expression(m, unreal.MaterialExpressionConstant, -300, 150)
    r.set_editor_property("r", .8)
    lib.connect_material_property(r, "", unreal.MaterialProperty.MP_ROUGHNESS)
    # 그레이박스는 조명 설정과 무관하게 보이도록 기본색을 발광에도 연결
    lib.connect_material_property(c, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    lib.recompile_material(m)
    EL.save_loaded_asset(m)
    return m


def box(label, mat, x, y, z, sx, sy, sz, mesh=None):
    """중심 좌표(x,y,z)와 크기(sx,sy,sz) cm 의 도형 하나."""
    x = -x  # UE는 왼손 좌표계: 북쪽을 볼 때 오른쪽이 -X이므로 설계도(동=오른쪽)와 맞추려 X를 반전
    a = A.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(x, y, z))
    a.set_actor_label(label)
    c = a.static_mesh_component
    c.set_static_mesh(mesh or CUBE)
    c.set_material(0, material(mat))
    a.set_actor_scale3d(unreal.Vector(sx / 100.0, sy / 100.0, sz / 100.0))
    counts[mat] = counts.get(mat, 0) + 1
    actors.append(label)
    return a


def text(label, s, x, y, z, size=70, yaw=-90, pitch=90):
    x = -x
    a = A.spawn_actor_from_class(unreal.TextRenderActor, unreal.Vector(x, y, z), unreal.Rotator(0, pitch, yaw))  # Rotator(roll, pitch, yaw)
    a.set_actor_label(label)
    t = a.text_render
    t.set_text(s)
    t.set_editor_property("world_size", size)
    t.set_editor_property("horizontal_alignment", unreal.HorizTextAligment.EHTA_CENTER)
    t.set_editor_property("text_render_color", unreal.Color(255, 255, 255, 255))
    return a


def room(prefix, cx, cy, w, d, doors):
    """바닥 + 4면 벽. doors: {'S':폭,'N':폭,'W':폭,'E':폭} 변 중앙에 문 틈(cm)."""
    H, T = 500, 100
    box(prefix + "_Floor", "Floor", cx, cy, -10, w + 2 * T, d + 2 * T, 20)
    for side, (px, py, lx, ly) in {"S": (cx, cy - d / 2 - T / 2, w + 2 * T, T), "N": (cx, cy + d / 2 + T / 2, w + 2 * T, T),
                                   "W": (cx - w / 2 - T / 2, cy, T, d), "E": (cx + w / 2 + T / 2, cy, T, d)}.items():
        gap = doors.get(side, 0)
        if not gap:
            box(f"{prefix}_Wall_{side}", "Wall", px, py, H / 2, lx, ly, H)
            continue
        horiz = side in ("S", "N")
        full = lx if horiz else ly
        seg = (full - gap) / 2
        for k, sgn in enumerate((-1, 1)):
            off = sgn * (gap / 2 + seg / 2)
            if horiz:
                box(f"{prefix}_Wall_{side}{k}", "Wall", px + off, py, H / 2, seg, ly, H)
            else:
                box(f"{prefix}_Wall_{side}{k}", "Wall", px, py + off, H / 2, lx, seg, H)
        # 문틀 상부
        if horiz:
            box(f"{prefix}_Lintel_{side}", "Wall", px, py, H - 75, gap, ly, 150)
        else:
            box(f"{prefix}_Lintel_{side}", "Wall", px, py, H - 75, lx, gap, 150)


def build():
    if not (L.load_level(MAP) if EL.does_asset_exist(MAP) else L.new_level(MAP)):
        raise RuntimeError("cannot create map")
    for a in A.get_all_level_actors():
        if isinstance(a, (unreal.StaticMeshActor, unreal.TextRenderActor, unreal.CameraActor, unreal.PointLight, unreal.DirectionalLight, unreal.SkyLight)):
            A.destroy_actor(a)

    # R2 전투룸 2000x2000, 남(진입)·북 문 400
    room("R2", 0, 0, 2000, 2000, {"S": 400, "N": 400})
    for i, (x, y) in enumerate([(-380, -450), (420, -450), (-380, 350), (420, 350)]):
        box(f"R2_CoverLow_{i}", "CoverLow", x, y, 55, 240, 100, 110)
    box("R2_CoverHigh_0", "CoverHigh", 0, 0, 100, 200, 200, 200)
    box("R2_Hazard", "Hazard", 650, 650, 4, 320, 320, 8, CYL)
    text("R2_HazardLabel", "STEAM VENT", 650, 650, 20, 45)
    for n, g, mt, x, y in [("A1", "A", "SpawnA", -480, 680), ("A2", "A", "SpawnA", -580, 420), ("B1", "B", "SpawnB", 700, -700),
                           ("C1", "C", "SpawnC", 0, 800)]:
        box(f"R2_Spawn_{n}", mt, x, y, 10, 110, 110, 20, CYL)
        text(f"R2_SpawnLabel_{n}", g, x, y, 25, 70)
    box("R2_PlayerStart", "Player", 0, -820, 10, 120, 120, 20, CYL)
    text("R2_PlayerLabel", "ENTRY", 0, -820, 25, 55)
    text("R2_Title", "R2 COMBAT ROOM 20m x 20m", -700, -1300, 20, 85)

    # 복도 R2 북문(y=1000) → R3 남문(y=2000), 폭 400
    for sx, nm in ((-300, "W"), (300, "E")):
        box(f"Corr_Wall_{nm}", "Wall", sx, 1500, 250, 100, 1000, 500)
    box("Corr_Floor", "Floor", 0, 1500, -10, 700, 1000, 20)

    # R3 분기룸 1200x1000 중심 (0, 2500), 남 진입 400, 서/동 문 400
    room("R3", 0, 2500, 1200, 1000, {"S": 400, "W": 400, "E": 400})
    box("R3_Terminal", "Terminal", 0, 2400, 70, 160, 80, 140)
    text("R3_TerminalLabel", "INFO TERMINAL", 0, 2250, 150, 50)
    for side, mat, x, nm, lbl in (("W", "DoorA", -650, "A", "DOOR A: RISK"), ("E", "DoorB", 650, "B", "DOOR B: SAFE")):
        box(f"R3_Door{nm}", mat, x, 2500, 200, 30, 400, 400)
        sx = -1 if nm == "A" else 1
        # 문 너머 스텁(엘리트 실루엣 / 상점 소음 예고용 자리)
        box(f"R3_Stub{nm}_Floor", "Floor", sx * 900, 2500, -10, 500, 600, 20)
        box(f"R3_Stub{nm}_Wall_S", "Wall", sx * 900, 2150, 250, 500, 100, 500)
        box(f"R3_Stub{nm}_Wall_N", "Wall", sx * 900, 2850, 250, 500, 100, 500)
        box(f"R3_Stub{nm}_Wall_End", "Wall", sx * 1200, 2500, 250, 100, 800, 500)
        text(f"R3_DoorLabel_{nm}", lbl, sx * 650, 2500, 520, 70)
    box("R3_Silhouette", "SpawnA", -1000, 2500, 120, 80, 80, 240, CYL)
    box("R3_Counter", "CoverLow", 1000, 2500, 55, 300, 100, 110)
    text("R3_Title", "R3 FORK ROOM 12m x 10m", 0, 3150, 20, 85)

    # 조명
    sun = A.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 2000), unreal.Rotator(0, -55, 35))
    sun.set_actor_label("Sun"); sun.light_component.set_editor_property("intensity", 6.0)
    sky = A.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 1500))
    sky.set_actor_label("SkyFill"); sky.light_component.set_editor_property("intensity", 1.2)

    # 카메라
    cams = {"Camera_Top_R2": ((0, 0, 3300), (-90, 90, 0)), "Camera_Iso_R2": ((0, -2600, 3300), (-55, 90, 0)),
            "Camera_Iso_R3": ((0, 1100, 2600), (-52, 90, 0)), "Camera_Top_All": ((0, 1400, 5600), (-90, 90, 0)),
            "Camera_Top_R3": ((0, 2500, 2300), (-90, 90, 0))}
    for name, (loc, rot) in cams.items():
        c = A.spawn_actor_from_class(unreal.CameraActor, unreal.Vector(*loc), unreal.Rotator(0, rot[0], rot[1]))
        c.set_actor_label(name)
    L.save_current_level()
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps({"status": "PASS", "map": MAP, "actors": len(A.get_all_level_actors()), "geometry": counts,
                                  "cameras": list(cams)}, indent=2, ensure_ascii=False), encoding="utf-8")


try:
    build()
except Exception:
    REPORT.parent.mkdir(exist_ok=True)
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()}, indent=2), encoding="utf-8")
    raise
