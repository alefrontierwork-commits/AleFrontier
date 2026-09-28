import unreal
from pathlib import Path
ROOT=Path(__file__).resolve().parent
task=unreal.AssetImportTask()
for key,value in {'filename':str(ROOT/'Meshes'/'SM_Towers.fbx'),'destination_path':'/Game/RuinedDowntown/Meshes','destination_name':'SM_Towers','automated':True,'save':True,'replace_existing':True}.items():
    task.set_editor_property(key,value)
opts=unreal.FbxImportUI()
for key,value in {'import_mesh':True,'import_as_skeletal':False,'import_materials':False,'import_textures':False,'automated_import_should_detect_type':False,'mesh_type_to_import':unreal.FBXImportType.FBXIT_STATIC_MESH}.items():
    opts.set_editor_property(key,value)
data=opts.get_editor_property('static_mesh_import_data')
data.set_editor_property('combine_meshes',True)
data.set_editor_property('auto_generate_collision',False)
data.set_editor_property('generate_lightmap_u_vs',False)
task.set_editor_property('options',opts)
unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])
mesh=unreal.EditorAssetLibrary.load_asset('/Game/RuinedDowntown/Meshes/SM_Towers')
for i,slot in enumerate(mesh.get_editor_property('static_materials')):
    name=str(slot.get_editor_property('imported_material_slot_name'))
    mat=unreal.EditorAssetLibrary.load_asset('/Game/RuinedDowntown/Materials/M_'+name)
    assert mat,name
    mesh.set_material(i,mat)
mesh.get_editor_property('body_setup').set_editor_property('collision_trace_flag',unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
unreal.EditorAssetLibrary.save_loaded_asset(mesh)
exec(compile((ROOT/'verify_unreal.py').read_text(),str(ROOT/'verify_unreal.py'),'exec'))
