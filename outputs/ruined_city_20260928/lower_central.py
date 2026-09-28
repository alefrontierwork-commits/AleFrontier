import bpy
import json
import random
import math
import shutil
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'Ruined_Downtown.blend'
backup=ROOT/'Backups'/'Ruined_Downtown_before_central_collapse.blend'
backup.parent.mkdir(exist_ok=True)
if not backup.exists():
    shutil.copy2(SOURCE,backup)
bpy.ops.wm.open_mainfile(filepath=str(SOURCE))
scene=bpy.context.scene
materials={m.name:m for m in bpy.data.materials}
groups={c.name:c for c in bpy.data.collections}
current='Towers'
def finish(obj,name,mat):
    obj.name=name
    obj.data.materials.append(materials[mat])
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    groups[current].objects.link(obj)
    return obj
source=(ROOT/'build_ruined.py').read_text(encoding='utf-8')
exec(compile(source[source.index('\ndef box('):source.index('\ndef tower(')],'ruin_geometry_helpers','exec'))
targets=[('Tower_04',-28,-7,17,25),('Tower_05',-49,-9,16,24),('Tower_06',28,-7,17,25),('Tower_07',49,-8,16,25),('Tower_14',-49,15,16,15),('Tower_15',49,16,16,15)]
names=[t[0] for t in targets]
for obj in list(groups['Towers'].objects):
    if any(obj.name.startswith(n+'_') for n in names):
        bpy.data.objects.remove(obj,do_unlink=True)
for args in targets:
    collapsed_tower(*args)
bpy.context.view_layer.update()
max_heights={}
for name in names:
    objects=[o for o in groups['Towers'].objects if o.name.startswith(name+'_')]
    max_heights[name]=max((o.matrix_world@Vector(v)).z for o in objects for v in o.bound_box)
assert all(h<2.2 for h in max_heights.values()),max_heights

bpy.ops.object.select_all(action='DESELECT')
for obj in groups['Towers'].objects:
    obj.select_set(True)
bpy.ops.export_scene.fbx(filepath=str(ROOT/'Meshes'/'SM_Towers.fbx'),use_selection=True,object_types={'MESH'},axis_forward='Y',axis_up='Z',bake_anim=False,add_leaf_bones=False,use_triangles=True,mesh_smooth_type='FACE')
bpy.context.preferences.filepaths.save_version=0
scene.camera=bpy.data.objects['Camera_Overview']
bpy.ops.wm.save_as_mainfile(filepath=str(SOURCE))
meshes=[o for o in scene.objects if o.type=='MESH']
triangles=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in meshes)
manifest=json.loads((ROOT/'scene_manifest.json').read_text())
manifest['objects']=len(meshes)
manifest['triangles']=triangles
for item in manifest['assets']:
    if item['name']=='SM_Towers':
        item['objects']=len(groups['Towers'].objects)
(ROOT/'scene_manifest.json').write_text(json.dumps(manifest,indent=2))
layout=json.loads((ROOT/'evidence'/'city_layout.json').read_text())
for item in layout['towers']:
    if item['name'] in names:
        item['height_m']=max_heights[item['name']]
        item['fully_collapsed']=True
(ROOT/'evidence'/'city_layout.json').write_text(json.dumps(layout,indent=2))
report={'status':'PASS','collapsed_towers':max_heights,'mesh_objects':len(meshes),'triangles':triangles,'scope':'central six towers below 2.2m; perimeter towers and closure geometry unchanged'}
(ROOT/'evidence'/'central_collapse.json').write_text(json.dumps(report,indent=2))
for camera,name,w,h in [('Camera_Overview','overview',1600,1300),('Camera_Top','topview',1400,1600),('Camera_Relay','streetview',1600,1100)]:
    scene.camera=bpy.data.objects[camera]
    scene.render.resolution_x=w
    scene.render.resolution_y=h
    scene.render.filepath=str(ROOT/'Previews'/(name+'.png'))
    bpy.ops.render.render(write_still=True)
print('CENTRAL_COLLAPSE_PASS',max_heights)
