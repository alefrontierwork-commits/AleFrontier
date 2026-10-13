"""Preserve wall collision while cutting decorative trim around door openings."""
import json
from pathlib import Path
import unreal

root = Path(__file__).resolve().parent
level = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors_api = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
assert level.load_level('/Game/TuningShop/Maps/L_TuningRun')
actors = {a.get_actor_label(): a for a in actors_api.get_all_level_actors()}
changes = []

for room in ('Dyno', 'Parts', 'Intake', 'Workshop', 'Dispatch'):
    center = actors[room + '_Floor'].get_actor_location()
    for side, prefixes in [('N', ['BackBand_']), ('S', ['FrontKick'])]:
        if room + '_Wall_' + side + '_-1' not in actors:
            continue
        for name, actor in list(actors.items()):
            if not any(name.startswith('Visual_' + room + '_' + p) for p in prefixes):
                continue
            if name.endswith(('_Left', '_Right')):
                continue
            pos = actor.get_actor_location()
            scale = actor.get_actor_scale3d()
            half_width = scale.x * 50
            segment_width = half_width - 240
            assert segment_width > 0
            for suffix, sign in [('Left', -1), ('Right', 1)]:
                piece = actors_api.spawn_actor_from_class(unreal.StaticMeshActor, pos)
                piece.set_actor_label(name + '_' + suffix)
                mesh = piece.static_mesh_component
                mesh.set_static_mesh(actor.static_mesh_component.static_mesh)
                mesh.set_material(0, actor.static_mesh_component.get_material(0))
                piece.set_actor_location(unreal.Vector(center.x + sign*(240 + segment_width/2), pos.y, pos.z), False, False)
                piece.set_actor_scale3d(unreal.Vector(segment_width/100, scale.y, scale.z))
            actors_api.destroy_actor(actor)
            changes.append(name + ': split with 480cm clearance')
        if side == 'N':
            for suffix in ('BackPillar_1', 'BackLamp_1'):
                actor = actors.get('Visual_' + room + '_' + suffix)
                if actor:
                    pos = actor.get_actor_location()
                    actor.set_actor_location(unreal.Vector(center.x-290, pos.y, pos.z), False, False)
                    changes.append(actor.get_actor_label() + ': moved beside opening')

# Keep the central Parts approach clear of purely decorative engine stock.
for name, actor in actors.items():
    if name.startswith('Visual_Clutter_Parts_'):
        pos = actor.get_actor_location()
        if abs(pos.x) < 240 and pos.y > -1900:
            actor.set_actor_location(unreal.Vector(550, pos.y, pos.z), False, False)
            changes.append(name + ': moved out of entrance')

visual_count = 0
for actor in actors_api.get_all_level_actors():
    if isinstance(actor, unreal.StaticMeshActor) and actor.get_actor_label().startswith('Visual_'):
        mesh = actor.static_mesh_component
        # Set the profile after transform edits so editor reconstruction cannot restore BlockAll.
        mesh.set_collision_profile_name('NoCollision')
        mesh.set_editor_property('can_ever_affect_navigation', False)
        actor.set_actor_enable_collision(False)
        visual_count += 1
# Follow with rebuild_doorway_nav_editor.py in a full editor; commandlets lack
# the initialized navigation octree and must not replace saved nav data.
assert level.save_current_level()
(root/'evidence/doorway_repair.json').write_text(json.dumps(dict(status='PASS', changes=changes, nonblocking_visuals=visual_count), indent=2))
