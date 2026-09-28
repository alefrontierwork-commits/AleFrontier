"""Reload static world, trace territorial paths, capture real editor views, run PIE samples."""
import unreal,json,time,runpy,traceback,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent;WORLD=ROOT.parent
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem);A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
ED=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
state={'phase':'wait','start':time.monotonic(),'captures':[]}
PREV=ROOT/'engine_views';PREV.mkdir(exist_ok=True)
def event(kind,summary,path,evidence=''):
    args=['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1','-Event',kind,'-Task','Ash City Unreal portfolio','-Summary',summary,'-Artifact',str(path)]
    if evidence:args+=['-Evidence',evidence]
    subprocess.run(args,check=True,capture_output=True)
def persist(report):
    p=ROOT/'engine_review.json';p.write_text(json.dumps(report,indent=2));event('MODIFIED','Saved engine territory review',p)
    event('VERIFIED' if report['status']=='PASS' else 'VERIFY_FAILED','Engine territory reload and path review',p,json.dumps({k:v for k,v in report.items() if k not in ('captures',)}))
def v(p):return unreal.Vector(*(x*100 for x in p))
def checks():
    runpy.run_path(str(WORLD/'verify_unreal.py'),run_name='__main__')
    m=json.loads((WORLD/'layout.json').read_text());world=ED.get_editor_world()
    sites=[a for a in A.get_all_level_actors() if a.get_actor_label().startswith('SITE_')]
    assert len(sites)==20
    ids={a.get_actor_label()[5:] for a in sites};assert ids=={s['id'] for s in m['territory_sites']}
    for s in m['territory_sites']:
        a=next(a for a in sites if a.get_actor_label()=='SITE_'+s['id'])
        p=a.get_actor_location();assert abs(p.x/100-s['x'])<.01 and abs(p.y/100-s['y'])<.01
    blocked=[];missing=[];count=0
    for j,path in enumerate(m['territory_paths']):
        a,b=path['a'],path['b'];n=math.ceil(math.dist(a,b)/20)
        points=[[a[k]+(b[k]-a[k])*i/n for k in (0,1)] for i in range(n+1)]
        for i,(pa,pb) in enumerate(zip(points,points[1:])):
            hit=unreal.SystemLibrary.capsule_trace_single(world,v((*pa,1.5)),v((*pb,1.5)),42,100,unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
            if hit is not None and hit.to_tuple()[0]:blocked.append([j,i,str(hit.to_tuple()[9])])
            floor=unreal.SystemLibrary.line_trace_single(world,v((*pa,1)),v((*pa,-.5)),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
            if floor is None:missing.append([j,i])
            count+=1
    state.update(sites=20,territory_sweeps=count,blocked=blocked,missing_floor=missing)
    assert not blocked and not missing,{'blocked':blocked[:12],'missing':missing[:12]}
    cp=ROOT/'territory_collision.json';cp.write_text(json.dumps(dict(status='PASS',sites=20,territory_sweeps=count,blocked=blocked,missing_floor=missing),indent=2));event('MODIFIED','Saved successful new corridor collision evidence',cp);event('VERIFIED','New territorial corridor sweeps',cp,f'{count} sweeps; blocked 0; missing floor 0')

import math
def tick(dt):
    if state.get('busy'):return
    state['busy']=True
    try:
        elapsed=time.monotonic()-state['start']
        if state['phase']=='wait' and elapsed>15:
            checks();state['phase']='capture';state['next']=elapsed+5
            state['queue']=['TerritoryWest','TerritoryEast','WestGate','EastGate','WestSpire','EastArm','Tutorial']
            state['rt']=unreal.RenderingLibrary.create_render_target2d(ED.get_editor_world(),1600,1000,unreal.TextureRenderTargetFormat.RTF_RGBA8)
            state['capture_actor']=A.spawn_actor_from_class(unreal.SceneCapture2D,unreal.Vector())
            cc=state['capture_actor'].get_component_by_class(unreal.SceneCaptureComponent2D)
            cc.set_editor_property('texture_target',state['rt'])
            cc.set_editor_property('capture_source',unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR)
            cc.set_editor_property('capture_every_frame',False)
            state['capture_component']=cc
        elif state['phase']=='capture' and elapsed>state['next']:
            if state.get('pending'):
                unreal.RenderingLibrary.export_render_target(ED.get_editor_world(),state['rt'],str(PREV),state['pending']+'.png')
                path=PREV/(state['pending']+'.png');assert path.exists() and path.stat().st_size>10000,path
                state['captures'].append(str(path));event('MODIFIED','Captured actual Unreal viewport',path);state['pending']=None
            if state['queue']:
                name=state['queue'].pop(0);camera=next(a for a in A.get_all_level_actors() if a.get_actor_label()=='Camera_'+name)
                ED.set_level_viewport_camera_info(camera.get_actor_location(),camera.get_actor_rotation())
                state['capture_actor'].set_actor_location(camera.get_actor_location(),False,True)
                state['capture_actor'].set_actor_rotation(camera.get_actor_rotation(),False)
                state['capture_component'].set_editor_property('fov_angle',70)
                state['capture_component'].capture_scene()
                state['pending']=name;state['next']=elapsed+5
            else:
                A.destroy_actor(state['capture_actor'])
                persist({k:v for k,v in dict(state,status='PASS').items() if k not in ('start','busy','queue','rt','capture_actor','capture_component')})
                unreal.unregister_slate_post_tick_callback(handle)
                # Reuse the proven PIE driver; add short samples for both gate approaches.
                source=(WORLD/'runtime_walk.py').read_text(encoding='utf-8')
                source=source.replace("path=ROOT/'evidence/runtime_walk.json'","path=ROOT/'territory_proposal/runtime_walk.json'")
                source=source.replace("str(ROOT/'Previews/Walking.png')","str(ROOT/'territory_proposal/engine_views/Walking.png')")
                source=source.replace("def persist(status,error=None):", "TESTS.extend([{'region':'WestGateApproach','points':[[-2100,570,.16],[-2100,640,.16]]},{'region':'EastGateApproach','points':[[2100,570,.16],[2100,640,.16]]}])\n\ndef persist(status,error=None):")
                source=source.replace("state['phase']='done'","state['phase']='done'\n            unreal.SystemLibrary.quit_editor()")
                exec(compile(source,str(WORLD/'runtime_walk.py'),'exec'),{'__file__':str(WORLD/'runtime_walk.py'),'__name__':'__main__'})
    except Exception:
        persist(dict(status='FAIL',error=traceback.format_exc(),blocked=state.get('blocked',[])))
        unreal.unregister_slate_post_tick_callback(handle);unreal.SystemLibrary.quit_editor()
    finally:state['busy']=False
handle=unreal.register_slate_post_tick_callback(tick)
