"""Build navigation in the editor world after initialization, then save and exit."""
import time
from pathlib import Path
import unreal

unreal.EditorPythonScripting.set_keep_python_script_alive(True)
level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
assert level.load_level('/Game/TuningShop/Maps/L_TuningRun')
started = time.monotonic()
def tick(delta):
    if time.monotonic() - started < 8:
        return
    unreal.unregister_slate_post_tick_callback(handle)
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    unreal.SystemLibrary.execute_console_command(world, 'RebuildNavigation')
    assert level.save_current_level()
    unreal.SystemLibrary.quit_editor()
handle = unreal.register_slate_post_tick_callback(tick)
