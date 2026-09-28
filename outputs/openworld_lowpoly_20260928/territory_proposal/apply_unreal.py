import unreal,runpy,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
runpy.run_path(str(WORLD/'update_world_v2.py'),run_name='__main__')
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
m=json.loads((WORLD/'layout.json').read_text())
actors={a.get_actor_label():a for a in A.get_all_level_actors()}
for s in m['territory_sites']:
    label='SITE_'+s['id'];a=actors.get(label)
    if a is None:a=A.spawn_actor_from_class(unreal.TargetPoint,unreal.Vector(s['x']*100,s['y']*100,100))
    a.set_actor_label(label);a.set_folder_path('Territory/Sites')
    a.set_editor_property('tags',[unreal.Name('AshCityTerritory'),unreal.Name(s['id']),unreal.Name(s['faction']),unreal.Name('HighwayGate' if s['highway_gate'] else 'MajorSite')])
for a in A.get_all_level_actors():
    if a.get_actor_label()=='Lighting_StormMoon':
        a.light_component.set_editor_property('intensity',5.0)
        a.light_component.set_light_color(unreal.LinearColor(1,.96,.88,1))
        a.set_actor_rotation(unreal.Rotator(pitch=-48,yaw=-35),False)
    if a.get_actor_label()=='Lighting_ColdSky':a.light_component.set_editor_property('intensity',1.2)
    if a.get_actor_label()=='Lighting_GorgeMist':a.get_component_by_class(unreal.ExponentialHeightFogComponent).set_editor_property('fog_density',.0004)
cameras={
 'TerritoryWest':([-2900,-2200,1350],[-3950,-200,30]),
 'TerritoryEast':([3000,-2300,1350],[4000,-200,30]),
 'WestGate':([-2020,510,3],[-2100,715,20]),
 'EastGate':([2170,500,3],[2100,710,22]),
 'WestSpire':([-4160,790,3],[-4300,1020,48]),
 'EastArm':([4300,780,3],[4200,1030,48]),
 'Tutorial':([180,-1060,70],[70,-900,0]),
}
for name,(pos,target) in cameras.items():
    label='Camera_'+name;a=actors.get(label)
    loc=unreal.Vector(*(v*100 for v in pos));tar=unreal.Vector(*(v*100 for v in target))
    if a is None:a=A.spawn_actor_from_class(unreal.CameraActor,loc)
    a.set_actor_label(label);a.set_folder_path('ReviewCameras/Territory')
    a.set_actor_location(loc,False,True);a.set_actor_rotation(unreal.MathLibrary.find_look_at_rotation(loc,tar),False)
    a.camera_component.set_editor_property('field_of_view',70)
assert L.save_current_level()
out=ROOT/'engine_apply.json';out.write_text(json.dumps(dict(status='PASS',sites=20,cameras=list(cameras),scope=m['implementation_scope']),indent=2))
for artifact in [WORLD/'AshCity/Content/AshCity/Maps/L_AshCity.umap',out]:
    subprocess.run(['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1','-Event','MODIFIED','-Task','Ash City Unreal portfolio','-Summary','Saved territory blockout and review cameras','-Artifact',str(artifact)],check=True,capture_output=True)
unreal.log('TERRITORY_APPLY_PASS')
