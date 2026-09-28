from pathlib import Path

# Reuse the original authored modeling helpers, never employer assets.
base = (Path(__file__).resolve().parent.parent / 'outpost_lowpoly_20260928' / 'build_blender.py').read_text(encoding='utf-8')
exec(compile(base.split('# Original design:')[0], 'outpost_helpers', 'exec'))

for name, color in {
    'Glass': (.075,.18,.24), 'GlassLight': (.16,.32,.38),
    'Facade': (.49,.54,.57), 'Ivory': (.66,.66,.60),
    'Paving': (.40,.44,.45), 'Asphalt': (.085,.105,.12),
    'WindowWarm': (.83,.62,.29), 'Green': (.12,.28,.21),
    'CarBlue': (.13,.27,.40), 'Taxi': (.87,.56,.12)
}.items():
    palette[name] = color
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color,1)
    mat.use_nodes = True
    bsdf=mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value=(*color,1)
    bsdf.inputs['Roughness'].default_value=.6
    materials[name]=mat

current='Terrain'
box('CityFoundation',(0,0,-2),(124,144,3.6),'Bedrock',bevel=1)
box('StreetSurface',(0,0,-.12),(122,142,.24),'Asphalt')
for side in (-1,1):
    box('BlockSidewalk',(side*36,0,.1),(36,140,.2),'Paving')
box('RelayIsland',(0,5,.12),(20,22,.24),'Paving',bevel=.3)
for y in (-31,34):
    box('CrossStreet',(0,y,.0125),(121,15,.025),'Asphalt')
for y in range(-65,69,6):
    if -10<y<20 or abs(y+31)<11 or abs(y-34)<11:
        continue
    for x in (-1,1):
        box('Centerline',(x*.16,y,.035),(.12,3,.04),'White')
for y in (-43,-20,23,45):
    for x in range(-8,9,2):
        box('Crosswalk',(x,y,.0175),(1.1,3,.035),'White')
for x in (-13,13):
    for y in range(-8,20,5):
        box('IslandLaneMark',(x,y,.04),(.12,2,.045),'White')
for x in range(-56,57,6):
    if abs(x)>18:
        for y in (-31,34):
            box('CrossStreetMark',(x,y,.04),(2.7,.13,.03),'White')

current='Towers'
tower_info=[]
def tower(name,x,y,w,d,h,style):
    body=['Glass','Facade','Ivory'][style%3]
    frame=['Facade','DarkMetal','Concrete'][style%3]
    box(name+'_Podium',(x,y,2.5),(w+1,d+1,5),'Concrete',bevel=.12)
    box(name+'_LobbyGlass',(x,y-d/2-.52,2.4),(w-.8,.07,3.5),'Glass')
    box(name+'_Main',(x,y,h/2+4),(w,d,h),body,bevel=.08)
    floor_count=int(h/3.6)
    for floor in range(1,floor_count):
        z=4+floor*3.6
        if style%3==0:
            box(name+'_FloorBand',(x,y,z),(w+.13,d+.13,.22),frame)
        else:
            box(name+'_FrontWindow',(x,y-d/2-.055,z),(w-1.3,.09,1.8),'GlassLight')
            box(name+'_BackWindow',(x,y+d/2+.055,z),(w-1.3,.09,1.8),'Glass')
            box(name+'_SideWindow',(x+w/2+.055,y,z),(.09,d-1.3,1.8),'Glass')
            box(name+'_SideWindow',(x-w/2-.055,y,z),(.09,d-1.3,1.8),'GlassLight')
    for dx in (-w/2,w/2):
        for dy in (-d/2,d/2):
            box(name+'_Corner',(x+dx,y+dy,4+h/2),(.32,.32,h+.3),frame)
    if style%3==0:
        for fraction in (-.25,0,.25):
            for side in (-1,1):
                box(name+'_Mullion',(x+w*fraction,y+side*(d/2+.07),4+h/2),(.16,.14,h),frame)
    box(name+'_Crown',(x,y,h+4.2),(w+.6,d+.6,.55),frame)
    box(name+'_Mechanical',(x+1,y+1,h+5.4),(w*.45,d*.45,2.4),'DarkMetal')
    for off in (-1,1):
        cylinder(name+'_AC',(x+off*2,y,h+6.8),.8,.5,'Facade')
    if h>55:
        cylinder(name+'_Antenna',(x,y,h+10),.09,8,'DarkMetal')
    tower_info.append({'name':name,'x':x,'y':y,'height_m':h+4})

# Layered skyline: low foreground buildings keep the central playable space legible.
for i,(x,y,w,d,h) in enumerate([
    (-28,-55,17,20,24),(-49,-54,16,22,36),(28,-55,17,20,19),(49,-54,16,22,32),
    (-28,-7,17,25,43),(-49,-9,16,24,66),(28,-7,17,25,39),(49,-8,16,25,57),
    (-28,56,17,23,70),(-49,55,16,25,83),(28,56,17,23,62),(49,55,16,25,77),
    (-9,60,13,18,51),(9,60,13,18,85),
    (-49,15,16,15,49),(49,16,16,15,47)
]):
    tower('Tower_%02d'%i,x,y,w,d,h,i)

current='Relay'
cylinder('RelayPlaza',(0,5,.28),7.5,.3,'Concrete',12)
cylinder('RelayBase',(0,5,.65),2.0,.7,'DarkMetal')
cylinder('RelayCore',(0,5,2.5),.8,3.0,'Cyan')
cylinder('RelayCrown',(0,5,4.15),1.35,.3,'DarkMetal')
for angle in (45,135,225,315):
    a=math.radians(angle)
    box('RelayStrut',(math.cos(a)*1.1,5+math.sin(a)*1.1,2.5),(.28,.28,3.3),'Teal',angle)
box('RelayConsole',(0,2.1,1),(1.8,.8,1.6),'Teal',bevel=.08)
box('RelayScreen',(0,2.1,1.83),(1.3,.52,.06),'Cyan')
for angle in range(0,360,30):
    a=math.radians(angle)
    box('ObjectiveRing',(math.cos(a)*6.2,5+math.sin(a)*6.2,.46),(1.5,.16,.035),'Cyan',angle+90)
label('RELAY / 04',(0,-.6,.46),.8)

current='StreetFurniture'
for i,(x,y,angle) in enumerate([(-7,-8,0),(7,-8,0),(-7,18,0),(7,18,0),(-19,-16,90),(19,19,90),(-24,24,0),(22,-42,0)]):
    cover('Jersey_%02d'%i,x,y,angle)
for i,(x,y) in enumerate([(-7,0),(7,11),(-18,-52),(18,-52),(-18,27),(18,27),(-18,43),(18,43)]):
    box('Planter_%02d'%i,(x,y,.7),(2.6,3.2,1.1),'Concrete',bevel=.12)
    box('Soil',(x,y,1.27),(2.25,2.85,.08),'Earth')
    cylinder('TreeTrunk',(x,y,2.4),.18,2.4,'Rock',7)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1,location=(x,y,4.1))
    obj=bpy.context.object
    obj.scale=(1.5,1.6,2.1)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    finish(obj,'TreeCrown','Green')
for x in (-16,16):
    for y in (-61,-38,-16,19,43):
        cylinder('StreetLamp',(x,y,3.7),.09,7.4,'DarkMetal')
        box('StreetLampArm',(x-math.copysign(.8,x),y,7.3),(1.8,.15,.15),'DarkMetal')
        box('StreetLampHead',(x-math.copysign(1.55,x),y,7.2),(.8,.5,.15),'White')
for x,y in [(-17,-22),(17,-41),(-17,24),(17,43)]:
    cylinder('TrafficPole',(x,y,2.8),.12,5.6,'DarkMetal')
    box('SignalHousing',(x,y,5.6),(.5,.42,1.5),'DarkMetal',bevel=.05)
    for z,color in [(5.2,'Cyan'),(5.6,'WindowWarm'),(6,'Orange')]:
        box('SignalLens',(x,y-.23,z),(.22,.035,.22),color)
for x,y in [(-22,-7),(22,9)]:
    box('BusShelterRoof',(x,y,3),(2.4,6,.2),'Teal')
    for dy in (-2.6,2.6):
        box('BusShelterPost',(x,y+dy,1.5),(.12,.12,3),'DarkMetal')
    box('BusShelterBench',(x,y,.6),(.65,4,.2),'Concrete')
    box('TransitSign',(x,y+2.6,2.25),(1.5,.08,.9),'Orange')

current='Vehicles'
def vehicle(name,x,y,color,rz=0):
    # All pieces parented only temporarily to apply the same placement rotation.
    before=set(bpy.data.objects)
    box(name+'_Body',(0,0,.7),(1.9,4.5,1),color,bevel=.2)
    box(name+'_Cabin',(0,-.2,1.45),(1.65,2.4,.85),'Glass',bevel=.2)
    box(name+'_Roof',(0,-.2,1.91),(1.4,1.9,.12),color)
    for sx in (-1,1):
        for sy in (-1,1):
            wheel=cylinder(name+'_Wheel',(sx*.96,sy*1.45,.48),.42,.24,'DarkMetal',10)
            wheel.rotation_euler.y=math.pi/2
    for sx in (-.6,.6):
        box(name+'_Headlight',(sx,2.27,.75),(.45,.06,.22),'White')
    for obj in set(bpy.data.objects)-before:
        px,py=obj.location.x,obj.location.y
        angle=math.radians(rz)
        obj.location.x=x+px*math.cos(angle)-py*math.sin(angle)
        obj.location.y=y+px*math.sin(angle)+py*math.cos(angle)
        obj.rotation_euler.z+=angle
for name,x,y,color,rz in [('Taxi',-12,-50,'Taxi',0),('CarA',12,-25,'CarBlue',8),('CarB',-13,23,'Teal',-15),('CarC',32,36,'CarBlue',90),('Van',-34,-27,'White',90)]:
    vehicle(name,x,y,color,rz)

current='Gate'
for y in (-36,-26):
    box('ExitPost',(-51,y,3),(1,1,6),'DarkMetal')
box('ExitHeader',(-51,-31,5.8),(1.2,11,1),'Teal')
for y in (-34,-31,-28):
    box('ExitLight',(-50.35,y,5.8),(.1,1.5,.22),'Cyan')
label('EXIT',(-46,-31,.28),1.1,rz=-90)
label('ENTRY',(0,-62,.07),1.2)
label('NORTH / A',(0,42,.28),.8)
label('EAST / B',(39,34,.28),.8,rz=90)

suffix=base[base.index('assets=[]'):]
suffix=suffix.replace("use_triangles=True)","use_triangles=True,mesh_smooth_type='FACE')")
suffix=suffix.replace("(85,-112,113),(0,0,0),132", "(150,-190,180),(0,4,28),263")
suffix=suffix.replace("(0,0,130),(0,0,0),108", "(0,0,240),(0,0,0),162")
suffix=suffix.replace("(27,-37,26),(0,3,1.5),51", "(0,-67,8),(0,10,18),64")
suffix=suffix.replace("scene.camera=hero", "detail.data.type='PERSP'\ndetail.data.lens=23\nscene.camera=hero")
suffix=suffix.replace("'Outpost_LowPoly.blend'","'Downtown_LowPoly.blend'")
suffix=suffix.replace("[76,98]","[124,144]")
suffix=suffix.replace("(10,-30,65)","(10,-35,150)").replace('75000','180000')
suffix=suffix.replace("(20,-30,50)","(20,-30,150)")
suffix=suffix.replace("math.radians(25),math.radians(-25)","math.radians(18),math.radians(-20)")
suffix=suffix.replace("(detail,'relay',1600,1000)","(detail,'streetview',1600,1100)")
exec(compile(suffix,'city_export_render','exec'))
(ROOT/'evidence'/'city_layout.json').write_text(json.dumps({'towers':tower_info,'tower_count':len(tower_info),'gameplay':'not implemented'},indent=2),encoding='utf-8')
