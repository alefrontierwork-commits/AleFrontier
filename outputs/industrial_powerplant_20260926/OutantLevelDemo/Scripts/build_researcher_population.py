"""Create rigid low-poly researchers and zone the twelve existing enemies."""
import os
import json
import runpy
import traceback
import unreal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT = os.path.join(ROOT, 'Saved', 'BuildReports', 'researcher_population.json')
MAP = '/Game/PowerFacility/Maps/L_PowerFacility'
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
S = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
E = unreal.EditorAssetLibrary
M = {}
parts = []

def material(name, color):
    path = '/Game/PowerFacility/Materials/' + name
    if E.does_asset_exist(path):
        return E.load_asset(path)
    m = unreal.AssetToolsHelpers.get_asset_tools().create_asset(name, '/Game/PowerFacility/Materials', unreal.Material, unreal.MaterialFactoryNew())
    ed = unreal.MaterialEditingLibrary
    c = ed.create_material_expression(m, unreal.MaterialExpressionConstant3Vector)
    c.set_editor_property('constant', unreal.LinearColor(*color, 1))
    ed.connect_material_property(c, '', unreal.MaterialProperty.MP_BASE_COLOR)
    ed.recompile_material(m)
    E.save_loaded_asset(m)
    return m

def box(name, p, size, mat, pitch=0, roll=0):
    a = A.spawn_actor_from_object(E.load_asset('/Engine/BasicShapes/Cube'), unreal.Vector(*p), unreal.Rotator(pitch=pitch, roll=roll))
    a.set_actor_label('RESEARCH_PART_' + name)
    a.set_actor_scale3d(unreal.Vector(*(v/100 for v in size)))
    c = a.get_component_by_class(unreal.StaticMeshComponent)
    c.set_material(0, M[mat])
    c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    parts.append(a)
    return a

def researcher(role):
    parts.clear()
    senior = role == 'Senior'
    path = '/Game/PowerFacility/Researchers/SM_' + role
    actual = '/Game/PowerFacility/Researchers/SM_SM_' + role
    if E.does_asset_exist(actual):
        return E.load_asset(actual)
    for side in (-1, 1):
        y = side * 12
        box('shoe', (6,y,6), (30,18,12), 'dark')
        box('trouser', (0,y,37), (17,18,52), 'steel', pitch=side*3)
        box('thigh', (0,y,75), (19,21,32), 'steel')
    box('hips', (0,0,93), (26,41,19), 'steel')
    box('shirt', (0,0,121), (27,39,43), 'dark')
    box('coatBack', (-16,0,120), (8,49,54), 'chalk')
    for side in (-1,1):
        box('coatFront', (13,side*16,119), (8,17,52), 'chalk', roll=side*4)
        box('lapel', (19,side*10,137), (5,10,24), 'chalk', roll=side*20)
        box('shoulder', (0,side*27,139), (27,19,18), 'chalk', roll=side*12)
        box('sleeve', (0,side*30,121), (17,18,26), 'chalk', pitch=-8)
        box('lowerArm', (5,side*32,99), (15,16,25), 'chalk' if senior else 'skin', pitch=-12)
        box('hand', (10,side*32,82), (13,13,13), 'skin')
        if senior:
            box('coatTail', (-3,side*20,72), (34,15,55), 'chalk', roll=side*8)
            box('lining', (15,side*18,72), (3,10,49), 'teal', roll=side*8)
    box('neck', (0,0,151), (13,15,14), 'skin')
    box('head', (2,0,168), (22,23,28), 'skin')
    box('jaw', (6,0,157), (17,19,10), 'skin')
    box('nose', (15,0,167), (7,5,8), 'skin')
    box('hairTop', (-1,0,183), (26,27,8), 'gray' if senior else 'hair', pitch=-8)
    box('hairBack', (-11,0,173), (6,26,21), 'gray' if senior else 'hair')
    for side in (-1,1):
        box('eye', (13,side*7,172), (2,5,3), 'dark')
        box('brow', (14,side*7,176), (3,8,3), 'gray' if senior else 'hair', roll=side*8)
    box('badge', (19,-16,125), (3,9,12), 'teal')
    if senior:
        box('powerPack', (-28,0,125), (20,30,38), 'steel')
        box('gauntlet', (10,32,102), (24,24,30), 'steel')
        box('gauntletLight', (24,32,103), (3,13,17), 'amber')
        box('electrode', (15,-34,65), (7,7,96), 'steel', pitch=-12)
        for z in (27,42,57):
            box('electrodeRing', (15,-34,z), (11,11,6), 'amber')
        box('respirator', (19,0,148), (10,23,10), 'steel')
    else:
        box('goggles', (15,0,172), (4,26,8), 'teal')
        box('armband', (0,-30,118), (19,20,8), 'orange')
        box('probe', (18,-33,77), (17,15,28), 'steel', pitch=-20)
        box('probeLight', (28,-33,78), (3,10,20), 'cyan', pitch=-20)
        box('caseHandle', (10,33,69), (8,19,10), 'dark')
        box('sampleCase', (10,33,52), (23,31,27), 'steel')
        box('caseStripe', (23,33,52), (3,8,20), 'orange')
    settings = unreal.MeshMergingSettings()
    settings.set_editor_property('pivot_point_at_zero', True)
    settings.set_editor_property('merge_materials', False)
    settings.set_editor_property('merge_physics_data', False)
    opt = unreal.MergeStaticMeshActorsOptions()
    opt.set_editor_property('base_package_name', path)
    opt.set_editor_property('spawn_merged_actor', True)
    opt.set_editor_property('destroy_source_actors', True)
    opt.set_editor_property('mesh_merging_settings', settings)
    merged = S.merge_static_mesh_actors(parts, opt)
    mesh = merged.get_component_by_class(unreal.StaticMeshComponent).get_editor_property('static_mesh')
    if mesh.get_num_triangles(0) > 1800:
        reduction = unreal.StaticMeshReductionSettings(percent_triangles=1800.0/mesh.get_num_triangles(0), screen_size=1)
        S.set_lods(mesh, unreal.StaticMeshReductionOptions(auto_compute_lod_screen_size=False, reduction_settings=[reduction]))
    E.save_loaded_asset(mesh)
    A.destroy_actor(merged)
    return mesh

def camera(name, p, target, fov=48):
    p = unreal.Vector(*p)
    a = A.spawn_actor_from_class(unreal.CameraActor, p, unreal.MathLibrary.find_look_at_rotation(p, unreal.Vector(*target)))
    a.set_actor_label(name)
    c = a.get_component_by_class(unreal.CameraComponent)
    c.set_editor_property('field_of_view', fov)
    s = c.get_editor_property('post_process_settings')
    for prop, val in [('override_auto_exposure_method',True),('auto_exposure_method',unreal.AutoExposureMethod.AEM_MANUAL),('override_auto_exposure_bias',True),('auto_exposure_bias',.4),('override_auto_exposure_apply_physical_camera_exposure',True),('auto_exposure_apply_physical_camera_exposure',False)]:
        s.set_editor_property(prop,val)
    c.set_editor_property('post_process_settings',s)

def main():
    assert L.load_level(MAP)
    for key, name in {'steel':'M_PF_steel','dark':'M_PF_dark','chalk':'M_PF_chalk','orange':'M_PF_orange','teal':'M_PF_teal','amber':'M_NightAmber','cyan':'M_NightCyan'}.items():
        M[key] = E.load_asset('/Game/PowerFacility/Materials/'+name)
    M['skin'] = material('M_ResearchSkin', (.55,.34,.23))
    M['hair'] = material('M_ResearchHair', (.045,.028,.02))
    M['gray'] = material('M_ResearchGray', (.32,.34,.35))
    meshes = {'Junior':researcher('Junior'), 'Senior':researcher('Senior'), 'Guard':E.load_asset('/Game/PowerFacility/Robots/SM_SM_Sentry')}
    rows = []
    for a in A.get_all_level_actors():
        if a.get_actor_label().startswith('CAM_Population_'):
            A.destroy_actor(a)
            continue
        if not a.get_actor_label().startswith('ENEMY_'):
            continue
        if a.get_actor_label() == 'ENEMY_M04_melee':
            a.set_actor_location(unreal.Vector(1600,950,390),False,False)
        p = a.get_actor_location()
        role = 'Senior' if p.y > 2200 else ('Guard' if p.y < -2000 or abs(p.x)>2400 else 'Junior')
        c = a.get_editor_property('marker_mesh')
        half = a.get_component_by_class(unreal.CapsuleComponent).get_unscaled_capsule_half_height()
        c.set_static_mesh(meshes[role])
        c.set_editor_property('override_materials', [])
        c.set_relative_scale3d(unreal.Vector(1,1,1))
        c.set_relative_location(unreal.Vector(0,0,-half),False,False)
        c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        a.set_actor_rotation(unreal.Rotator(yaw=-90),False)
        a.set_folder_path('Population/'+role)
        rows.append({'actor':a.get_actor_label(),'role':role,'location':[p.x,p.y,p.z],'mesh':meshes[role].get_path_name(),'patrol_enabled':a.get_editor_property('patrol_enabled')})
    assert {r:sum(x['role']==r for x in rows) for r in meshes} == {'Junior':4,'Senior':2,'Guard':6}
    for role, label in [('Guard','ENEMY_M01_melee'),('Junior','ENEMY_M03_melee'),('Senior','ENEMY_M06_melee')]:
        row = next(x for x in rows if x['actor']==label)
        x,y,z = row['location']
        camera('CAM_Population_'+role,(x+(-235 if role=='Junior' else 235),y-350,z+120),(x,y,z+4),47)
    assert L.save_current_level()
    assert L.load_level(MAP)
    actors = {a.get_actor_label():a for a in A.get_all_level_actors()}
    for row in rows:
        a = actors[row['actor']]
        assert a.get_editor_property('marker_mesh').get_editor_property('static_mesh').get_path_name()==row['mesh']
        p=a.get_actor_location()
        assert [p.x,p.y,p.z]==row['location']
        assert a.get_editor_property('patrol_enabled')==row['patrol_enabled']
    stats={r:{'mesh':m.get_path_name(),'triangles':m.get_num_triangles(0)} for r,m in meshes.items()}
    assert all(s['triangles']<=2000 for s in stats.values())
    with open(REPORT,'w') as f:
        json.dump({'status':'PASS','instances':rows,'meshes':stats,'scope':'Saved-map visual population; rigid static meshes, existing patrol settings, no new combat or skeletal animation.'},f,indent=2)
    os.environ['PF_CAPTURE_SUBDIR']='ResearcherPopulation'
    os.environ['PF_CAPTURE_CAMERAS']='CAM_Population_Guard,CAM_Population_Junior,CAM_Population_Senior,CAM_PF_Overview'
    runpy.run_path(os.path.join(ROOT,'Scripts','capture_power_facility.py'),run_name='__main__')

try:
    main()
except Exception:
    with open(REPORT,'w') as f:
        json.dump({'status':'FAIL','error':traceback.format_exc()},f,indent=2)
    unreal.log_error(traceback.format_exc())
    unreal.SystemLibrary.quit_editor()
