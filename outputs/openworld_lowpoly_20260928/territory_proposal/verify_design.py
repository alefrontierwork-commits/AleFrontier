"""Executable design checks, not Unreal or multiplayer integration tests."""
import hashlib
import json
import math
from pathlib import Path
from build_proposal import log

ROOT=Path(__file__).resolve().parent
plan=json.loads((ROOT/'territory_plan.json').read_text(encoding='utf-8'))
checks=[]

def check(name, condition):
    checks.append(dict(name=name, passed=bool(condition)))

def may_recapture(mode, connected=0, active=False):
    if mode=='solo': return active
    if mode=='online': return connected>=1
    raise ValueError(mode)

def highway_after_event(owner, player, required, ownership):
    """Player-relative rule model; competing coop faction policy remains undefined."""
    if not required: raise ValueError('Empty gate set cannot grant highway')
    complete=all(ownership.get(i)==player for i in required)
    if complete: return player
    return 'neutral' if owner==player else owner

def run():
    sites=plan['landmarks'];by_id={s['id']:s for s in sites}
    check('20 unique major landmarks',len(sites)==len(by_id)==20)
    check('10 per faction',all(sum(s['faction']==f for s in sites)==10 for f in ('west','east')))
    check('no major landmarks in proposed wasteland',all(abs(s['y'])<3800 for s in sites))
    check('correct faction side and inside map',all(1500<abs(s['x'])<6000 and (s['x']<0)==(s['faction']=='west') for s in sites))
    west={(abs(s['x']),s['y']) for s in sites if s['faction']=='west'}
    east={(s['x'],s['y']) for s in sites if s['faction']=='east'}
    check('overall layout is not mirrored',west!=east)
    check('landmark centers separated at least 500m',all(math.dist((a['x'],a['y']),(b['x'],b['y']))>=500 for i,a in enumerate(sites) for b in sites[i+1:]))
    check('5 industrial majors per side',all(sum(s['faction']==f and s['zone']=='industry' for s in sites)==5 for f in ('west','east')))
    check('reinforcement references valid and same faction',all(a in by_id and b in by_id and by_id[a]['faction']==by_id[b]['faction'] for a,b in plan['proposed_reinforcement_links']))
    routes=plan['proposed_routes']
    check('front and flank for each side',len(routes)==4 and {(r['faction'],r['kind']) for r in routes}=={(f,k) for f in ('west','east') for k in ('front','flank')})
    check('route points in map',all(abs(x)<6000 and abs(y)<6000 for r in routes for x,y in r['points']))
    check('routes terminate at representative landmark',all(r['points'][-1]==[by_id[('W' if r['faction']=='west' else 'E')+'01'][k] for k in ('x','y')] for r in routes))
    check('current layout unchanged from proposal source',hashlib.sha256((ROOT.parent/'layout.json').read_bytes()).hexdigest()==plan['source_layout_sha256'])
    check('proposal and confirmed counts agree',plan['confirmed_rules']['major_count_per_faction']==10)
    for mode,connected,active,expected in [('solo',0,False,False),('solo',0,True,True),('online',0,False,False),('online',1,False,True),('online',2,False,True)]:
        check(f'{mode} connected={connected} active={active}',may_recapture(mode,connected,active)==expected)
    check('online 1 -> 0 -> 1 pauses and resumes eligibility',[may_recapture('online',n) for n in (1,0,1)]==[True,False,True])
    for player,enemy in [('west','east'),('east','west')]:
        gates={s['id'] for s in sites if s['faction']==enemy and s['highway_gate']}
        check(f'{player} proposed gate set nonempty',len(gates)==3)
        occupied={s['id']:s['faction'] for s in sites}
        check(f'{player} initial highway neutral',highway_after_event('neutral',player,gates,occupied)=='neutral')
        for g in gates:occupied[g]=player
        check(f'{player} all enemy gates grants highway',highway_after_event('neutral',player,gates,occupied)==player)
        for lost in gates:
            changed=occupied|{lost:enemy}
            check(f'{player} losing {lost} neutralizes entire highway',highway_after_event(player,player,gates,changed)=='neutral')
        nongate=next(s['id'] for s in sites if s['faction']==enemy and not s['highway_gate'])
        check(f'{player} nongate loss does not change gate condition',highway_after_event(player,player,gates,occupied|{nongate:enemy})==player)
    check('tutorial protection explicitly ends at completion',plan['confirmed_rules']['tutorial_safe']=='until_tutorial_complete')
    report=dict(status='PASS' if all(c['passed'] for c in checks) else 'FAIL',
                scope='design manifest and independent Python rule examples only; no Unreal gameplay, physics, network, timers or persistence tested',
                total=len(checks),checks=checks,
                route_lengths_m={r['id']:round(sum(math.dist(a,b) for a,b in zip(r['points'],r['points'][1:])),2) for r in routes})
    path=ROOT/'design_check.json';path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    log('MODIFIED','Saved executable design check report',path)
    log('VERIFIED' if report['status']=='PASS' else 'VERIFY_FAILED','Ran verify_design.py',path,f"{report['status']}: {sum(c['passed'] for c in checks)}/{len(checks)} design checks")
    print(json.dumps({k:v for k,v in report.items() if k!='checks'},ensure_ascii=False))
    for c in checks:
        if not c['passed']:print('FAILED: '+c['name'])
    return 0 if report['status']=='PASS' else 1

if __name__=='__main__':raise SystemExit(run())
