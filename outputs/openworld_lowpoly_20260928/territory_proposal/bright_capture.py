"""Capture-only visual refinement after collision verification; geometry unchanged."""
import unreal,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
for yaw in (45,145,245):
    label='Lighting_ReviewFill_'+str(yaw)
    light=next((a for a in A.get_all_level_actors() if a.get_actor_label()==label),None)
    if light is None:light=A.spawn_actor_from_class(unreal.DirectionalLight,unreal.Vector(0,0,200000))
    light.set_actor_label(label)
    light.set_actor_rotation(unreal.Rotator(pitch=-35,yaw=yaw),False)
    light.light_component.set_editor_property('mobility',unreal.ComponentMobility.MOVABLE)
    light.light_component.set_editor_property('intensity',3.0)
    light.light_component.set_editor_property('cast_shadows',False)
    light.light_component.set_light_color(unreal.LinearColor(1,1,1,1))
assert L.save_current_level()
source=(ROOT/'review_unreal.py').read_text(encoding='utf-8')
source=source.replace("checks();state['phase']='capture'","state.update(capture_only=True,collision_evidence='territory_collision.json');state['phase']='capture'")
start=source.index('                # Reuse the proven PIE driver;')
end=source.index('    except Exception:',start)
source=source[:start]+"                unreal.SystemLibrary.quit_editor()\n"+source[end:]
source=source.replace("p=ROOT/'engine_review.json'","p=ROOT/'capture_review.json'")
exec(compile(source,str(ROOT/'review_unreal.py'),'exec'),{'__file__':str(ROOT/'review_unreal.py'),'__name__':'__main__'})
