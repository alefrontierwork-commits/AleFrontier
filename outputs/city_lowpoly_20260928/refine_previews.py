import bpy
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(ROOT/'Downtown_LowPoly.blend'))
scene=bpy.context.scene
for obj in bpy.data.collections['Terrain'].objects:
    if obj.name.startswith('CrossStreetMark'):
        obj.location.z=.04
        obj.dimensions.z=.03
    elif obj.name.startswith('CrossStreet'):
        obj.location.z=.0125
        obj.dimensions.z=.025
    elif obj.name.startswith('Crosswalk'):
        obj.location.z=.0175
        obj.dimensions.z=.035
bpy.ops.object.select_all(action='DESELECT')
for obj in bpy.data.collections['Terrain'].objects:
    obj.select_set(True)
bpy.ops.export_scene.fbx(filepath=str(ROOT/'Meshes'/'SM_Terrain.fbx'),use_selection=True,object_types={'MESH'},axis_forward='Y',axis_up='Z',bake_anim=False,add_leaf_bones=False,use_triangles=True,mesh_smooth_type='FACE')
hero=bpy.data.objects['Camera_Overview']
hero.rotation_euler=(Vector((0,4,28))-hero.location).to_track_quat('-Z','Y').to_euler()
hero.data.ortho_scale=263
street=bpy.data.objects['Camera_Relay']
street.location=(0,-67,8)
street.rotation_euler=(Vector((0,10,18))-street.location).to_track_quat('-Z','Y').to_euler()
street.data.type='PERSP'
street.data.lens=23
scene.camera=hero
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Downtown_LowPoly.blend'))
for cam,name,w,h in [(hero,'overview',1600,1300),(bpy.data.objects['Camera_Top'],'topview',1400,1600),(street,'streetview',1600,1100)]:
    scene.camera=cam
    scene.render.resolution_x=w
    scene.render.resolution_y=h
    scene.render.filepath=str(ROOT/'Previews'/(name+'.png'))
    bpy.ops.render.render(write_still=True)
print('CITY_PREVIEWS_REFINED')
