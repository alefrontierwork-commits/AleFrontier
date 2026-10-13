import unreal,time,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
unreal.EditorPythonScripting.set_keep_python_script_alive(True)
assert L.load_level('/Game/TuningShop/Maps/L_ZeroIntel')
actors=list(A.get_all_level_actors())
old_guards=sum(a.actor_has_tag('IntelGuardSpawn') for a in actors if not a.get_actor_label().startswith('IntelDress_'))
assert old_guards==2,old_guards
for a in actors:
    if a.get_actor_label().startswith('IntelDress_'):A.destroy_actor(a)
lengths={'TunedCar':435,'RedCar':435,'PartsRack':300,'HydraulicLift':348,'DynoRollers':310,'Workbench':235,'RecordsTerminal':88,'ShippingCrate':130,'TireStack':92,'ToolCabinet':136,'AirCompressor':152,'EnginePallet':162,'ExhaustRack':218,'OilDrum':71,'EngineHoist':220}
counts={}
def prop(kind,x,y,yaw=0,visual=False):
    mesh=unreal.load_asset('/Game/TuningShop/Meshes/SM_'+kind)
    assert mesh,kind
    a=A.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,y,0));a.set_actor_label(f'IntelDress_{kind}_{len(created)}')
    c=a.static_mesh_component;c.set_static_mesh(mesh)
    for i,slot in enumerate(mesh.get_editor_property('static_materials')):
        mat=unreal.load_asset('/Game/TuningShop/Materials/M_'+str(slot.material_slot_name))
        if mat:c.set_material(i,mat)
    _,ext=a.get_actor_bounds(False)
    scale=lengths[kind]/(max(ext.x,ext.y)*2)
    a.set_actor_scale3d(unreal.Vector(scale,scale,scale));a.set_actor_rotation(unreal.Rotator(0,0,yaw),False)
    c.set_collision_profile_name('NoCollision' if visual else 'BlockAll')
    c.set_editor_property('can_ever_affect_navigation',not visual)
    if visual:a.set_actor_enable_collision(False)
    created.append(a);counts[kind]=counts.get(kind,0)+1
    return a
created=[]
# Perimeter dressing leaves the central 600 cm walking band and all thresholds clear.
placements=[
('TunedCar',-300,-470,0),('Workbench',-575,450,90),('ToolCabinet',-590,130,0),('TireStack',420,-600,0),('OilDrum',590,610,0),('ShippingCrate',-510,670,0),('AirCompressor',260,650,0),
('RedCar',1850,570,0),('HydraulicLift',1850,570,90),('Workbench',1730,-640,0),('ToolCabinet',2150,-630,0),('TireStack',1030,590,0),('OilDrum',1100,-580,0),('EngineHoist',2180,300,0),
('PartsRack',3510,620,0),('ExhaustRack',4440,610,0),('ToolCabinet',3360,-570,0),('AirCompressor',4630,510,0),('OilDrum',3340,500,0),('ShippingCrate',4640,-550,0),
('PartsRack',5570,-640,0),('ExhaustRack',6250,-400,90),('TireStack',6250,310,0),('Workbench',6220,60,90),('ToolCabinet',5030,-640,0),('ShippingCrate',6020,560,0),('OilDrum',6230,650,0),
('Workbench',5200,2080,0),('ToolCabinet',5000,1450,0),('TireStack',6210,2100,0),('AirCompressor',6140,1160,0),('OilDrum',5000,1130,0),('RecordsTerminal',5900,2110,0),('ExhaustRack',5120,1050,0),
('RedCar',4000,-2130,0),('DynoRollers',4000,-2130,0),('EngineHoist',4560,-2080,0),('PartsRack',3360,-1510,90),('Workbench',4620,-1420,90),('OilDrum',4520,-1040,0),('TireStack',3440,-1100,0),('ToolCabinet',4430,-2250,0)]
for kind,x,y,yaw in placements:prop(kind,x,y,yaw,kind in ('HydraulicLift','DynoRollers'))
# Fifteen ordinary enemies including three each in information 1 and preparation.
for i,(x,y) in enumerate([(3520,-270),(3650,300),(4400,300),(6080,220),(5500,-350),(5800,400),(6100,-150),(5300,1250),(5900,1450),(5400,1850),(1250,200),(1800,220),(2050,-350)]):
    a=A.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,y,0));a.set_actor_label('IntelDress_ExtraGuard_'+str(i));a.set_editor_property('tags',[unreal.Name('IntelGuardSpawn')]);a.set_actor_hidden_in_game(True);a.set_actor_enable_collision(False)
# Restore industrial floor and wall finishes from the previous workshop.
floor=unreal.load_asset('/Game/TuningShop/Materials/M_Visual_GarageConcrete')
wall=unreal.load_asset('/Game/TuningShop/Materials/M_Visual_WallSteel')
for a in A.get_all_level_actors():
    name=a.get_actor_label()
    if name=='EngineProp_1':a.set_actor_location(unreal.Vector(2250,650,0),False,False)
    if name.startswith('IntelFloor_') and floor:a.static_mesh_component.set_material(0,floor)
    if name.startswith(('WallH_','WallV_','Divider_','BossFrame_','SupportFrame_')) and wall:a.static_mesh_component.set_material(0,wall)
# Non-blocking hazard stripes mark work bays, without implying that the passage is a battle area.
cube=unreal.load_asset('/Engine/BasicShapes/Cube');hazard=unreal.load_asset('/Game/TuningShop/Materials/M_Visual_Hazard')
for idx,(x,y,w,d) in enumerate([(-300,-720,580,12),(-300,-220,580,12),(1850,360,580,12),(1850,745,580,12),(4000,-2350,580,12),(4000,-1940,580,12)]):
    a=A.spawn_actor_from_class(unreal.StaticMeshActor,unreal.Vector(x,y,2));a.set_actor_label('IntelDress_BayStripe_'+str(idx));c=a.static_mesh_component;c.set_static_mesh(cube);c.set_material(0,hazard);a.set_actor_scale3d(unreal.Vector(w/100,d/100,.04));c.set_collision_profile_name('NoCollision');c.set_editor_property('can_ever_affect_navigation',False);a.set_actor_enable_collision(False)
assert L.save_current_level()
started=time.monotonic()
def finish(dt):
    if time.monotonic()-started<12:return
    unreal.unregister_slate_post_tick_callback(handle)
    world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    unreal.SystemLibrary.execute_console_command(world,'RebuildNavigation')
    assert L.save_current_level()
    allactors=A.get_all_level_actors()
    guards=sum(a.actor_has_tag('IntelGuardSpawn') for a in allactors)
    bosses=sum(a.actor_has_tag('IntelBossSpawn') for a in allactors)
    assert guards==15 and bosses==1,(guards,bosses)
    report={'status':'PASS','ordinary_before':old_guards,'ordinary_after':guards,'bosses':bosses,'restored_props':len(created),'prop_types':counts,'actors':len(allactors)}
    (ROOT/'evidence/intel_dressing.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    unreal.SystemLibrary.quit_editor()
handle=unreal.register_slate_post_tick_callback(finish)

