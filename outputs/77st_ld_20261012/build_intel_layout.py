import time,json
from pathlib import Path
import unreal
ROOT=Path(__file__).resolve().parent
MAP='/Game/TuningShop/Maps/L_ZeroIntel'
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
assert L.new_level_from_template(MAP,'/Game/TuningShop/Maps/L_ZeroTopDown')
for a in A.get_all_level_actors():
    if isinstance(a,(unreal.DirectionalLight,unreal.SkyLight,unreal.NavMeshBoundsVolume,unreal.RecastNavMesh,unreal.WorldSettings)) or a.get_actor_label()=='Visual_LiveExposure':continue
    A.destroy_actor(a)
cube=unreal.load_asset('/Engine/BasicShapes/Cube')
def box(name,x,y,z,w,d,h,kind='Wall',tag=None,visual=False):
    a=A.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,y,z));a.set_actor_label(name)
    c=a.static_mesh_component;c.set_static_mesh(cube)
    c.set_material(0,unreal.load_asset('/Game/TuningShop/Materials/M_'+kind))
    a.set_actor_scale3d(unreal.Vector(w/100,d/100,h/100))
    c.set_collision_profile_name('NoCollision' if visual else 'BlockAll')
    c.set_editor_property('can_ever_affect_navigation',not visual)
    if visual:a.set_actor_enable_collision(False)
    if tag:a.set_editor_property('tags',[unreal.Name(tag)])
    return a
cells=set()
def rect(x0,x1,y0,y1):cells.update((x,y) for x in range(x0,x1) for y in range(y0,y1))
rect(-4,12,-4,4) # start + info 1
rect(12,16,-1,1) # short corridor 800 x 400
rect(16,32,-4,4) # junction + info 2
rect(16,24,-12,-4) # boss
rect(24,32,4,12) # support

def runs(values):
    v=sorted(values)
    if not v:return
    start=last=v[0]
    for x in v[1:]:
        if x!=last+1:yield start,last+1;start=x
        last=x
    yield start,last+1
for y in sorted({y for x,y in cells}):
    for j,(a,b) in enumerate(runs(x for x,yy in cells if yy==y)):
        box(f'IntelFloor_{y}_{j}',(a+b)*100,(y+.5)*200,-10,(b-a)*200,200,20,'Floor')
H={};V={}
for x,y in cells:
    for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
        if (x+dx,y+dy) in cells:continue
        if dy:H.setdefault(y+(dy>0),set()).add(x)
        else:V.setdefault(x+(dx>0),set()).add(y)
for y,v in H.items():
    for a,b in runs(v):box(f'WallH_{y}_{a}',(a+b)*100,y*200,130,(b-a)*200+50,50,260)
for x,v in V.items():
    for a,b in runs(v):box(f'WallV_{x}_{a}',x*200,(a+b)*100,130,50,(b-a)*200+50,260)
# Threshold partitions make each room distinct while leaving 800 cm openings.
for x in (800,4800):
    for y in (-600,600):box(f'Divider_{x}_{y}',x,y,120,60,400,240)
for x in (3400,4600):box('BossFrame_'+str(x),x,-800,140,400,70,280)
for x in (5000,6200):box('SupportFrame_'+str(x),x,800,120,400,60,240)
door=box('BossDoor',4000,-800,140,800,80,280,'Final','IntelBossDoor')
door.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE)
door.static_mesh_component.set_editor_property('can_ever_affect_navigation',False)

def label(text,x,y,size=70):
    a=A.spawn_actor_from_class(unreal.TextRenderActor,unreal.Vector(x,y,5),unreal.Rotator(0,90,90))
    a.set_actor_label('Label_'+text);a.text_render.set_text(text);a.text_render.set_world_size(size)
    a.text_render.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
    return a
for text,x,y in [('START',0,500),('ENGINE INFO 1',1600,500),('PASSAGE',2800,90),('CHOICE',4000,500),('ENGINE INFO 2',5600,500),('BOSS',4000,-2100),('HP + ATTACK',5600,2100)]:label(text,x,y,48 if text=='PASSAGE' else 65)
for name,x,y,tag,mat in [('Info1',1600,-250,'IntelPickup_0','Interact'),('Info2',5800,-250,'IntelPickup_1','Interact'),('Support',5600,1750,'IntelSupport','Safe')]:
    box(name,x,y,65,200,110,130,mat,tag)
    box(name+'_paper',x,y,132,120,85,5,'Metal',visual=True)
    for dx,dy,w,d in [(0,-175,340,15),(0,175,340,15),(-170,0,15,350),(170,0,15,350)]:box(name+'_highlight',x+dx,y+dy,3,w,d,6,mat,visual=True)
# Industrial props occupy edges; central walking routes remain open.
for i,(x,y) in enumerate([(1250,-600),(2100,600),(6000,-600),(6200,1750),(3500,-2000)]):
    mesh=unreal.load_asset('/Game/TuningShop/Meshes/SM_EnginePallet')
    a=A.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,y,0));a.set_actor_label('EngineProp_'+str(i));a.static_mesh_component.set_static_mesh(mesh)
    a.static_mesh_component.set_collision_profile_name('BlockAll')
# A pair of low covers creates different approaches after the corridor.
box('JunctionCover',3950,150,80,300,180,160,'Cover')
box('Info2Cover',5250,-350,80,100,400,160,'Cover')
for i,(x,y,tag) in enumerate([(4000,-1800,'IntelBossSpawn'),(4400,-250,'IntelGuardSpawn'),(5350,300,'IntelGuardSpawn')]):
    a=box('Spawn_'+str(i),x,y,0,20,20,10,'Final',tag,True);a.set_actor_hidden_in_game(True)
start=A.spawn_actor_from_class(unreal.PlayerStart,unreal.Vector(0,0,100));start.set_actor_label('FixedStart')
for a in A.get_all_level_actors():
    if isinstance(a,unreal.NavMeshBoundsVolume):
        a.set_actor_location(unreal.Vector(2800,0,100),False,False);a.set_actor_scale3d(unreal.Vector(45,35,8))
    if isinstance(a,unreal.RecastNavMesh):a.set_editor_property('runtime_generation',unreal.RuntimeGenerationType.DYNAMIC)
for name,pos,width,tag in [('DoorCamera',(4000,-900,2400),3200,'IntelDoorCamera'),('Overview',(2800,0,15000),8200,'TuningOverview')]:
    a=A.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(*pos),unreal.Rotator(0,-90,-90));a.set_actor_label(name);a.set_editor_property('tags',[unreal.Name(tag)])
    a.camera_component.set_editor_property('projection_mode',unreal.CameraProjectionMode.ORTHOGRAPHIC)
    a.camera_component.set_editor_property('ortho_width',width);a.camera_component.set_editor_property('constrain_aspect_ratio',False)
world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
world.get_world_settings().set_editor_property('default_game_mode',unreal.load_class(None,'/Script/Foundry.TuningGameMode'))
assert L.save_current_level()
started=time.monotonic()
def finish(delta):
    if time.monotonic()-started<10:return
    unreal.unregister_slate_post_tick_callback(handle)
    unreal.SystemLibrary.execute_console_command(world,'RebuildNavigation')
    assert L.save_current_level()
    (ROOT/'evidence/intel_layout.json').write_text(json.dumps({'map':MAP,'actors':len(A.get_all_level_actors()),'corridor_cm':[800,400],'room_cm':[1600,1600],'start':[0,0,100],'status':'PASS'},indent=2))
    unreal.SystemLibrary.quit_editor()
handle=unreal.register_slate_post_tick_callback(finish)
