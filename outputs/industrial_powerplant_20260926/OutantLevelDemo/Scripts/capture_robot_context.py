import json
import os
import runpy
import unreal

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
E=unreal.EditorAssetLibrary
S=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
assert L.load_level('/Game/PowerFacility/Maps/L_PowerFacility')
stats={}
for role in ('Breacher','Sentry','Warden'):
    mesh=E.load_asset('/Game/PowerFacility/Robots/SM_SM_'+role)
    original_triangles=mesh.get_num_triangles(0)
    unreal.log('ROBOT_TRIANGLES '+role+' '+str(original_triangles))
    if original_triangles>=2000:
        reduction=unreal.StaticMeshReductionSettings(percent_triangles=1200.0/original_triangles,screen_size=1.0)
        options=unreal.StaticMeshReductionOptions(auto_compute_lod_screen_size=False,reduction_settings=[reduction])
        S.set_lods(mesh,options)
        E.save_loaded_asset(mesh)
    bounds=mesh.get_bounding_box()
    stats[role]={'source_triangles':original_triangles,'triangles':mesh.get_num_triangles(0),'vertices':mesh.get_num_vertices(0),
                 'height_cm':bounds.max.z-bounds.min.z,'material_slots':len(mesh.get_editor_property('static_materials'))}
    if stats[role]['triangles']>=2000:
        with open(os.path.join(ROOT,'Saved','BuildReports','robot_mesh_stats.json'),'w') as f:
            json.dump({'status':'FAIL','meshes':stats},f,indent=2)
        raise RuntimeError('Robot triangle budget not met: '+str(stats[role]))
for actor in A.get_all_level_actors():
    if actor.get_actor_label()=='CAM_Robot_InMap':
        A.destroy_actor(actor)
target=next(a for a in A.get_all_level_actors() if a.get_actor_label()=='ENEMY_M01_melee')
p=target.get_actor_location()
location=unreal.Vector(p.x+270,p.y-200,p.z+120)
cam=A.spawn_actor_from_class(unreal.CameraActor,location,
    unreal.MathLibrary.find_look_at_rotation(location,unreal.Vector(p.x,p.y,p.z+5)))
cam.set_actor_label('CAM_Robot_InMap')
c=cam.get_component_by_class(unreal.CameraComponent)
c.set_editor_property('field_of_view',50)
settings=c.get_editor_property('post_process_settings')
settings.set_editor_property('override_auto_exposure_method',True)
settings.set_editor_property('auto_exposure_method',unreal.AutoExposureMethod.AEM_MANUAL)
settings.set_editor_property('override_auto_exposure_bias',True)
settings.set_editor_property('auto_exposure_bias',0.0)
settings.set_editor_property('override_auto_exposure_apply_physical_camera_exposure',True)
settings.set_editor_property('auto_exposure_apply_physical_camera_exposure',False)
c.set_editor_property('post_process_settings',settings)
assert L.save_current_level()
with open(os.path.join(ROOT,'Saved','BuildReports','robot_mesh_stats.json'),'w') as f:
    json.dump({'status':'PASS','meshes':stats},f,indent=2)
os.environ['PF_CAPTURE_SUBDIR']='RobotsInMap'
os.environ['PF_CAPTURE_CAMERAS']='CAM_Robot_InMap,CAM_PF_Entry'
runpy.run_path(os.path.join(ROOT,'Scripts','capture_power_facility.py'),run_name='__main__')
