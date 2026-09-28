import unreal,runpy,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
runpy.run_path(str(WORLD/'update_world_v2.py'),run_name='__main__')
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
cameras={
 'ReferenceOverview':([1800,-13700,11800],[0,200,100]),
 'ReferenceNorth':([5200,-2800,6600],[0,3300,100]),
 'ReferenceSouth':([4100,-10200,5300],[700,-3400,30]),
 'ReferenceWest':([-6600,-2900,2200],[-4350,-300,65]),
 'ReferenceHousing':([6600,-300,2300],[3450,2200,70]),
 'ReferenceEast':([6500,-2800,2300],[4200,-200,80]),
 'ReferenceStreet':([-3900,-800,4],[-4250,-500,22]),
}
actors={a.get_actor_label():a for a in A.get_all_level_actors()}
for name,(pos,target) in cameras.items():
    loc=unreal.Vector(*(v*100 for v in pos));tar=unreal.Vector(*(v*100 for v in target))
    a=actors.get('Camera_'+name) or A.spawn_actor_from_class(unreal.CameraActor,loc)
    a.set_actor_label('Camera_'+name);a.set_folder_path('ReviewCameras/Reference')
    a.set_actor_location(loc,False,True);a.set_actor_rotation(unreal.MathLibrary.find_look_at_rotation(loc,tar),False)
    a.camera_component.set_editor_property('field_of_view',70)
for a in A.get_all_level_actors():
    if a.get_actor_label()=='Lighting_StormMoon':
        a.light_component.set_editor_property('intensity',5.0)
        a.set_actor_rotation(unreal.Rotator(pitch=-42,yaw=-35),False)
    if a.get_actor_label()=='Lighting_ColdSky':a.light_component.set_editor_property('intensity',1.2)
assert L.save_current_level()
subprocess.run(['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1','-Event','MODIFIED','-Task','Ash City reference rebuild','-Summary','Saved lowpoly reconstruction and six reference-comparison cameras','-Artifact',str(WORLD/'AshCity/Content/AshCity/Maps/L_AshCity.umap')],check=True,capture_output=True)
source=(WORLD/'territory_proposal/review_unreal.py').read_text()
source=source.replace("WORLD/'verify_unreal.py'","ROOT/'verify_coast.py'")
source=source.replace("state['queue']=['TerritoryWest','TerritoryEast','WestGate','EastGate','WestSpire','EastArm','Tutorial']","state['queue']="+repr(list(cameras)))
source=source.replace("ROOT/'territory_proposal/runtime_walk.json'","ROOT/'reference_rebuild/runtime_walk.json'")
# The review driver substitutes these literal paths into the original walking script.
source=source.replace("territory_proposal/runtime_walk.json","reference_rebuild/runtime_walk.json")
source=source.replace("territory_proposal/engine_views/Walking.png","reference_rebuild/engine_views/Walking.png")
exec(compile(source,str(ROOT/'review_driver.py'),'exec'),{'__file__':str(ROOT/'review_driver.py'),'__name__':'__main__'})
