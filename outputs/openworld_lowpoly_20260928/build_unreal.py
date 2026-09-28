"""Build native Unreal low-poly instances directly, preserving other projects."""
import json
import math
import subprocess
import traceback
from pathlib import Path
import unreal

ROOT=Path(__file__).resolve().parent
MAP='/Game/AshCity/Maps/L_AshCity'
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
E=unreal.EditorAssetLibrary
SUB=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
AT=unreal.AssetToolsHelpers.get_asset_tools()

def log(event,summary,artifact,evidence=''):
    cmd=['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1',
         '-Event',event,'-Task','Seamless lowpoly world','-Summary',summary,'-Artifact',str(artifact)]
    if evidence:cmd+=['-Evidence',evidence]
    subprocess.run(cmd,check=True,capture_output=True)

def vec(p):return unreal.Vector(*(v*100 for v in p))

def build():
    manifest=json.loads((ROOT/'layout.json').read_text())
    if E.does_asset_exist(MAP):raise RuntimeError('Existing map preserved; do not rebuild over user edits.')
    assert L.new_level(MAP)
    materials={}
    for name,rgb in manifest['palette'].items():
        mat=AT.create_asset('M_'+name,'/Game/AshCity/Materials',unreal.Material,unreal.MaterialFactoryNew())
        ed=unreal.MaterialEditingLibrary
        color=ed.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector,-400,0)
        color.set_editor_property('constant',unreal.LinearColor(*rgb,1))
        ed.connect_material_property(color,'',unreal.MaterialProperty.MP_BASE_COLOR)
        rough=ed.create_material_expression(mat,unreal.MaterialExpressionConstant,-400,140)
        rough.set_editor_property('r',.35 if name=='Water' else .85)
        ed.connect_material_property(rough,'',unreal.MaterialProperty.MP_ROUGHNESS)
        # A tiny fill prevents total blackness in a non-Lumen blockout.
        emissive=ed.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector,-400,280)
        factor=.7 if name=='Amber' else .055
        emissive.set_editor_property('constant',unreal.LinearColor(*(v*factor for v in rgb),1))
        ed.connect_material_property(emissive,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR)
        ed.recompile_material(mat)
        assert E.save_loaded_asset(mat)
        log('MODIFIED','Created native Unreal material',mat.get_path_name())
        materials[name]=mat
    shapes={s:unreal.load_asset('/Engine/BasicShapes/'+s) for s in ('Cube','Cylinder','Cone')}
    summary=[]
    for index,group in enumerate(manifest['groups']):
        actor=A.spawn_actor_from_class(unreal.Actor,unreal.Vector())
        label='WORLD_'+group['region']+'_'+group['shape']+'_'+group['material']
        actor.set_actor_label(label)
        actor.set_folder_path('World/'+group['region'])
        actor.set_editor_property('tags',[unreal.Name('AshCity'),unreal.Name(group['region'])])
        handles=SUB.k2_gather_subobject_data_for_instance(actor)
        handle,reason=SUB.add_new_subobject(unreal.AddNewSubobjectParams(
            parent_handle=handles[0],new_class=unreal.HierarchicalInstancedStaticMeshComponent))
        data=unreal.SubobjectDataBlueprintFunctionLibrary.get_data(handle)
        comp=unreal.SubobjectDataBlueprintFunctionLibrary.get_associated_object(data)
        assert isinstance(comp,unreal.HierarchicalInstancedStaticMeshComponent),(label,reason)
        comp.set_static_mesh(shapes[group['shape']])
        comp.set_material(0,materials[group['material']])
        comp.set_editor_property('mobility',unreal.ComponentMobility.STATIC)
        comp.set_collision_profile_name('BlockAll')
        if group['region']=='Backdrop':comp.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        transforms=[]
        for x,y,z,sx,sy,sz,yaw,pitch,roll in group['instances']:
            transforms.append(unreal.Transform(location=vec((x,y,z)),
                rotation=unreal.Rotator(pitch=pitch,yaw=yaw,roll=roll),scale=unreal.Vector(sx,sy,sz)))
        comp.add_instances(transforms,False,False)
        assert comp.get_instance_count()==len(transforms)
        summary.append({'actor':label,'instances':len(transforms),'collision':str(comp.get_collision_profile_name())})
        unreal.log(f'ASH_BUILD {index+1}/{len(manifest["groups"])} {label} {len(transforms)}')
    sun=A.spawn_actor_from_class(unreal.DirectionalLight,vec((0,0,3000)),unreal.Rotator(pitch=-28,yaw=-35))
    sun.set_actor_label('Lighting_StormMoon')
    sun.light_component.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
    sun.light_component.set_editor_property('intensity',.8)
    sun.light_component.set_light_color(unreal.LinearColor(.55,.65,.85,1))
    sun.light_component.set_editor_property('atmosphere_sun_light',True)
    sky=A.spawn_actor_from_class(unreal.SkyLight,vec((0,0,1000)))
    sky.set_actor_label('Lighting_ColdSky')
    sky.light_component.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
    sky.light_component.set_editor_property('real_time_capture',True)
    sky.light_component.set_editor_property('intensity',.25)
    A.spawn_actor_from_class(unreal.SkyAtmosphere,unreal.Vector())
    fog=A.spawn_actor_from_class(unreal.ExponentialHeightFog,vec((0,0,-50)))
    fog.set_actor_label('Lighting_GorgeMist')
    fc=fog.get_component_by_class(unreal.ExponentialHeightFogComponent)
    fc.set_editor_property('fog_density',.006)
    fc.set_editor_property('fog_height_falloff',.12)
    fc.set_editor_property('fog_inscattering_luminance',unreal.LinearColor(.025,.035,.05,1))
    fc.set_editor_property('start_distance',30000)
    fc.set_editor_property('fog_max_opacity',.6)
    for name,(location,target) in manifest['cameras'].items():
        camera=A.spawn_actor_from_class(unreal.CameraActor,vec(location),
            unreal.MathLibrary.find_look_at_rotation(vec(location),vec(target)))
        camera.set_actor_label('Camera_'+name)
        camera.set_folder_path('ReviewCameras')
        camera.camera_component.set_editor_property('field_of_view',55)
    character=unreal.load_class(None,'/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter.BP_ThirdPersonCharacter_C')
    cdo=unreal.get_default_object(character)
    cdo.character_movement.set_editor_property('max_walk_speed',500)
    cdo.character_movement.set_editor_property('max_step_height',45)
    cdo.capsule_component.set_capsule_half_height(100)
    cdo.mesh.set_relative_location(unreal.Vector(0,0,-100),False,True)
    assert E.save_asset('/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter',only_if_is_dirty=False)
    log('MODIFIED','Configured 2m capsule and 5m/s third-person walking',
        '/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter')
    start=A.spawn_actor_from_class(unreal.PlayerStart,vec(manifest['spawn']))
    start.set_actor_label('PlayerStart_WestIndustry')
    world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    gm=unreal.load_class(None,'/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode_C')
    world.get_world_settings().set_editor_property('default_game_mode',gm)
    world.get_world_settings().set_editor_property('kill_z',-100000)
    editor=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
    loc,target=manifest['cameras']['Overview']
    editor.set_level_viewport_camera_info(vec(loc),unreal.MathLibrary.find_look_at_rotation(vec(loc),vec(target)))
    assert L.save_current_level()
    log('MODIFIED','Saved unified world with seven districts and instanced native geometry',MAP)
    report={'status':'PASS','map':MAP,'world_mode':'single persistent resident world',
        'groups':summary,'instance_count':sum(g['instances'] for g in summary),
        'width_m':12000,'height_m':12000,'character_capsule_height_cm':200,'speed_cm_s':500,
        'runtime_test':'pending','source':'native Unreal instances, not generated image geometry'}
    (ROOT/'evidence/build.json').write_text(json.dumps(report,indent=2))
    log('VERIFIED','Unreal world build finished',ROOT/'evidence/build.json',
        f'Saved {MAP}; {len(summary)} groups; {report["instance_count"]} instances')
    unreal.log('ASH_WORLD_BUILD_PASS')

try:build()
except Exception:
    (ROOT/'evidence/build.json').write_text(json.dumps({'status':'FAIL','error':traceback.format_exc()},indent=2))
    log('VERIFY_FAILED','Unreal build stopped',ROOT/'evidence/build.json',traceback.format_exc()[-1200:])
    raise
