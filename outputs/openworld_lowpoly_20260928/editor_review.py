"""Run collision verification with a real editor physics scene and render evidence."""
import unreal,json,time,runpy,traceback,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
ED=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
state={'phase':'wait','start':time.monotonic(),'screenshots':[]}

def tick(dt):
    if state.get('busy'):return
    state['busy']=True
    try:
        elapsed=time.monotonic()-state['start']
        if state['phase']=='wait' and elapsed>12:
            state['phase']='verify'
            try:
                runpy.run_path(str(ROOT/'verify_unreal.py'),run_name='__main__')
                state['collision']='PASS'
            except Exception:state['collision_error']=traceback.format_exc()
            cameras={a.get_actor_label():a for a in A.get_all_level_actors() if isinstance(a,unreal.CameraActor)}
            state['camera_names']=list(cameras)
            state['cameras']=cameras
            state['queue']=['Overview','NorthWasteland','NorthwestSlums','WestIndustry',
                'SouthWasteland','EastIndustry','NortheastSlums','RuinedWealthyCore']
            state['phase']='screenshots';state['next']=elapsed+8
        elif state['phase']=='screenshots' and elapsed>state['next']:
            if state['queue']:
                name=state['queue'].pop(0)
                camera=state['cameras']['Camera_'+name]
                state['screenshots'].append(name);state['next']=elapsed+10
                ED.set_level_viewport_camera_info(camera.get_actor_location(),camera.get_actor_rotation())
                unreal.AutomationLibrary.take_high_res_screenshot(1600,1000,str(ROOT/'Previews'/f'{name}.png'),camera=camera,delay=2)
            else:
                state['phase']='done'
                out={k:v for k,v in state.items() if k!='cameras'}
                (ROOT/'evidence/editor_review.json').write_text(json.dumps(out,indent=2))
                unreal.unregister_slate_post_tick_callback(handle)
                if state.get('collision')=='PASS':
                    runpy.run_path(str(ROOT/'runtime_walk.py'),run_name='__main__')
    except Exception:
        (ROOT/'evidence/editor_review.json').write_text(json.dumps({'status':'FAIL','error':traceback.format_exc()},indent=2))
        unreal.unregister_slate_post_tick_callback(handle)
        unreal.SystemLibrary.quit_editor()
    finally:
        state['busy']=False

handle=unreal.register_slate_post_tick_callback(tick)
