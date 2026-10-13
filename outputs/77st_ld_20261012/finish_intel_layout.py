import unreal
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
assert L.load_level('/Game/TuningShop/Maps/L_ZeroIntel')
for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
    if a.actor_has_tag('TuningOverview'):a.camera_component.set_editor_property('ortho_width',9000)
assert L.save_current_level()
unreal.SystemLibrary.quit_editor()
