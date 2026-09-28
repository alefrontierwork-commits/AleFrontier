import json
import os
import time
import traceback
import unreal

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'Saved','PowerFacilityCaptures',os.environ.get('PF_CAPTURE_SUBDIR',''))
os.makedirs(OUT,exist_ok=True)
levels=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
actors=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
if not levels.load_level(os.environ.get('PF_CAPTURE_MAP','/Game/PowerFacility/Maps/L_PowerFacility')):
    raise RuntimeError('Cannot load facility map')
cameras={a.get_actor_label():a for a in actors.get_all_level_actors() if a.get_actor_label().startswith('CAM_')}
names=os.environ.get('PF_CAPTURE_CAMERAS','CAM_PF_Overview,CAM_PF_Entry,CAM_PF_Turbine,CAM_PF_Cooling').split(',')
state={'index':0,'next':time.monotonic()+25,'task':None,'files':[],'start':time.monotonic()}
unreal.AutomationLibrary.set_editor_viewport_view_mode(unreal.ViewModeIndex.VMI_LIT)
unreal.AutomationLibrary.finish_loading_before_screenshot()

def tick(delta):
    try:
        if time.monotonic()-state['start']>240:
            raise RuntimeError('Capture timed out')
        if time.monotonic()<state['next']:
            return
        if state['task'] is not None:
            if not state['task'].is_task_done():
                return
            path=os.path.join(OUT,names[state['index']]+'.png')
            if not os.path.isfile(path):
                raise RuntimeError('Missing rendered image '+path)
            state['files'].append(path)
            state['index']+=1
            state['task']=None
            state['next']=time.monotonic()+7
            return
        if state['index']==len(names):
            with open(os.path.join(OUT,'capture_report.json'),'w') as f:
                json.dump({'status':'PASS','files':state['files']},f,indent=2)
            unreal.unregister_slate_post_tick_callback(handle)
            unreal.SystemLibrary.quit_editor()
            return
        name=names[state['index']]
        cam=cameras[name]
        state['task']=unreal.AutomationLibrary.take_high_res_screenshot(
            1600,900,os.path.join(OUT,name+'.png'),camera=cam,delay=3.0,force_game_view=True)
        state['next']=time.monotonic()+5
    except Exception:
        with open(os.path.join(OUT,'capture_report.json'),'w') as f:
            json.dump({'status':'FAIL','error':traceback.format_exc()},f,indent=2)
        unreal.unregister_slate_post_tick_callback(handle)
        unreal.SystemLibrary.quit_editor()

handle=unreal.register_slate_post_tick_callback(tick)
unreal.log('POWER_CAPTURE_SCHEDULED')
