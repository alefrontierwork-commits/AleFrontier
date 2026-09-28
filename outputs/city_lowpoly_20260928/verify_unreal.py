import unreal
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert L.load_level('/Game/Downtown/Maps/L_DowntownRelay')
meshes=[a for a in A.get_all_level_actors() if a.get_actor_label().startswith('SM_')]
assert len(meshes)==6,len(meshes)
for actor in meshes:
    comp=actor.get_component_by_class(unreal.StaticMeshComponent)
    assert comp.static_mesh
    assert all(comp.get_material(i) for i in range(comp.get_num_materials()))
terrain=next(a for a in meshes if a.get_actor_label()=='SM_Terrain')
origin,ext=terrain.get_actor_bounds(False)
assert abs(ext.x*2-12400)<1 and abs(ext.y*2-14400)<1
result={'status':'PASS','map':'/Game/Downtown/Maps/L_DowntownRelay','environment_groups':len(meshes),'terrain_cm':[ext.x*2,ext.y*2],'materials':'all slots assigned','gameplay':'not implemented'}
(ROOT/'evidence'/'unreal_reload.json').write_text(json.dumps(result,indent=2))
unreal.log('CITY_MAP_RELOAD_PASS')
