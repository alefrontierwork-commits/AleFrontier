import unreal
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/'scene_manifest.json').read_text())
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert L.load_level('/Game/RuinedDowntown/Maps/L_RuinedRelay')
actors=[a for a in A.get_all_level_actors() if a.get_actor_label().startswith('SM_')]
assert {a.get_actor_label() for a in actors}=={i['name'] for i in manifest['assets']}
for actor in actors:
    comp=actor.get_component_by_class(unreal.StaticMeshComponent)
    assert comp.static_mesh
    assert all(comp.get_material(i) for i in range(comp.get_num_materials()))
    assert comp.static_mesh.get_editor_property('body_setup').get_editor_property('collision_trace_flag')==unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE
    assert str(comp.get_collision_profile_name())=='BlockAll'
report={'status':'PASS','groups':len(actors),'materials':'all assigned','collision':'all meshes complex-as-simple with BlockAll','scope':'saved mesh/map checks; no controller, jumping or navigation test'}
(ROOT/'evidence'/'unreal_reload.json').write_text(json.dumps(report,indent=2))
unreal.log('RUIN_UNREAL_RELOAD_PASS')
