import unreal
import json
import traceback
from pathlib import Path

ROOT=Path(__file__).resolve().parent
REPORT=ROOT/'evidence'/'unreal_build.json'
MAP='/Game/RuinedDowntown/Maps/L_RuinedRelay'
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EL=unreal.EditorAssetLibrary
assets=unreal.AssetToolsHelpers.get_asset_tools()

def build():
    manifest=json.loads((ROOT/'scene_manifest.json').read_text())
    if EL.does_asset_exist(MAP):
        raise RuntimeError('Map already exists; use verify_unreal.py to inspect it. Preserve edits before regeneration.')
    if not L.new_level(MAP):
        raise RuntimeError('Cannot create outpost map')
    mats={}
    for name,rgb in manifest['palette'].items():
        mat_path='/Game/RuinedDowntown/Materials/M_'+name
        existing=EL.load_asset(mat_path) if EL.does_asset_exist(mat_path) else None
        if existing:
            mats[name]=existing
            continue
        mat=assets.create_asset('M_'+name,'/Game/RuinedDowntown/Materials',unreal.Material,unreal.MaterialFactoryNew())
        ed=unreal.MaterialEditingLibrary
        color=ed.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector,-300,0)
        color.set_editor_property('constant',unreal.LinearColor(*rgb,1))
        ed.connect_material_property(color,'',unreal.MaterialProperty.MP_BASE_COLOR)
        rough=ed.create_material_expression(mat,unreal.MaterialExpressionConstant,-300,150)
        rough.set_editor_property('r',.78)
        ed.connect_material_property(rough,'',unreal.MaterialProperty.MP_ROUGHNESS)
        if name=='Cyan':
            ed.connect_material_property(color,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR)
        ed.recompile_material(mat)
        EL.save_loaded_asset(mat)
        mats[name]=mat
    imported=[]
    for item in manifest['assets']:
        task=unreal.AssetImportTask()
        task.set_editor_property('filename',str(ROOT/'Meshes'/item['file']))
        task.set_editor_property('destination_path','/Game/RuinedDowntown/Meshes')
        task.set_editor_property('destination_name',item['name'])
        task.set_editor_property('automated',True)
        task.set_editor_property('save',True)
        task.set_editor_property('replace_existing',True)
        opts=unreal.FbxImportUI()
        opts.set_editor_property('import_mesh',True)
        opts.set_editor_property('import_as_skeletal',False)
        opts.set_editor_property('import_materials',False)
        opts.set_editor_property('import_textures',False)
        opts.set_editor_property('automated_import_should_detect_type',False)
        opts.set_editor_property('mesh_type_to_import',unreal.FBXImportType.FBXIT_STATIC_MESH)
        data=opts.get_editor_property('static_mesh_import_data')
        data.set_editor_property('combine_meshes',True)
        data.set_editor_property('auto_generate_collision',False)
        data.set_editor_property('generate_lightmap_u_vs',False)
        task.set_editor_property('options',opts)
        assets.import_asset_tasks([task])
        paths=task.get_editor_property('imported_object_paths')
        meshes=[EL.load_asset(p) for p in paths if isinstance(EL.load_asset(p),unreal.StaticMesh)]
        if len(meshes)!=1:
            raise RuntimeError('Expected one grouped mesh: '+str(paths))
        mesh=meshes[0]
        used=[]
        for i,slot in enumerate(mesh.get_editor_property('static_materials')):
            slotname=str(slot.get_editor_property('imported_material_slot_name'))
            key=next((key for key in mats if slotname==key or slotname.startswith(key+'.')),None)
            if key is None:
                raise RuntimeError('Unknown material slot '+slotname)
            mesh.set_material(i,mats[key])
            used.append(key)
        mesh.get_editor_property('body_setup').set_editor_property('collision_trace_flag',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
        EL.save_loaded_asset(mesh)
        actor=A.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(0,0,0))
        actor.set_actor_label(item['name'])
        actor.set_folder_path('Environment/'+item['name'][3:])
        comp=actor.get_component_by_class(unreal.StaticMeshComponent)
        comp.set_static_mesh(mesh)
        comp.set_collision_profile_name('BlockAll')
        origin,extent=actor.get_actor_bounds(False)
        dims=[extent.x*2,extent.y*2,extent.z*2]
        if item['name']=='SM_Terrain':
            if not (13000<max(dims[:2])<16000 and 11000<min(dims[:2])<14000):
                raise RuntimeError('Unexpected FBX centimeter scale '+str(dims))
        imported.append({'asset':mesh.get_path_name(),'bounds_cm':dims,'materials':used})
    sun=A.spawn_actor_from_class(unreal.DirectionalLight,unreal.Vector(0,0,8000),unreal.Rotator(pitch=-45,yaw=-35))
    sun.set_actor_label('Outpost_Sun')
    sun.light_component.set_editor_property('intensity',5)
    sun.light_component.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
    sky=A.spawn_actor_from_class(unreal.SkyLight,unreal.Vector(0,0,5000))
    sky.light_component.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
    sky.light_component.set_editor_property('real_time_capture',True)
    sky.light_component.set_editor_property('intensity',1)
    A.spawn_actor_from_class(unreal.SkyAtmosphere,unreal.Vector(0,0,0))
    cameras={}
    for name,loc,target in [('Overview',(17000,-21000,19000),(0,0,2300)),('Relay',(800,-5700,1400),(0,900,1600)),('Top',(0,0,23000),(0,0,0))]:
        rotation=unreal.MathLibrary.find_look_at_rotation(unreal.Vector(*loc),unreal.Vector(*target))
        cam=A.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(*loc),rotation)
        cam.set_actor_label('Camera_'+name)
        cam.camera_component.set_editor_property('field_of_view',55)
        cameras[name]=cam
    if not L.save_current_level():
        raise RuntimeError('Map save failed')
    EL.save_directory('/Game/RuinedDowntown',only_if_is_dirty=False,recursive=True)
    if not L.load_level(MAP):
        raise RuntimeError('Map reload failed')
    count=len([a for a in A.get_all_level_actors() if a.get_actor_label().startswith('SM_')])
    assert count==len(manifest['assets']),(count,len(manifest['assets']))
    REPORT.write_text(json.dumps({'status':'PASS','map':MAP,'groups_reloaded':count,'meshes':imported,'gameplay':'not implemented','collision':'complex-as-simple configured; walking not tested'},indent=2))
    unreal.log('OUTPOST_UNREAL_PASS')

try:
    build()
except Exception:
    REPORT.write_text(json.dumps({'status':'FAIL','error':traceback.format_exc()},indent=2))
    raise
