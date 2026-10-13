import unreal, json
from pathlib import Path

root = Path(__file__).resolve().parent
actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
assert level.load_level('/Game/TuningShop/Maps/L_ZeroIntel')
before = sum(a.actor_has_tag('IntelGuardSpawn') for a in actors.get_all_level_actors())
for actor in list(actors.get_all_level_actors()):
    if actor.get_actor_label().startswith('IntelDress_ExtraGuard_'):
        actors.destroy_actor(actor)
# Two original guards remain: junction (4400,-250), information 2 (5350,300).
positions = [(3520,-270),(3650,300),(4400,300),
             (6080,220),(5500,-350),(5800,400),(6100,-150),
             (5300,1250),(5900,1450),(5400,1850),
             (1250,200),(1800,220),(2050,-350)]
for i,(x,y) in enumerate(positions):
    actor = actors.spawn_actor_from_class(unreal.StaticMeshActor, unreal.Vector(x,y,0))
    actor.set_actor_label('IntelDress_ExtraGuard_'+str(i))
    actor.set_editor_property('tags',[unreal.Name('IntelGuardSpawn')])
    actor.set_actor_hidden_in_game(True)
    actor.set_actor_enable_collision(False)
guards = [a for a in actors.get_all_level_actors() if a.actor_has_tag('IntelGuardSpawn')]
support = [a for a in guards if a.get_actor_location().y > 800]
bosses = [a for a in actors.get_all_level_actors() if a.actor_has_tag('IntelBossSpawn')]
info1 = [a for a in guards if 800 < a.get_actor_location().x < 2400]
assert len(guards)==15 and len(support)==3 and len(info1)==3 and len(bosses)==1
assert level.save_current_level()
(root/'evidence/intel_15guards.json').write_text(json.dumps({
    'status':'PASS','before':before,'ordinary':len(guards),'support':len(support),
    'info1':len(info1),'bosses':len(bosses),'positions':[[a.get_actor_location().x,a.get_actor_location().y] for a in guards]
},indent=2),encoding='utf-8')
unreal.SystemLibrary.quit_editor()
