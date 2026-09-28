"""Independent saved-world load and actual engine collision queries."""
import json, math, traceback, subprocess
from pathlib import Path
import unreal
ROOT=Path(__file__).resolve().parent.parent
manifest=json.loads((ROOT/'layout.json').read_text())
report={'status':'RUNNING','scope':'saved map reload, sampled floor and 2m capsule sweep with 45cm step allowance; runtime walking separate','sweep_step_allowance_cm':45}

def v(p):return unreal.Vector(*(a*100 for a in p))
def ray(world,a,b):
    return unreal.SystemLibrary.line_trace_single(world,v(a),v(b),unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
def impact(hit):return hit.to_tuple()[5]

try:
    L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    assert L.load_level('/Game/AshCity/Maps/L_AshCity')
    world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    actors=[a for a in A.get_all_level_actors() if a.get_actor_label().startswith('WORLD_')]
    assert len(actors)==len(manifest['groups'])
    expected={'WORLD_'+g['region']+'_'+g['shape']+'_'+g['material']:len(g['instances']) for g in manifest['groups']}
    for actor in actors:
        cs=actor.get_components_by_class(unreal.HierarchicalInstancedStaticMeshComponent)
        assert len(cs)==1
        c=cs[0]
        assert c.get_instance_count()==expected[actor.get_actor_label()]
        assert c.static_mesh and c.get_material(0)
        if 'Backdrop' not in actor.get_actor_label():assert str(c.get_collision_profile_name())=='BlockAll'
    assert len({str(a.get_level()) for a in actors})==1
    regions=set(manifest['regions'])
    assert all(any(str(t)==r for a in actors for t in a.tags) for r in regions)
    road=manifest['highway'];checks=0;blocked=[];missing=[];floor_errors=[]
    paths=[('Highway',road)]
    for c in manifest['connectors']:
        a,b=c['points'];n=max(1,math.ceil(math.dist(a,b)/20))
        paths.append((c['region'],[[a[j]+(b[j]-a[j])*i/n for j in range(3)] for i in range(n+1)]))
    # Cross-district ground routes also join the outer roads to the central hub.
    for y in (-3800,-2200,0,2200,3800):
        paths.append(('CrossStreet_'+str(y),[[x,y,.16] for x in range(-5750,5751,25)]))
    paths.append(('NorthSouthStreet',[[0,y,.16] for y in range(-5750,5751,25)]))
    for name,points in paths:
        for i,p in enumerate(points):
            hit=ray(world,(p[0],p[1],p[2]+.5),(p[0],p[1],p[2]-1))
            if hit is None:missing.append([name,i,p]);continue
            z=impact(hit).z/100
            if abs(z-p[2])>.3:floor_errors.append([name,i,p,z])
        for i,(a,b) in enumerate(zip(points,points[1:])):
            start=[a[0],a[1],a[2]+1.50];end=[b[0],b[1],b[2]+1.50]
            hit=unreal.SystemLibrary.capsule_trace_single(world,v(start),v(end),42,100,
                unreal.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],unreal.DrawDebugTrace.NONE)
            checks+=1
            if hit is not None:
                data=hit.to_tuple()
                if data[0]:blocked.append([name,i,str(data[9]),list(impact(hit).to_tuple())])
    report.update(route_capsule_sweeps=checks,blocked=blocked[:30],blocked_count=len(blocked),
        missing_floor=missing[:30],missing_floor_count=len(missing),floor_errors=floor_errors[:30],floor_error_count=len(floor_errors))
    boundary_checks=0
    def hw(y):return 6000 if abs(y)<=3850 else 6000-(abs(y)-3850)/2150*(2500 if y>0 else 3000)
    contour=[]
    for sign in (1,-1):
        ys=list(range(-6000,6001,100))
        if sign<0:ys.reverse()
        contour.extend([(sign*hw(y),y) for y in ys])
    for a,b in zip(contour,contour[1:]+contour[:1]):
        dx=b[0]-a[0];dy=b[1]-a[1];length=math.hypot(dx,dy)
        mid=[(a[i]+b[i])/2 for i in (0,1)];out=[dy/length,-dx/length]
        start=[mid[i]-out[i]*100 for i in (0,1)]+[1]
        end=[mid[i]+out[i]*100 for i in (0,1)]+[1]
        assert ray(world,start,end) is not None,('coast opening',mid)
        boundary_checks+=1
    # Exact crossover samples: upper deck near t=0 and lower t=pi.
    upper=impact(ray(world,(0,0,18),(0,0,15))).z/100
    lower=impact(ray(world,(0,0,2),(0,0,-1))).z/100
    assert upper-lower>14,(upper,lower)
    cls=unreal.load_class(None,'/Game/ThirdPerson/Blueprints/BP_ThirdPersonCharacter.BP_ThirdPersonCharacter_C')
    cdo=unreal.get_default_object(cls)
    assert cdo.character_movement.max_walk_speed==500
    assert cdo.capsule_component.get_unscaled_capsule_half_height()==100
    report.update(groups=len(actors),instances=sum(expected.values()),regions=sorted(regions),
        persistent_levels=1,route_capsule_sweeps=checks,boundary_rays=boundary_checks,
        blocked=blocked[:30],blocked_count=len(blocked),missing_floor=missing[:30],missing_floor_count=len(missing),
        floor_errors=floor_errors[:30],floor_error_count=len(floor_errors),crossover_deck_heights_m=[upper,lower],
        character_speed_cm_s=500,character_capsule_height_cm=200)
    assert not missing and not blocked and not floor_errors, 'Traversal collision checks failed; see report'
    report['status']='PASS'
except Exception:
    report.update(status='FAIL',error=traceback.format_exc())
finally:
    path=ROOT/'evidence/collision_reload.json';path.write_text(json.dumps(report,indent=2))
    subprocess.run(['powershell','-ExecutionPolicy','Bypass','-File','C:/AleFrontier/scripts/log_obsidian_event.ps1',
        '-Event','VERIFIED' if report['status']=='PASS' else 'VERIFY_FAILED','-Task','Seamless lowpoly world',
        '-Summary','Independent Unreal reload and collision checks','-Artifact',str(path),
        '-Evidence',json.dumps({k:v for k,v in report.items() if k in ('status','route_capsule_sweeps','blocked_count','missing_floor_count','boundary_rays','error')})],check=True,capture_output=True)
if report['status']!='PASS':raise RuntimeError(report.get('error'))
unreal.log('ASH_COLLISION_RELOAD_PASS')
