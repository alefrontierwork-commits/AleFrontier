"""v2: refresh generated groups from layout.json (faction layout) and remove groups no longer in the manifest."""
import unreal,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
m=json.loads((ROOT/'layout.json').read_text())
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
S=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
assert L.load_level('/Game/AshCity/Maps/L_AshCity')
AT=unreal.AssetToolsHelpers.get_asset_tools();E=unreal.EditorAssetLibrary
created=[]
for name,rgb in m['palette'].items():                      # 새 팔레트 색은 기존 빌드와 같은 방식으로 머티리얼 생성
    if E.does_asset_exist('/Game/AshCity/Materials/M_'+name):continue
    mat=AT.create_asset('M_'+name,'/Game/AshCity/Materials',unreal.Material,unreal.MaterialFactoryNew())
    ed=unreal.MaterialEditingLibrary
    c=ed.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector,-400,0);c.set_editor_property('constant',unreal.LinearColor(*rgb,1))
    ed.connect_material_property(c,'',unreal.MaterialProperty.MP_BASE_COLOR)
    r=ed.create_material_expression(mat,unreal.MaterialExpressionConstant,-400,140);r.set_editor_property('r',.6 if name.startswith('Bio') else .85)
    ed.connect_material_property(r,'',unreal.MaterialProperty.MP_ROUGHNESS)
    e=ed.create_material_expression(mat,unreal.MaterialExpressionConstant3Vector,-400,280)
    f=.9 if name in ('BioGlow','CyberCyan') else .055                # 발광: 생체 발광·기계 표시등
    e.set_editor_property('constant',unreal.LinearColor(*(v*f for v in rgb),1))
    ed.connect_material_property(e,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    ed.recompile_material(mat);assert E.save_loaded_asset(mat);created.append(name)
actors={a.get_actor_label():a for a in A.get_all_level_actors()}
wanted={'WORLD_'+g['region']+'_'+g['shape']+'_'+g['material'] for g in m['groups']}
removed=[]
for label,a in list(actors.items()):
    if label.startswith('WORLD_') and label not in wanted:   # v1에만 있던 묶음은 삭제
        assert any(str(t)=='AshCity' for t in a.tags)
        A.destroy_actor(a);removed.append(label)
for g in m['groups']:
    label='WORLD_'+g['region']+'_'+g['shape']+'_'+g['material']
    a=actors.get(label)
    if a is None:
        a=A.spawn_actor_from_class(unreal.Actor,unreal.Vector())
        a.set_actor_label(label);a.set_folder_path('World/'+g['region'])
        a.set_editor_property('tags',[unreal.Name('AshCity'),unreal.Name(g['region'])])
        h=S.k2_gather_subobject_data_for_instance(a)[0]
        handle,reason=S.add_new_subobject(unreal.AddNewSubobjectParams(parent_handle=h,new_class=unreal.HierarchicalInstancedStaticMeshComponent))
        c=unreal.SubobjectDataBlueprintFunctionLibrary.get_associated_object(unreal.SubobjectDataBlueprintFunctionLibrary.get_data(handle))
        c.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/'+g['shape']))
        c.set_material(0,unreal.load_asset('/Game/AshCity/Materials/M_'+g['material']))
        c.set_editor_property('mobility',unreal.ComponentMobility.STATIC)
        c.set_collision_profile_name('BlockAll')
    else:
        assert any(str(t)=='AshCity' for t in a.tags)
        c=a.get_component_by_class(unreal.HierarchicalInstancedStaticMeshComponent)
        c.clear_instances()
    transforms=[]
    for x,y,z,sx,sy,sz,yaw,pitch,roll in g['instances']:
        transforms.append(unreal.Transform(location=unreal.Vector(x*100,y*100,z*100),
            rotation=unreal.Rotator(pitch=pitch,yaw=yaw,roll=roll),scale=unreal.Vector(sx,sy,sz)))
    c.add_instances(transforms,False,False)
for a in A.get_all_level_actors():
    if isinstance(a,unreal.PlayerStart):a.set_actor_location(unreal.Vector(*(v*100 for v in m['spawn'])),False,True)
    if a.get_actor_label()=='Lighting_StormMoon':a.light_component.set_editor_property('intensity',1.4)
    if a.get_actor_label()=='Lighting_ColdSky':a.light_component.set_editor_property('intensity',.4)
assert L.save_current_level()
path=ROOT/'evidence/update.json'
path.write_text(json.dumps({'status':'PASS','groups':len(m['groups']),'instances':sum(len(g['instances']) for g in m['groups']),'removed_groups':removed,'created_materials':created,
    'changes':'v2 faction layout: balanced east/west identity, standoff line, contested highway ramps, minor-faction camps, landmarks'},indent=2))
subprocess.run(['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1',
    '-Event','MODIFIED','-Task','Seamless lowpoly world','-Summary','Updated generated world groups and lighting',
    '-Artifact','/Game/AshCity/Maps/L_AshCity'],check=False,capture_output=True)
