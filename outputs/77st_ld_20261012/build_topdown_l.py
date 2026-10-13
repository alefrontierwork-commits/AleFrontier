"""Create a separate playable L-shaped workshop; run in the full UE editor."""
import json
import time
from pathlib import Path
import unreal

ROOT=Path(__file__).resolve().parent
MAP='/Game/TuningShop/Maps/L_ZeroTopDown'
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
E=unreal.EditorAssetLibrary
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
assert E.does_asset_exist(MAP), 'Create a saved copy of L_TuningRun before running this layout pass.'
assert L.load_level(MAP)
actors={a.get_actor_label():a for a in A.get_all_level_actors()}
centers={'Intake':(-2600,1800),'Parts':(-5200,1800),'Workshop':(-1800,4200),'Dyno':(-1800,6800),'Dispatch':(0,9800)}
old={r:actors[r+'_Floor'].get_actor_location() for r in centers}
keep_hub={'Hub_MapTable','Hub_BlankMap','Hub_MapLabel','Hub_AccessConsole','Hub_AccessLabel','PlayerStart_Hub'}
for name,a in list(actors.items()):
    room=next((r for r in centers if name.startswith(r+'_')),None)
    if room and not any(t in name for t in ('_Wall_','_Lintel_','_Floor','_LoadingPlatform','_NoReturnThreshold')):
        p=a.get_actor_location(); x,y=centers[room]; o=old[room]
        a.set_actor_location(unreal.Vector(p.x-o.x+x,p.y-o.y+y,p.z),False,False)
        if isinstance(a,unreal.TextRenderActor):
            a.set_actor_rotation(unreal.Rotator(0,90,90),False)
        continue
    if name in keep_hub or isinstance(a,(unreal.DirectionalLight,unreal.SkyLight,unreal.NavMeshBoundsVolume,unreal.RecastNavMesh,unreal.WorldSettings)) or name=='Visual_LiveExposure':
        continue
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
def rect(x0,x1,y0,y1):
    cells.update((x,y) for x in range(x0,x1) for y in range(y0,y1))
rect(-31,2,-2,2) # horizontal arm
rect(-2,2,-2,44) # vertical arm
rect(-3,3,-3,3) # elbow hub
for r,(x,y) in centers.items():
    half=6 if r=='Dispatch' else 5
    gx,gy=x//200,y//200
    rect(gx-half,gx+half,gy-half,gy+half)
    if r in ('Intake','Parts'):rect(gx-2,gx+2,2,gy-half+1)
    elif r!='Dispatch':rect(gx+half-1,0,gy-2,gy+2)

def runs(values):
    values=sorted(values)
    if not values:return
    start=last=values[0]
    for value in values[1:]:
        if value!=last+1:
            yield start,last+1
            start=value
        last=value
    yield start,last+1

for y in sorted({y for x,y in cells}):
    for j,(a,b) in enumerate(runs(x for x,yy in cells if yy==y)):
        box(f'Top_Floor_{y}_{j}',(a+b)*100,(y+.5)*200,-10,(b-a)*200,200,20,'Floor')
edges_h={};edges_v={}
for x,y in cells:
    for dx,dy in [(0,-1),(0,1),(-1,0),(1,0)]:
        if (x+dx,y+dy) in cells:continue
        if dy:edges_h.setdefault(y+(dy>0),set()).add(x)
        else:edges_v.setdefault(x+(dx>0),set()).add(y)
for y,values in edges_h.items():
    for a,b in runs(values):box(f'Top_Wall_H_{y}_{a}',(a+b)*100,y*200,140,(b-a)*200+60,60,280)
for x,values in edges_v.items():
    for a,b in runs(values):box(f'Top_Wall_V_{x}_{a}',x*200,(a+b)*100,140,60,(b-a)*200+60,280)

def marker(name,pos,tag):
    a=box(name,*pos,10,10,10,'Interact',tag,True);a.set_actor_hidden_in_game(True);return a
for i,(r,(x,y)) in enumerate(centers.items()):
    marker(r+'_Floor',(x,y,-10),'TuningRoom_'+r)
    if r=='Dispatch':continue
    # Per-room gates open together from the hub console.
    horizontal=r in ('Intake','Parts')
    gx,gy=(x,650) if horizontal else (-650,y)
    gate=box('Top_LockedGate_'+r,gx,gy,120,780 if horizontal else 80,80 if horizontal else 780,240,'Final','TuningRoomGate')
    gate.static_mesh_component.set_editor_property('can_ever_affect_navigation',False)
    target=(x,y-650,30) if horizontal else (x+650,y,30)
    marker('Top_Route_'+r,target,'TuningRoute_'+str(i))
    # Low L partition creates two approach lanes without closing either one.
    box('Top_Partition_'+r+'_A',x-300,y-350,90,700,70,180,'Cover')
    box('Top_Partition_'+r+'_B',x+15,y-85,90,70,600,180,'Cover')

marker('Top_FinalGate',(0,8550,100),'TuningFinalGate')
marker('Top_FinalArrival',(0,8950,100),'TuningFinalArrival')
marker('Top_FinalReturnGate',(0,8650,100),'TuningFinalReturnGate')
box('Top_FinalThreshold',0,8550,2,780,100,4,'Final',visual=True)
# Readable route stripe down the main L spine.
box('Top_RouteStripe_H',-3100,0,2,5700,18,4,'Orange',visual=True)
box('Top_RouteStripe_V',0,4450,2,18,7800,4,'Orange',visual=True)
for a in A.get_all_level_actors():
    if isinstance(a,unreal.TextRenderActor):
        a.set_actor_rotation(unreal.Rotator(0,90,90),False)
    if isinstance(a,unreal.DirectionalLight):
        a.light_component.set_editor_property('intensity',5.0)
        a.light_component.set_editor_property('light_color',unreal.Color(245,245,255,255))
    if isinstance(a,unreal.SkyLight):
        a.light_component.set_editor_property('intensity',1.5)
    if a.get_actor_label()=='Visual_LiveExposure':
        settings=a.get_editor_property('settings')
        settings.set_editor_property('auto_exposure_bias',0.0)
        a.set_editor_property('settings',settings)
    if isinstance(a,unreal.NavMeshBoundsVolume):
        a.set_actor_location(unreal.Vector(-2200,4800,200),False,False)
        a.set_actor_scale3d(unreal.Vector(60,70,8))
camera=A.spawn_actor_from_class(unreal.CameraActor,unreal.Vector(-2400,5000,15000),unreal.Rotator(0,-90,-90))
camera.set_actor_label('Top_Overview');camera.set_editor_property('tags',[unreal.Name('TuningOverview')])
camera.camera_component.set_editor_property('projection_mode',unreal.CameraProjectionMode.ORTHOGRAPHIC)
camera.camera_component.set_editor_property('ortho_width',13000)
camera.camera_component.set_editor_property('constrain_aspect_ratio',False)
assert L.save_current_level()
start=time.monotonic()
def finish(delta):
    if time.monotonic()-start<8:return
    unreal.unregister_slate_post_tick_callback(handle)
    world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    unreal.SystemLibrary.execute_console_command(world,'RebuildNavigation')
    assert L.save_current_level()
    (ROOT/'evidence/topdown_layout.json').write_text(json.dumps(dict(status='PASS',map=MAP,centers=centers,cells=len(cells),actors=len(A.get_all_level_actors())),indent=2))
    unreal.SystemLibrary.quit_editor()
handle=unreal.register_slate_post_tick_callback(finish)
