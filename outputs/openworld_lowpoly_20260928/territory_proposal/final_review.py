"""Correct tutorial spawn and add readable blockout lighting, then run full review."""
import unreal,json,runpy,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem);L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
m=json.loads((WORLD/'layout.json').read_text());m['spawn']=[0,-950,1.5]
(WORLD/'layout.json').write_text(json.dumps(m,separators=(',',':')),encoding='utf-8')
for a in A.get_all_level_actors():
    if isinstance(a,unreal.PlayerStart):a.set_actor_location(unreal.Vector(0,-95000,150),False,True)
for yaw in (45,145,245):
    label='Lighting_ReviewFill_'+str(yaw)
    light=next((a for a in A.get_all_level_actors() if a.get_actor_label()==label),None)
    if light is None:light=A.spawn_actor_from_class(unreal.DirectionalLight,unreal.Vector(0,0,200000))
    light.set_actor_label(label);light.set_actor_rotation(unreal.Rotator(pitch=-35,yaw=yaw),False)
    light.light_component.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
    light.light_component.set_editor_property('intensity',3.0)
    light.light_component.set_editor_property('cast_shadows',False)
    light.light_component.set_light_color(unreal.LinearColor(1,1,1,1))
assert L.save_current_level()
for artifact in [WORLD/'layout.json',WORLD/'AshCity/Content/AshCity/Maps/L_AshCity.umap']:
    subprocess.run(['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1','-Event','MODIFIED','-Task','Ash City Unreal portfolio','-Summary','Moved central start clear of relay and added neutral fill lighting','-Artifact',str(artifact)],check=True,capture_output=True)
runpy.run_path(str(ROOT/'review_unreal.py'),run_name='__main__')
