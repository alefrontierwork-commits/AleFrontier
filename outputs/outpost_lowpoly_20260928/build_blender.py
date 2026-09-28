import bpy
import math
import random
import json
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
for folder in ('Meshes', 'Previews', 'evidence'):
    (ROOT / folder).mkdir(exist_ok=True)
random.seed(24)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
scene = bpy.context.scene
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1.0
palette = {
    'Bedrock': (0.105, .145, .16), 'Earth': (.29, .32, .29),
    'Road': (.18, .22, .23), 'Rock': (.40, .31, .23),
    'RockLight': (.53, .43, .31), 'Concrete': (.46, .53, .50),
    'DarkMetal': (.065, .105, .125), 'Teal': (.075, .28, .29),
    'Orange': (.95, .29, .055), 'White': (.79, .82, .70),
    'Cyan': (.035, .72, .88), 'Sand': (.40, .39, .28)
}
materials = {}
for name, color in palette.items():
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (*color, 1)
    bsdf.inputs['Roughness'].default_value = .78
    if name == 'Cyan':
        bsdf.inputs['Emission Color'].default_value = (*color, 1)
        bsdf.inputs['Emission Strength'].default_value = 1.8
    materials[name] = mat

groups = {}
current = 'Terrain'
def finish(obj, name, mat):
    obj.name = name
    obj.data.materials.append(materials[mat])
    if current not in groups:
        col = bpy.data.collections.new(current)
        scene.collection.children.link(col)
        groups[current] = col
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    groups[current].objects.link(obj)
    return obj

def box(name, loc, size, mat, rz=0, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.dimensions = size
    obj.rotation_euler.z = math.radians(rz)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = obj.modifiers.new('Edge facets', 'BEVEL')
        mod.width = bevel
        mod.segments = 1
        bpy.ops.object.modifier_apply(modifier=mod.name)
    return finish(obj, name, mat)

def cylinder(name, loc, radius, depth, mat, vertices=8):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    return finish(bpy.context.object, name, mat)

def rock(name, loc, size):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=loc)
    obj = bpy.context.object
    for v in obj.data.vertices:
        v.co *= random.uniform(.8, 1.18)
    obj.scale = size
    obj.rotation_euler.z = random.random() * math.tau
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(obj, name, random.choice(['Rock', 'Rock', 'RockLight']))

def label(text, loc, size=1.1, mat='White', rz=0):
    bpy.ops.object.text_add(location=loc)
    obj = bpy.context.object
    obj.data.body = text
    obj.data.align_x = 'CENTER'
    obj.data.size = size
    obj.rotation_euler.z = math.radians(rz)
    bpy.ops.object.convert(target='MESH')
    return finish(bpy.context.object, 'Mark_' + text.replace(' ', '_'), mat)

def cover(name, x, y, yaw=0, high=False):
    height = 1.7 if high else 1.05
    box(name, (x, y, height/2), (3.6, .95, height), 'Concrete', yaw, .13)
    box(name+'_Stripe', (x, y, height+.015), (2.9, .65, .035), 'Teal', yaw)

# Original design: X east, Y north, Z up. All dimensions in meters.
box('Foundation', (0, 0, -2), (76, 98, 3.5), 'Bedrock', bevel=2)
box('Ground', (0, 0, -.35), (73, 95, .7), 'Earth', bevel=1)
box('EntryRoad', (0, -31, .025), (10, 34, .05), 'Road')
box('Courtyard', (0, 2, .028), (43, 43, .056), 'Road', bevel=1)
box('WestExitRoad', (-27, 13, .03), (22, 9, .06), 'Road')
box('NorthApproach', (5, 33, .03), (8, 26, .06), 'Sand')
box('EastApproach', (28, 7, .03), (18, 7, .06), 'Sand')
for y in range(-44, -17, 5):
    box('EntryCenterline', (0, y, .062), (.14, 2, .025), 'White')
for x in range(-33, -17, 4):
    box('ExitCenterline', (x, 13, .075), (1.8, .14, .025), 'Orange')

current = 'Cliffs'
for side in (-1, 1):
    for i, y in enumerate(range(-44, -16, 6)):
        rock(f'Canyon_{side}_{i}', (side*(9+random.uniform(0,2)), y, 2.3), (4.5, 5, random.uniform(4,7)))
    for i, y in enumerate(range(-12, 43, 7)):
        if side == -1 and 6 < y < 21:
            continue
        if side == 1 and 0 < y < 15:
            continue
        rock(f'Edge_{side}_{i}', (side*32, y, 2.5), (5, 5.5, random.uniform(4,8)))
for i, x in enumerate(range(-27, 32, 7)):
    if -1 < x < 12:
        continue
    rock(f'NorthCliff_{i}', (x, 42, 3), (5.5, 5, random.uniform(5,9)))
for i, (x,y) in enumerate([(-17,-15),(17,-13),(-21,1),(24,22),(-20,30)]):
    rock(f'Boulder_{i}', (x,y,1.1), (2.6,2.1,2.3))

current = 'Relay'
cylinder('RelayBase', (0, 2, .13), 5.2, .26, 'Concrete', 12)
cylinder('RelayPlinth', (0, 2, .40), 2, .55, 'DarkMetal')
cylinder('RelayLower', (0, 2, 1.25), 1.2, 1.3, 'Teal')
cylinder('RelayCore', (0, 2, 2.8), .62, 2.3, 'Cyan')
cylinder('RelayCap', (0, 2, 4.1), 1.1, .35, 'DarkMetal')
for angle in (45,135,225,315):
    a = math.radians(angle)
    box('RelayFin', (math.cos(a)*1, 2+math.sin(a)*1, 2.45), (.28,.28,3.3), 'DarkMetal', angle)
box('Console', (0, -1, .8), (1.8,.7,1.5), 'Teal', bevel=.1)
box('ConsoleScreen', (0,-1,1.57), (1.25,.48,.05), 'Cyan')
for a in range(0,360,30):
    theta=math.radians(a)
    box('ZoneEdge', (math.cos(theta)*6.2, 2+math.sin(theta)*6.2, .065), (1.6,.13,.035), 'Cyan', a+90)
label('RELAY / 04', (0, -5, .09), .8)

current = 'Cover'
for i,(x,y,r,h) in enumerate([(-6,-9,-15,False),(7,-7,20,False),(-8,7,20,False),(7,10,-20,False),(-4,16,0,False),(11,0,90,True),(-13,-1,90,True),(13,-16,-20,True),(-15,20,0,False),(15,20,0,False)]):
    cover(f'Cover_{i:02}',x,y,r,h)
for i,(x,y,r) in enumerate([(-15,-9,0),(16,14,90),(-10,27,0)]):
    box(f'Cargo_{i}',(x,y,1.35),(4.5,2.3,2.7),'Teal',r,.12)
    for d in (-1.4,0,1.4):
        dx,dy=d*math.cos(math.radians(r)),d*math.sin(math.radians(r))
        box(f'Cargo_{i}_Rib',(x+dx,y+dy,2.73),(.1,2.35,.08),'DarkMetal',r)

current = 'Buildings'
for name,x,y,w,d,h in [('Control',-18,27,9,8,5),('Generator',23,-5,7,9,4),('NorthDepot',19,32,9,7,4.5)]:
    box(name+'_Body',(x,y,h/2),(w,d,h),'Concrete',bevel=.18)
    box(name+'_Roof',(x,y,h+.12),(w+.6,d+.6,.3),'Teal')
    box(name+'_Door',(x,y-d/2-.035,1.4),(1.7,.07,2.8),'DarkMetal')
    for dx in (-w*.28,w*.28):
        box(name+'_Window',(x+dx,y-d/2-.06,3),(1.4,.10,.7),'Cyan')
    box(name+'_RoofVent',(x+1,y,h+.65),(2,2,1),'DarkMetal',bevel=.1)
for y in (-9,-5,-1):
    cylinder('GeneratorTank',(28,y,1.5),1.1,3,'DarkMetal',10)
for x,y in [(-22,-16),(22,21),(-17,18),(11,29)]:
    cylinder('LightMast',(x,y,3.6),.11,7.2,'DarkMetal')
    box('LightHead',(x,y,7.2),(1.4,.7,.22),'Orange')
    box('LightPanel',(x,y,7.08),(1.1,.5,.025),'Cyan')

current = 'Gate'
for y in (7.5,18.5):
    box('GatePillar',(-29,y,3.5),(1.4,1.6,7),'Concrete',bevel=.15)
    box('GatePillarAccent',(-28.27,y,3.7),(.08,.7,4.7),'Orange')
box('GateHeader',(-29,13,6.7),(1.8,12.5,1.1),'DarkMetal',bevel=.12)
# Open passage intentionally has no gate leaf until gameplay is implemented.
for y in (9.4,13,16.6):
    box('GateSignal',(-27.99,y,6.65),(.08,1.5,.25),'Cyan')
label('EXIT',(-32,13,.10),1.3,rz=-90)
label('ENTRY',(0,-42,.1),1.5)
label('NORTH / A',(5,34,.08),.8)
label('EAST / B',(29,7,.08),.8,rz=90)

current = 'Details'
for x,y in [(-5,-29),(5,-22),(-12,11),(11,24)]:
    for j in range(2):
        cylinder('SupplyDrum',(x+j*.75,y,.5),.31,1,'Orange',8)
for i in range(28):
    x,y=random.uniform(-29,29),random.uniform(-42,40)
    if abs(x)<18 and y<24:
        continue
    rock('LooseRock_'+str(i),(x,y,.15),(.5,.65,.45))

assets=[]
for group,col in groups.items():
    bpy.ops.object.select_all(action='DESELECT')
    for obj in col.objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active=list(col.objects)[0]
    path=ROOT/'Meshes'/('SM_'+group+'.fbx')
    bpy.ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'MESH'},axis_forward='Y',axis_up='Z',bake_anim=False,add_leaf_bones=False,use_triangles=True)
    assets.append({'name':'SM_'+group,'file':path.name,'objects':len(col.objects)})

world=bpy.data.worlds.new('OutpostWorld')
scene.world=world
world.use_nodes=True
world.node_tree.nodes['Background'].inputs[0].default_value=(.17,.22,.29,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.45
bpy.ops.object.light_add(type='AREA',location=(10,-30,65))
bpy.context.object.data.energy=75000
bpy.context.object.data.shape='DISK'
bpy.context.object.data.size=45
bpy.ops.object.light_add(type='SUN',location=(20,-30,50))
bpy.context.object.rotation_euler=(math.radians(25),math.radians(-25),math.radians(-30))
bpy.context.object.data.energy=2.2
bpy.context.object.data.angle=math.radians(12)

def camera(name,loc,target,ortho):
    bpy.ops.object.camera_add(location=loc)
    cam=bpy.context.object
    cam.name=name
    cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.type='ORTHO'
    cam.data.ortho_scale=ortho
    cam.data.clip_end=1000
    return cam

hero=camera('Camera_Overview',(85,-112,113),(0,0,0),132)
top=camera('Camera_Top',(0,0,130),(0,0,0),108)
detail=camera('Camera_Relay',(27,-37,26),(0,3,1.5),51)
scene.render.engine='CYCLES'
scene.cycles.samples=24
scene.cycles.use_denoising=True
scene.render.threads_mode='FIXED'
scene.render.threads=12
scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.camera=hero
scene.render.resolution_x=1600
scene.render.resolution_y=1300
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Outpost_LowPoly.blend'))
mesh_objects=[o for o in scene.objects if o.type=='MESH']
triangles=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in mesh_objects)
manifest={'units':'meters','palette':palette,'assets':assets,'objects':len(mesh_objects),'triangles':triangles,'bounds_m':[76,98], 'status':'geometry-only; gameplay not implemented'}
(ROOT/'scene_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
for cam,name,width,height in [(hero,'overview',1600,1300),(top,'topview',1400,1600),(detail,'relay',1600,1000)]:
    scene.camera=cam
    scene.render.resolution_x=width
    scene.render.resolution_y=height
    scene.render.filepath=str(ROOT/'Previews'/(name+'.png'))
    bpy.ops.render.render(write_still=True)
assert triangles<100000,triangles
assert all((ROOT/'Meshes'/a['file']).stat().st_size>1000 for a in assets)
(ROOT/'evidence'/'blender_build.json').write_text(json.dumps({'status':'PASS','mesh_objects':len(mesh_objects),'triangles':triangles,'fbx_groups':len(assets),'renders':3},indent=2),encoding='utf-8')
print('OUTPOST_BUILD_PASS',triangles,len(mesh_objects))
