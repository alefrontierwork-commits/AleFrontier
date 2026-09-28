"""PIE third-person walking checks. Leaves the delivered map open for the user."""
import unreal,json,time,math,traceback,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
ED=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
manifest=json.loads((ROOT/'layout.json').read_text())
state={'phase':'wait','start':time.monotonic(),'samples':[],'index':0}
TESTS=list(manifest['connectors'])
for x,y in [(-2400,-3800),(2400,-3800),(-2400,3800),(2400,3800)]:
    TESTS.append({'region':f'RoadStep_{x}_{y}','points':[[x-30,y,.16],[x+40,y,.16]]})

def persist(status,error=None):
    report={'status':status,'samples':state['samples'],
        'scope':'PIE walking at 500cm/s in seven regional samples and four road-step crossings; teleports only position tests; not a full 40-minute playthrough',
        'error':error,'same_pie_world':state.get('world_name')}
    path=ROOT/'evidence/runtime_walk.json';path.write_text(json.dumps(report,indent=2))
    subprocess.run(['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1',
        '-Event','VERIFIED' if status=='PASS' else 'VERIFY_FAILED','-Task','Seamless lowpoly world',
        '-Summary','PIE third-person regional walk test','-Artifact',str(path),
        '-Evidence',f'{status}; {len(state["samples"])} recorded samples; '+str(error or '')],capture_output=True,check=True)

def v(p):return unreal.Vector(*(a*100 for a in p))

def tick(dt):
    if state.get('busy'):return
    state['busy']=True
    try:
        now=time.monotonic();elapsed=now-state['start']
        if state['phase']=='wait' and elapsed>10:
            L.editor_request_begin_play();state['phase']='pie';state['next']=now+4
        elif state['phase']=='pie' and now>state['next']:
            worlds=unreal.EditorLevelLibrary.get_pie_worlds(False)
            if not worlds:
                if elapsed>60:raise RuntimeError('No PIE world')
                return
            world=worlds[0]
            pawn=unreal.GameplayStatics.get_player_character(world,0)
            if not pawn:
                if elapsed>60:raise RuntimeError('No third-person character spawned')
                return
            state.update(world=world,pawn=pawn,world_name=world.get_path_name(),phase='position')
            assert pawn.character_movement.max_walk_speed==500
            assert pawn.capsule_component.get_unscaled_capsule_half_height()==100
        elif state['phase']=='position':
            if state['index']>=len(TESTS):
                persist('PASS');L.editor_request_end_play();state['phase']='finish';state['next']=now+3
                return
            c=TESTS[state['index']]
            a,b=c['points'];dx=b[0]-a[0];dy=b[1]-a[1]
            length=math.hypot(dx,dy)
            if length<40:dx,dy,length=1,0,1
            direction=unreal.Vector(dx/length,dy/length,0)
            pawn=state['pawn'];pawn.character_movement.stop_movement_immediately()
            pawn.set_actor_location(v((a[0],a[1],a[2]+1.3)),False,True)
            controller=unreal.GameplayStatics.get_player_controller(state['world'],0)
            controller.set_control_rotation(unreal.Rotator(pitch=-12,yaw=math.degrees(math.atan2(dy,dx))))
            state.update(direction=direction,region=c['region'],phase='settle',next=now+1)
        elif state['phase']=='settle' and now>state['next']:
            state['origin']=state['pawn'].get_actor_location()
            state['walk_time']=0.;state['phase']='walk'
        elif state['phase']=='walk':
            pawn=state['pawn']
            assert state['world'].get_path_name()==state['world_name']
            pawn.add_movement_input(state['direction'],1.,True)
            state['walk_time']+=unreal.GameplayStatics.get_world_delta_seconds(state['world'])
            if state['walk_time']>=8:
                end=pawn.get_actor_location();origin=state['origin']
                distance=math.hypot(end.x-origin.x,end.y-origin.y)/100
                grounded=pawn.character_movement.is_moving_on_ground()
                row={'region':state['region'],'distance_m':distance,'elapsed_game_s':state['walk_time'],
                    'grounded':grounded,'start_cm':list(origin.to_tuple()),'end_cm':list(end.to_tuple()),
                    'same_world':state['world'].get_path_name()==state['world_name']}
                state['samples'].append(row)
                assert distance>33 and grounded,row
                if state['index']==0:
                    unreal.AutomationLibrary.take_high_res_screenshot(1600,1000,str(ROOT/'Previews/Walking.png'),delay=1)
                state['index']+=1;state['phase']='position'
        elif state['phase']=='finish' and now>state['next']:
            camera=next(a for a in A.get_all_level_actors() if a.get_actor_label()=='Camera_Overview')
            ED.set_level_viewport_camera_info(camera.get_actor_location(),camera.get_actor_rotation())
            unreal.unregister_slate_post_tick_callback(handle)
            state['phase']='done'
    except Exception:
        persist('FAIL',traceback.format_exc())
        if L.is_in_play_in_editor():L.editor_request_end_play()
        unreal.unregister_slate_post_tick_callback(handle)
        state['phase']='failed'
    finally:
        state['busy']=False

handle=unreal.register_slate_post_tick_callback(tick)
