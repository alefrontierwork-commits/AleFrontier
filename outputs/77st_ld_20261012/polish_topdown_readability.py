import unreal
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert L.load_level('/Game/TuningShop/Maps/L_ZeroTopDown')
for a in A.get_all_level_actors():
    if isinstance(a,unreal.TextRenderActor):a.set_actor_rotation(unreal.Rotator(0,90,90),False)
    if isinstance(a,unreal.DirectionalLight):
        a.light_component.set_editor_property('intensity',5.0)
        a.light_component.set_editor_property('light_color',unreal.Color(245,245,255,255))
    if isinstance(a,unreal.SkyLight):a.light_component.set_editor_property('intensity',1.5)
    if a.get_actor_label()=='Visual_LiveExposure':
        settings=a.get_editor_property('settings')
        settings.set_editor_property('auto_exposure_bias',0.0)
        a.set_editor_property('settings',settings)
    if a.get_actor_label()=='Top_Overview':a.camera_component.set_editor_property('ortho_width',13000)
assert L.save_current_level()
