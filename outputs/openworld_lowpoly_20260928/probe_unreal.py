import unreal, json, traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parent
out={}
for cls, names in [(unreal.Actor,['add_component_by_class','add_instance_component']),
                   (unreal.LevelEditorSubsystem,['editor_play_simulate','editor_request_begin_play','get_current_level']),
                   (unreal.SubobjectDataSubsystem,['add_new_subobject','k2_gather_subobject_data_for_instance']),
                   (unreal.SystemLibrary,['capsule_trace_single','line_trace_single']),
                   (unreal.AutomationLibrary,['take_high_res_screenshot'])]:
    for name in names:
        out[cls.__name__+'.'+name]=getattr(getattr(cls,name,None),'__doc__',None)
try:
    L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    L.new_level('/Game/AshCity/Maps/L_Probe')
    actor=A.spawn_actor_from_class(unreal.Actor,unreal.Vector())
    sub=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    handles=sub.k2_gather_subobject_data_for_instance(actor)
    out['handles']=len(handles)
    handle,reason=sub.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=handles[0],new_class=unreal.HierarchicalInstancedStaticMeshComponent))
    data=unreal.SubobjectDataBlueprintFunctionLibrary.get_data(handle)
    comp=unreal.SubobjectDataBlueprintFunctionLibrary.get_object(data)
    out['component']=str(comp)
    comp.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'))
    comp.add_instance(unreal.Transform(location=unreal.Vector(0,0,0)))
    L.save_current_level()
    L.load_level('/Game/AshCity/Maps/L_Probe')
    out['reloaded_instances']=[c.get_instance_count() for a in A.get_all_level_actors() for c in a.get_components_by_class(unreal.HierarchicalInstancedStaticMeshComponent)]
    char=unreal.load_class(None,'/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter.BP_ThirdPersonCharacter_C')
    out['character_class']=str(char)
    out['character_components']=[str(c) for c in unreal.get_default_object(char).get_components_by_class(unreal.ActorComponent)]
except Exception:
    out['error']=traceback.format_exc()
(ROOT/'evidence/probe.json').write_text(json.dumps(out,indent=2))
