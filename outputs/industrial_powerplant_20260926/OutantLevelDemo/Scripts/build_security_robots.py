"""Build three reusable low-poly static meshes and replace existing patrol visuals."""
import json
import os
import runpy
import traceback
import unreal

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT=os.path.join(ROOT,'Saved','BuildReports','robots.json')
MAP='/Game/PowerFacility/Maps/L_PowerFacility'
SHOW='/Game/PowerFacility/Maps/L_RobotShowcase'
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
S=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
E=unreal.EditorAssetLibrary
M={}
parts=[]

def box(name,position,size,mat,pitch=0,roll=0):
    actor=A.spawn_actor_from_object(E.load_asset('/Engine/BasicShapes/Cube.Cube'),
        unreal.Vector(*position),unreal.Rotator(pitch=pitch,roll=roll))
    actor.set_actor_label('ROBOT_PART_'+name)
    actor.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)))
    c=actor.get_component_by_class(unreal.StaticMeshComponent)
    c.set_material(0,M[mat]);c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    parts.append(actor)
    return actor

def build_mesh(role):
    global parts
    path='/Game/PowerFacility/Robots/SM_'+role
    generated_path='/Game/PowerFacility/Robots/SM_SM_'+role
    if E.does_asset_exist(generated_path):
        return E.load_asset(generated_path)
    if E.does_asset_exist(path):
        return E.load_asset(path)
    parts=[]
    armor='orange' if role=='Breacher' else ('teal' if role=='Sentry' else 'chalk')
    eye='cyan' if role=='Sentry' else 'amber'
    width=42 if role=='Sentry' else (66 if role=='Warden' else 52)
    # All models use X forward, Z up, feet at Z=0 and height about 180 cm.
    for side in (-1,1):
        y=side*20
        box('foot'+str(side),(9,y,9),(43,27,18),'steel')
        box('toe'+str(side),(25,y,13),(14,29,14),armor,pitch=-12)
        box('shin'+str(side),(0,y,35),(22,23,38),armor,pitch=side*4)
        box('knee'+str(side),(6,y,57),(29,27,16),'steel')
        box('kneeCap'+str(side),(22,y,57),(5,19,10),armor)
        box('thigh'+str(side),(-2,y,77),(23,24,29),'steel',pitch=-8)
    box('pelvis',(0,0,94),(32,51,22),'steel')
    box('waist',(0,0,109),(25,31,13),'dark')
    box('chest',(0,0,134),(40,width,41),armor,pitch=-8)
    box('belly',(18,0,121),(12,width-10,15),'steel')
    box('chestPlate',(24,0,143),(8,width-7,18),'chalk',pitch=-8)
    box('core',(30,0,141),(4,16,9),eye)
    box('neck',(0,0,158),(17,21,13),'dark')
    box('head',(5,0,171),(30,34,24),'steel')
    box('visor',(21,0,173),(4,29,7),eye)
    box('brow',(21,0,180),(11,37,5),armor,pitch=-12)
    box('backpack',(-28,0,135),(17,34,40),'steel')
    for z in (123,132,141):
        box('vent'+str(z),(-38,0,z),(4,27,4),'dark')
    for side in (-1,1):
        y=side*(width/2+12)
        box('shoulder'+str(side),(-1,y,147),(37,26,26),armor,roll=side*12)
        box('upperArm'+str(side),(0,y,123),(20,20,30),'steel',pitch=-10)
        box('elbow'+str(side),(7,y,104),(24,23,16),'dark')
        if role=='Breacher':
            box('gauntlet'+str(side),(17,y,92),(42,30,28),armor,pitch=12)
            for claw in (-1,1):
                box('claw%d_%d'%(side,claw),(43,y+claw*10,87),(24,7,11),'steel',pitch=15)
            box('wristLight'+str(side),(25,y,108),(12,20,4),eye)
        elif role=='Sentry' and side==-1:
            box('gunReceiver',(30,y,108),(58,22,25),armor)
            box('barrel',(67,y,109),(32,11,11),'steel')
            box('muzzle',(86,y,109),(8,16,16),'dark')
            box('muzzleGlow',(91,y,109),(3,7,7),eye)
            box('scope',(37,y,128),(27,9,10),'dark')
            box('scopeGlass',(52,y,128),(2,7,7),eye)
        elif role=='Warden' and side==1:
            box('shield',(30,y+8,112),(15,43,87),armor,pitch=-6)
            box('shieldBorder',(40,y+8,112),(5,33,73),'steel',pitch=-6)
            box('shieldStripe',(44,y+8,113),(4,6,55),eye,pitch=-6)
        else:
            box('forearm'+str(side),(9,y,91),(25,23,27),armor)
            box('hand'+str(side),(12,y,73),(22,22,14),'steel')
    if role=='Sentry':
        box('sensorMast',(-26,15,164),(7,7,42),'steel')
        box('sensorHead',(-26,15,183),(15,30,10),armor)
        box('sensorEye',(-17,15,183),(3,22,5),eye)
    if role=='Warden':
        for side in (-1,1):
            box('pauldron'+str(side),(-8,side*43,160),(43,31,18),armor,roll=side*15)
        box('hammerShaft',(27,-47,92),(9,9,75),'steel')
        box('hammerHead',(27,-47,58),(38,39,26),'orange')
        box('hammerBand',(48,-47,58),(4,28,18),eye)
    settings=unreal.MeshMergingSettings()
    settings.set_editor_property('pivot_point_at_zero',True)
    settings.set_editor_property('merge_materials',False)
    settings.set_editor_property('merge_physics_data',False)
    options=unreal.MergeStaticMeshActorsOptions()
    options.set_editor_property('base_package_name',path)
    options.set_editor_property('spawn_merged_actor',True)
    options.set_editor_property('destroy_source_actors',True)
    options.set_editor_property('mesh_merging_settings',settings)
    merged=S.merge_static_mesh_actors(parts,options)
    if merged is None:
        raise RuntimeError('Mesh merge failed '+role)
    mesh=merged.get_component_by_class(unreal.StaticMeshComponent).get_editor_property('static_mesh')
    E.save_loaded_asset(mesh)
    A.destroy_actor(merged)
    return mesh

def cam(name,position,target,settings,fov=45):
    p=unreal.Vector(*position)
    actor=A.spawn_actor_from_class(unreal.CameraActor,p,unreal.MathLibrary.find_look_at_rotation(p,unreal.Vector(*target)))
    actor.set_actor_label(name)
    c=actor.get_component_by_class(unreal.CameraComponent)
    c.set_editor_property('field_of_view',fov)
    # Use camera-owned settings; never retain a struct view from an unloaded map.
    fresh=c.get_editor_property('post_process_settings')
    fresh.set_editor_property('override_auto_exposure_method',True)
    fresh.set_editor_property('auto_exposure_method',unreal.AutoExposureMethod.AEM_MANUAL)
    fresh.set_editor_property('override_auto_exposure_bias',True)
    fresh.set_editor_property('auto_exposure_bias',.3)
    fresh.set_editor_property('override_auto_exposure_apply_physical_camera_exposure',True)
    fresh.set_editor_property('auto_exposure_apply_physical_camera_exposure',False)
    c.set_editor_property('post_process_settings',fresh)
    return actor

def main():
    assert L.load_level(MAP)
    E.make_directory('/Game/PowerFacility/Robots')
    for key,name in {'steel':'M_PF_steel','dark':'M_PF_dark','chalk':'M_PF_chalk','orange':'M_PF_orange','teal':'M_PF_teal','amber':'M_NightAmber','cyan':'M_NightCyan'}.items():
        M[key]=E.load_asset('/Game/PowerFacility/Materials/'+name)
        assert M[key]
    meshes={role:build_mesh(role) for role in ('Breacher','Sentry','Warden')}
    evidence=[]
    camera_settings=None
    for actor in A.get_all_level_actors():
        label=actor.get_actor_label()
        if label=='CAM_PF_Entry':
            camera_settings=actor.get_component_by_class(unreal.CameraComponent).get_editor_property('post_process_settings')
        if not label.startswith('ENEMY_'):
            continue
        role='Sentry' if label.endswith('ranged') else ('Warden' if label.endswith('elite') else 'Breacher')
        component=actor.get_editor_property('marker_mesh')
        old=actor.get_actor_location()
        capsule=actor.get_component_by_class(unreal.CapsuleComponent)
        half=capsule.get_unscaled_capsule_half_height()
        patrol=actor.get_editor_property('patrol_enabled')
        component.set_static_mesh(meshes[role])
        component.set_editor_property('override_materials',[])
        component.set_relative_scale3d(unreal.Vector(1,1,1))
        component.set_relative_location(unreal.Vector(0,0,-half),False,False)
        component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        evidence.append({'actor':label,'role':role,'mesh':meshes[role].get_path_name(),
                         'location':[old.x,old.y,old.z],'patrol_enabled':patrol,'capsule_half_height':half})
    assert len(evidence)==12
    assert L.save_current_level()
    assert L.load_level(MAP)
    reloaded={a.get_actor_label():a for a in A.get_all_level_actors()}
    for row in evidence:
        a=reloaded[row['actor']]
        c=a.get_editor_property('marker_mesh')
        assert c.get_editor_property('static_mesh').get_path_name()==row['mesh']
        p=a.get_actor_location()
        assert [p.x,p.y,p.z]==row['location']
        assert a.get_editor_property('patrol_enabled')==row['patrol_enabled']
        assert c.get_collision_enabled()==unreal.CollisionEnabled.NO_COLLISION
    # Showcase is a separate map; it does not introduce display actors to gameplay.
    if E.does_asset_exist(SHOW):
        assert L.load_level(SHOW)
        A.destroy_actors(list(A.get_all_level_actors()))
    else:
        assert L.new_level(SHOW)
    box('StudioFloor',(0,0,-35),(1500,1500,40),'dark')
    for role,y in [('Breacher',-210),('Sentry',0),('Warden',210)]:
        box('Plinth'+role,(0,y,-7),(170,165,14),'steel')
        a=A.spawn_actor_from_object(meshes[role],unreal.Vector(0,y,0))
        a.set_actor_label('SHOW_'+role)
        label=A.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(105,y,8),unreal.Rotator(yaw=0))
        c=label.get_component_by_class(unreal.TextRenderComponent)
        c.set_text(role.upper())
        c.set_world_size(16)
        c.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
    for name,intensity,rotation in [('Key',4.0,unreal.Rotator(pitch=-45,yaw=160)),('Fill',2.0,unreal.Rotator(pitch=-30,yaw=-35))]:
        a=A.spawn_actor_from_class(unreal.DirectionalLight,unreal.Vector(0,0,800),rotation)
        a.set_actor_label('Studio'+name)
        c=a.get_component_by_class(unreal.DirectionalLightComponent)
        c.set_editor_property('intensity',intensity)
        if name=='Fill':c.set_editor_property('cast_shadows',False)
    cam('CAM_Robot_Lineup',(800,-380,320),(0,0,94),camera_settings,47)
    for role,y in [('Breacher',-210),('Sentry',0),('Warden',210)]:
        cam('CAM_Robot_'+role,(310,y-160,210),(0,y,94),camera_settings,45)
    assert L.save_current_level()
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
    with open(REPORT,'w') as f:
        json.dump({'status':'PASS','instances':evidence,'assets':{r:m.get_path_name() for r,m in meshes.items()},
                   'scope':'Rigid low-poly static mesh visuals. Existing patrol settings and actor positions preserved. No skeletal animation or combat AI added; runtime movement not yet tested.'},f,indent=2)
    os.environ['PF_CAPTURE_SUBDIR']='Robots'
    os.environ['PF_CAPTURE_MAP']=SHOW
    os.environ['PF_CAPTURE_CAMERAS']='CAM_Robot_Lineup,CAM_Robot_Breacher,CAM_Robot_Sentry,CAM_Robot_Warden'
    runpy.run_path(os.path.join(ROOT,'Scripts','capture_power_facility.py'),run_name='__main__')

try:
    main()
except Exception:
    with open(REPORT,'w') as f:json.dump({'status':'FAIL','error':traceback.format_exc()},f,indent=2)
    unreal.log_error(traceback.format_exc())
    unreal.SystemLibrary.quit_editor()
