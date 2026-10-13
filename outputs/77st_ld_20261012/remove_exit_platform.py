"""Remove the platform overlapping the final exit console, rebuild navigation, save."""
import json
import time
from pathlib import Path
import unreal

root = Path(__file__).resolve().parent
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors_api = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert level.load_level('/Game/TuningShop/Maps/L_TuningRun')
actors = {a.get_actor_label(): a for a in actors_api.get_all_level_actors()}
assert 'Dispatch_ExitConsole' in actors
removed = []
if 'Dispatch_LoadingPlatform' in actors:
    actor = actors['Dispatch_LoadingPlatform']
    center, extent = actor.get_actor_bounds(False)
    removed.append(dict(label=actor.get_actor_label(), center=[center.x, center.y, center.z],
                        extent=[extent.x, extent.y, extent.z]))
    assert actors_api.destroy_actor(actor)
started = time.monotonic()

def tick(delta):
    if time.monotonic() - started < 8:
        return
    unreal.unregister_slate_post_tick_callback(handle)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    unreal.SystemLibrary.execute_console_command(world, 'RebuildNavigation')
    assert level.save_current_level()
    assert level.load_level('/Game/TuningShop/Maps/L_TuningRun')
    saved = {a.get_actor_label(): a for a in actors_api.get_all_level_actors()}
    assert 'Dispatch_LoadingPlatform' not in saved
    assert 'TuningExit' in [str(t) for t in saved['Dispatch_ExitConsole'].tags]
    (root/'evidence/exit_platform_removal.json').write_text(json.dumps(
        dict(status='PASS', removed=removed, exit_console_preserved=True), indent=2))
    unreal.SystemLibrary.quit_editor()

handle = unreal.register_slate_post_tick_callback(tick)
