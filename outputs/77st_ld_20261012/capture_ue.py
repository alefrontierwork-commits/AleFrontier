"""Foundry 맵을 에디터에서 열고 SceneCapture2D로 카메라별 이미지를 저장한 뒤 종료한다 (뷰포트 비의존)."""
import json
import time
import traceback
from pathlib import Path
import unreal

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ue_shots"
OUT.mkdir(exist_ok=True)
REPORT = ROOT / "evidence" / "ue_capture.json"
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
if not L.load_level("/Game/Foundry/Maps/L_FoundryRooms"):
    raise RuntimeError("cannot load map")
cams = {a.get_actor_label(): a for a in A.get_all_level_actors() if isinstance(a, unreal.CameraActor)}
# 이름: 정사영 폭 cm (None = 원근)
SHOTS = {"Quarter_R2": "Q", "Quarter_R3": "Q", "Camera_Top_All": 8200, "Camera_Top_R2": 3900, "Camera_Top_R3": 3000, "Camera_Iso_R2": None, "Camera_Iso_R3": None}
import math
PAWN = unreal.load_class(None, "/Game/TopDown/Blueprints/BP_TopDownCharacter.BP_TopDownCharacter_C")
QUARTER = {"Quarter_R2": (0, -300), "Quarter_R3": (0, 2300)}  # 템플릿 스프링암: 피치 -55, 요 45, 암 1800, FOV 55
for qn, (qx, qy) in QUARTER.items():
    A.spawn_actor_from_class(PAWN, unreal.Vector(qx, qy, 92)).set_actor_label("TmpPawn_" + qn)
    pr, yw, arm = math.radians(-55), math.radians(45), 1800.0
    f = (math.cos(pr) * math.cos(yw), math.cos(pr) * math.sin(yw), math.sin(pr))
    c = A.spawn_actor_from_class(unreal.CameraActor, unreal.Vector(qx - arm * f[0], qy - arm * f[1], 92 - arm * f[2]), unreal.Rotator(0, -55, 45))
    c.set_actor_label(qn); cams[qn] = c
st = {"next": time.monotonic() + 60}


def finish(status, **kw):
    REPORT.write_text(json.dumps({"status": status, **kw}, indent=2))
    unreal.unregister_slate_post_tick_callback(handle)
    unreal.SystemLibrary.quit_editor()


ED = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
world = ED.get_editor_world()
rt = unreal.RenderingLibrary.create_render_target2d(world, 1600, 1000, unreal.TextureRenderTargetFormat.RTF_RGBA8)
cap = A.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(0, 0, 0))
comp = cap.get_component_by_class(unreal.SceneCaptureComponent2D)
comp.set_editor_property("texture_target", rt)
comp.set_editor_property("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
comp.set_editor_property("capture_every_frame", False)
# 첫 장은 셰이더 컴파일 예열용으로 한 번 더 찍는다
import os
if os.environ.get("FOUNDRY_DEBUG_GRID"):
    grid = unreal.load_asset("/Engine/EngineMaterials/WorldGridMaterial")
    for a in A.get_all_level_actors():
        if isinstance(a, unreal.StaticMeshActor):
            a.static_mesh_component.set_material(0, grid)
queue = ["Quarter_R2"] + list(SHOTS)
st.update(pending=None, files=[])


def tick(dt):
    try:
        if time.monotonic() < st["next"]:
            return
        if st["pending"]:
            unreal.RenderingLibrary.export_render_target(world, rt, str(OUT), st["pending"] + ".png")
            st["files"].append(st["pending"]); st["pending"] = None
        if not queue:
            sm = [a for a in A.get_all_level_actors() if isinstance(a, unreal.StaticMeshActor)]
            w = sm[0]
            lights = [a.get_actor_label() for a in A.get_all_level_actors() if "Light" in a.get_class().get_name()]
            finish("PASS", shots=st["files"], static_mesh_actors=len(sm), sample=[w.get_actor_label(), str(w.static_mesh_component.static_mesh), str(w.static_mesh_component.get_material(0)), str(w.get_actor_location()), str(w.get_actor_scale3d())], lights=lights); return
        name = queue.pop(0); c = cams[name]; ortho = SHOTS[name]
        ED.set_level_viewport_camera_info(c.get_actor_location(), c.get_actor_rotation())
        cap.set_actor_location_and_rotation(c.get_actor_location(), c.get_actor_rotation(), False, False)
        if ortho and ortho != "Q":
            comp.set_editor_property("projection_type", unreal.CameraProjectionMode.ORTHOGRAPHIC)
            comp.set_editor_property("ortho_width", float(ortho))
        else:
            comp.set_editor_property("projection_type", unreal.CameraProjectionMode.PERSPECTIVE)
            comp.set_editor_property("fov_angle", 55.0 if SHOTS[name] == "Q" else 60.0)
        comp.capture_scene()
        st["pending"] = name; st["next"] = time.monotonic() + 6
    except Exception:
        finish("FAIL", error=traceback.format_exc())


handle = unreal.register_slate_post_tick_callback(tick)
