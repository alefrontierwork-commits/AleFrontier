"""Foundry 맵을 쿼터뷰 플레이 가능 상태로 만든다: 탑다운 템플릿 캐릭터(클릭 이동)·PlayerStart·내비 볼륨.
build_ue_blockout.py 로 맵을 만든 뒤 실행한다. 여러 번 실행해도 같은 결과(멱등)."""
import json
import traceback
from pathlib import Path
import unreal

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "evidence" / "ue_quarterview.json"
MAP = "/Game/Foundry/Maps/L_FoundryRooms"
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def tune_camera():
    """템플릿 스프링암(피치 -50, 요 45)을 벽 높이 5m에 맞춰 피치 -55, 암 길이 1800으로 조정."""
    bp = unreal.load_asset("/Game/TopDown/Blueprints/BP_TopDownCharacter")
    sub = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    lib = unreal.SubobjectDataBlueprintFunctionLibrary
    for h in sub.k2_gather_subobject_data_for_blueprint(bp):
        o = lib.get_object(lib.get_data(h))
        if isinstance(o, unreal.SpringArmComponent):
            o.set_editor_property("target_arm_length", 1800.0)
            o.set_editor_property("relative_rotation", unreal.Rotator(0, -55, 45))
            res = (o.get_editor_property("target_arm_length"), str(o.get_editor_property("relative_rotation")))
    unreal.BlueprintEditorLibrary.compile_blueprint(bp)
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    return res


def build():
    cam = tune_camera()
    if not L.load_level(MAP):
        raise RuntimeError("cannot load map")
    for a in A.get_all_level_actors():
        if isinstance(a, (unreal.PlayerStart, unreal.NavMeshBoundsVolume)):
            A.destroy_actor(a)
    # X 는 build_ue_blockout 과 같은 이유로 반전한 좌표계 (진입 x=0 이므로 영향 없음)
    ps = A.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(0, -300, 100), unreal.Rotator(0, 0, 90))
    ps.set_actor_label("PlayerStart_R2Entry")
    nav = A.spawn_actor_from_class(unreal.NavMeshBoundsVolume, unreal.Vector(0, 1500, 250))
    nav.set_actor_label("NavBounds_Rooms")
    nav.set_actor_scale3d(unreal.Vector(30, 50, 8))  # 기본 브러시 200cm 정육면체 기준: 60m x 100m x 16m
    gm = unreal.load_class(None, "/Game/TopDown/Blueprints/BP_TopDownGameMode.BP_TopDownGameMode_C")
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    world.get_world_settings().set_editor_property("default_game_mode", gm)
    saved = L.save_current_level()
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    REPORT.write_text(json.dumps({"status": "PASS", "saved": saved, "actors_after": len(A.get_all_level_actors()), "spring_arm": [cam[0], cam[1]], "game_mode": str(gm), "player_start": str(ps.get_actor_location())}, indent=1), encoding="utf-8")


try:
    build()
except Exception:
    REPORT.write_text(json.dumps({"status": "FAIL", "error": traceback.format_exc()}, indent=1), encoding="utf-8")
    raise
