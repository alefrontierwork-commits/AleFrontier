"""Commandlet: refresh instance groups from layout.json and move SITE_ markers to the asymmetric east positions."""
import unreal, runpy, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent; WORLD = ROOT.parent
runpy.run_path(str(WORLD / 'update_world_v2.py'), run_name='__main__')
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
m = json.loads((WORLD / 'layout.json').read_text(encoding='utf-8'))
actors = {a.get_actor_label(): a for a in A.get_all_level_actors()}
moved = []
for s in m['territory_sites']:
    a = actors['SITE_' + s['id']]
    p = a.get_actor_location()
    if abs(p.x / 100 - s['x']) > .01 or abs(p.y / 100 - s['y']) > .01:
        a.set_actor_location(unreal.Vector(s['x'] * 100, s['y'] * 100, p.z), False, True); moved.append(s['id'])
assert L.save_current_level()
(ROOT / 'apply_asym.json').write_text(json.dumps({'status': 'PASS', 'moved_sites': moved}, indent=2))
