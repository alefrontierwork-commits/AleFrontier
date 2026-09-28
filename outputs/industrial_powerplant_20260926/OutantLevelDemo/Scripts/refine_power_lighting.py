import json
import os
import runpy
import unreal

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
levels=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
MAP='/Game/PowerFacility/Maps/L_PowerFacility'
assert levels.load_level(MAP)
fill=next((a for a in actors.get_all_level_actors() if a.get_actor_label()=='PF_Lighting_Fill'),None)
if fill is None:
    fill=actors.spawn_actor_from_class(unreal.DirectionalLight,unreal.Vector(0,0,6000),unreal.Rotator(pitch=-50,yaw=145))
    fill.set_actor_label('PF_Lighting_Fill')
component=fill.get_component_by_class(unreal.DirectionalLightComponent)
component.set_editor_property('intensity',2.0)
component.set_editor_property('cast_shadows',False)
component.set_editor_property('light_color',unreal.Color(200,218,235,255))
for a in actors.get_all_level_actors():
    if a.get_actor_label().startswith('CAM_PF_'):
        c=a.get_component_by_class(unreal.CameraComponent)
        settings=c.get_editor_property('post_process_settings')
        settings.set_editor_property('auto_exposure_bias',.5)
        c.set_editor_property('post_process_settings',settings)
assert levels.save_current_level()
assert levels.load_level(MAP)
all_actors=actors.get_all_level_actors()
assert any(a.get_actor_label()=='PF_Lighting_Fill' for a in all_actors)
with open(os.path.join(ROOT,'Saved','BuildReports','lighting_refinement.json'),'w') as f:
    json.dump({'status':'PASS','actor_count':len(all_actors),'reason':'Lift crushed shadows observed in first engine captures'},f,indent=2)
runpy.run_path(os.path.join(ROOT,'Scripts','capture_power_facility.py'),run_name='__main__')
