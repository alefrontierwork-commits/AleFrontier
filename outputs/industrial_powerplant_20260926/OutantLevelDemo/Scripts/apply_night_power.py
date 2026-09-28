import json
import os
import runpy
import unreal

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
E=unreal.EditorAssetLibrary
MAP='/Game/PowerFacility/Maps/L_PowerFacility'
assert L.load_level(MAP)

def emissive(name,rgb):
    path='/Game/PowerFacility/Materials/'+name
    mat=E.load_asset(path) if E.does_asset_exist(path) else None
    if mat:
        return mat
    mat=unreal.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/PowerFacility/Materials',unreal.Material,unreal.MaterialFactoryNew())
    mat.set_editor_property('two_sided',True)
    mat.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT)
    node=unreal.MaterialEditingLibrary.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector)
    node.set_editor_property('constant',unreal.LinearColor(*rgb,1))
    unreal.MaterialEditingLibrary.connect_material_property(node,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    unreal.MaterialEditingLibrary.recompile_material(mat)
    E.save_loaded_asset(mat)
    return mat

sky=emissive('M_NightBackdrop',(.004,.008,.018))
amber=emissive('M_NightAmber',(4.5,1.45,.25))
cyan=emissive('M_NightCyan',(.12,2.0,2.6))
steel=E.load_asset('/Game/PowerFacility/Materials/M_PF_steel')
for actor in list(A.get_all_level_actors()):
    if actor.get_actor_label().startswith('NIGHT_'):
        A.destroy_actor(actor)
        continue
    directional=actor.get_component_by_class(unreal.DirectionalLightComponent)
    if directional:
        directional.set_editor_property('intensity',.85 if actor.get_actor_label()=='PF_Lighting_Fill' else 2.0)
        directional.set_editor_property('light_color',unreal.Color(r=165,g=187,b=220,a=255))
    sky_light=actor.get_component_by_class(unreal.SkyLightComponent)
    if sky_light:
        sky_light.set_editor_property('intensity',.3)
    fog=actor.get_component_by_class(unreal.ExponentialHeightFogComponent)
    if fog:
        fog.set_editor_property('fog_density',.004)
        fog.set_editor_property('fog_inscattering_luminance',unreal.LinearColor(.008,.015,.028,1))
    if actor.get_actor_label().startswith('CAM_PF_'):
        c=actor.get_component_by_class(unreal.CameraComponent)
        settings=c.get_editor_property('post_process_settings')
        settings.set_editor_property('auto_exposure_bias',0.0)
        c.set_editor_property('post_process_settings',settings)
    if actor.get_actor_label() in ('PF_Control_WindowBand','PF_Control_TowerGlass'):
        actor.get_component_by_class(unreal.StaticMeshComponent).set_material(0,cyan)

def shape(name,kind,position,scale,mat):
    a=A.spawn_actor_from_object(E.load_asset('/Engine/BasicShapes/'+kind+'.'+kind),unreal.Vector(*position))
    a.set_actor_label('NIGHT_'+name)
    a.set_actor_scale3d(unreal.Vector(*scale))
    c=a.get_component_by_class(unreal.StaticMeshComponent)
    c.set_material(0,mat)
    c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    c.set_editor_property('cast_shadow',False)
    return a

shape('SkyDome','Sphere',(0,0,0),(2000,2000,2000),sky)
fixtures=[(-660,-5700,40,True),(660,-5700,40,True),(-1700,-2400,20,True),
          (-3350,-1300,600,True),(-3350,1100,600,True),(3150,-1700,-90,False),
          (3150,1200,-90,False),(-1900,1300,300,True),(1900,1300,300,True),
          (-1500,3000,720,True),(1350,2900,720,False)]
for i,(x,y,z,warm) in enumerate(fixtures):
    shape('Pole%02d'%i,'Cube',(x,y,z+200),(.12,.12,4),steel)
    shape('Lamp%02d'%i,'Cube',(x,y,z+400),(.8,.35,.18),amber if warm else cyan)
    light=A.spawn_actor_from_class(unreal.PointLight,unreal.Vector(x,y,z+385))
    light.set_actor_label('NIGHT_Worklight%02d'%i)
    c=light.get_component_by_class(unreal.PointLightComponent)
    c.set_editor_property('intensity',450.0)
    c.set_editor_property('attenuation_radius',1600.0)
    c.set_editor_property('light_color',unreal.Color(r=255,g=165,b=78,a=255) if warm else unreal.Color(r=70,g=205,b=235,a=255))
    c.set_editor_property('cast_shadows',False)
assert L.save_current_level()
assert L.load_level(MAP)
labels=[a.get_actor_label() for a in A.get_all_level_actors()]
assert sum(n.startswith('NIGHT_Worklight') for n in labels)==11
assert 'NIGHT_SkyDome' in labels
with open(os.path.join(ROOT,'Saved','BuildReports','night_pass.json'),'w') as f:
    json.dump({'status':'PASS','worklights':11,'dark_backdrop':True,'actor_count':len(labels),'runtime_playtest':False},f,indent=2)
os.environ['PF_CAPTURE_SUBDIR']='Night'
runpy.run_path(os.path.join(ROOT,'Scripts','capture_power_facility.py'),run_name='__main__')
