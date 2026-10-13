import json
from pathlib import Path
import unreal

root = Path(__file__).resolve().parent
unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).load_level('/Game/TuningShop/Maps/L_TuningRun')
rows = []
for actor in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
    if not isinstance(actor, unreal.StaticMeshActor):
        continue
    center, extent = actor.get_actor_bounds(False)
    if abs(center.x) - extent.x < 220 and any(abs(center.y-y)-extent.y < 180 for y in [1600, -1600]):
        c = actor.static_mesh_component
        rows.append(dict(label=actor.get_actor_label(), name=actor.get_name(),
                         center=[center.x,center.y,center.z], extent=[extent.x,extent.y,extent.z],
                         collision=str(c.get_collision_enabled()),
                         nav=c.get_editor_property('can_ever_affect_navigation')))
(root/'evidence/doorway_geometry_before.json').write_text(json.dumps(rows, indent=2))
