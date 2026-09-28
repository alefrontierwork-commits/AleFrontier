"""Non-destructive industrial art pass over the existing Outant graybox."""
import json
import math
import os
import traceback
import unreal

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT = os.path.join(ROOT, 'Saved', 'BuildReports', 'power_facility.json')
BASE = '/Game/Outant/Maps/L_Outant_Blockout'
MAP = '/Game/PowerFacility/Maps/L_PowerFacility'
ASSET = '/Game/PowerFacility'
A = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
L = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
EL = unreal.EditorAssetLibrary
M = {}
NAMES = []


def stage(message):
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    with open(os.path.join(os.path.dirname(REPORT), 'stages.txt'), 'a', encoding='utf-8') as f:
        f.write(message + '\n')
    unreal.log('POWER_STAGE ' + message)


def material(name, rgb, metal=0.0, emission=0.0):
    path = ASSET + '/Materials/' + name
    existing = EL.load_asset(path) if EL.does_asset_exist(path) else None
    if existing:
        return existing
    mat = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        name, ASSET + '/Materials', unreal.Material, unreal.MaterialFactoryNew())
    ed = unreal.MaterialEditingLibrary
    c = ed.create_material_expression(mat, unreal.MaterialExpressionConstant3Vector, -350, 0)
    c.set_editor_property('constant', unreal.LinearColor(*rgb, 1))
    ed.connect_material_property(c, '', unreal.MaterialProperty.MP_BASE_COLOR)
    for label, value, prop in [('rough', .74, unreal.MaterialProperty.MP_ROUGHNESS),
                               ('metal', metal, unreal.MaterialProperty.MP_METALLIC)]:
        n = ed.create_material_expression(mat, unreal.MaterialExpressionConstant, -350, 180)
        n.set_editor_property('r', value)
        ed.connect_material_property(n, '', prop)
    if emission:
        n = ed.create_material_expression(mat, unreal.MaterialExpressionConstant3Vector, -350, 360)
        n.set_editor_property('constant', unreal.LinearColor(*(v * emission for v in rgb), 1))
        ed.connect_material_property(n, '', unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    ed.recompile_material(mat)
    EL.save_loaded_asset(mat)
    return mat


def mesh(name, shape, loc, scale, mat, rot=None, collision=True):
    asset = EL.load_asset('/Engine/BasicShapes/' + shape + '.' + shape)
    actor = A.spawn_actor_from_object(asset, unreal.Vector(*loc), rot or unreal.Rotator())
    actor.set_actor_label('PF_' + name)
    actor.set_folder_path('PowerFacility/' + name.split('_')[0])
    actor.set_actor_scale3d(unreal.Vector(*scale))
    comp = actor.get_component_by_class(unreal.StaticMeshComponent)
    comp.set_material(0, M[mat])
    comp.set_editor_property('mobility', unreal.ComponentMobility.STATIC)
    if collision:
        comp.set_collision_profile_name('BlockAll')
    else:
        comp.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    NAMES.append(actor.get_actor_label())
    return actor


def box(name, loc, size, mat, yaw=0, collision=True):
    return mesh(name, 'Cube', loc, [s / 100 for s in size], mat,
                unreal.Rotator(yaw=yaw), collision)


def cyl(name, loc, radius, height, mat, rot=None, collision=True):
    return mesh(name, 'Cylinder', loc, (radius / 50, radius / 50, height / 100), mat, rot, collision)


def pipe(name, start, end, radius, mat='pipe', collars=True):
    delta = [end[i] - start[i] for i in range(3)]
    length = math.sqrt(sum(v*v for v in delta))
    if length == 0:
        raise ValueError('Pipe endpoints coincide')
    rotation = unreal.MathLibrary.make_rot_from_z(unreal.Vector(*delta))
    mid = [(start[i] + end[i]) / 2 for i in range(3)]
    actor = cyl(name, mid, radius, length, mat, rotation)
    if collars:
        for j, t in enumerate((.05, .5, .95)):
            pos = [start[i] + delta[i] * t for i in range(3)]
            cyl(name + '_Flange' + str(j), pos, radius * 1.2, 25, 'steel', rotation)
    return actor


def rail(name, start, end, base):
    # Small rail elements keep the original broad route footprint visible.
    x1, y1 = start
    x2, y2 = end
    length = math.hypot(x2-x1, y2-y1)
    count = max(1, math.ceil(length / 450))
    for i in range(count+1):
        t = i / count
        box(name+'_Post'+str(i), (x1+(x2-x1)*t, y1+(y2-y1)*t, base+65), (18,18,130), 'yellow')
    for height in (55,125):
        pipe(name+'_Rail'+str(height), (x1,y1,base+height), (x2,y2,base+height), 10, 'yellow', False)


def sign(name, text, loc, width=700, height=220, color='orange', size=110):
    box(name+'_Panel', loc, (width,25,height), color)
    actor=A.spawn_actor_from_class(unreal.TextRenderActor, unreal.Vector(loc[0],loc[1]-16,loc[2]-size*.45), unreal.Rotator(yaw=-90))
    actor.set_actor_label('PF_'+name+'_Text')
    actor.set_folder_path('PowerFacility/Signs')
    c=actor.get_component_by_class(unreal.TextRenderComponent)
    c.set_text(text)
    c.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
    c.set_world_size(size)
    c.set_text_render_color(unreal.Color(235,240,232,255))


def cooling_tower(name, x, y, scale=1):
    # Sixteen tapered wall panels per course make an open faceted shell.
    # Every panel is a saved engine mesh actor, editable without custom plugins.
    rings=[(0,820),(500,730),(1300,570),(2200,500),(3100,560),(3650,680)]
    for k in range(len(rings)-1):
        z0,r0=rings[k]; z1,r1=rings[k+1]
        z0=z0*scale+200;z1=z1*scale+200;r0*=scale;r1*=scale
        for i in range(16):
            angle=2*math.pi*i/16
            middle=(r0+r1)/2
            slant=math.hypot(z1-z0,r1-r0)
            # Tangent X, sloping shell Z; overlap slightly to avoid light leaks.
            rotation=unreal.Rotator(pitch=0,yaw=math.degrees(angle)+90,
                                    roll=-math.degrees(math.atan2(r1-r0,z1-z0)))
            mesh(name+'_Shell_%d_%02d'%(k,i),'Cube',
                 (x+middle*math.cos(angle),y+middle*math.sin(angle),(z0+z1)/2),
                 (2*max(r0,r1)*math.tan(math.pi/16)/100, .5*scale, slant/100),
                 'concrete' if k != 4 else 'chalk',rotation)
    cyl(name+'_DarkInterior',(x,y,450),560*scale,40,'dark')
    for i in range(12):
        angle=2*math.pi*i/12
        box(name+'_Foot'+str(i),(x+740*scale*math.cos(angle),y+740*scale*math.sin(angle),180),
            (95*scale,95*scale,360),'steel')
    sign(name+'_ID',name[-2:],(x,y-800*scale,750),450,280,'teal',160)


def camera(name, position, target, fov):
    pos=unreal.Vector(*position)
    actor=A.spawn_actor_from_class(unreal.CameraActor,pos,
        unreal.MathLibrary.find_look_at_rotation(pos,unreal.Vector(*target)))
    actor.set_actor_label(name)
    c=actor.get_component_by_class(unreal.CameraComponent)
    c.set_editor_property('field_of_view',fov)
    settings=c.get_editor_property('post_process_settings')
    settings.set_editor_property('override_auto_exposure_method',True)
    settings.set_editor_property('auto_exposure_method',unreal.AutoExposureMethod.AEM_MANUAL)
    settings.set_editor_property('override_auto_exposure_bias',True)
    settings.set_editor_property('auto_exposure_bias',0.0)
    settings.set_editor_property('override_auto_exposure_apply_physical_camera_exposure',True)
    settings.set_editor_property('auto_exposure_apply_physical_camera_exposure',False)
    c.set_editor_property('post_process_settings',settings)
    return actor


def build():
    stage('Loading baseline')
    if not L.load_level(BASE):
        raise RuntimeError('Original map could not be loaded')
    EL.make_directory(ASSET+'/Maps')
    if not unreal.EditorLoadingAndSavingUtils.save_map(unreal.EditorLevelLibrary.get_editor_world(),MAP):
        raise RuntimeError('Could not save separate map')
    if not L.load_level(MAP):
        raise RuntimeError('Could not switch editing world to separate map')
    for key,rgb,metal,glow in [
        ('concrete',(.31,.36,.35),0,0),('chalk',(.66,.69,.61),0,0),
        ('steel',(.055,.105,.12),.65,0),('dark',(.022,.035,.04),.15,0),
        ('floor',(.12,.17,.18),.15,0),('teal',(.025,.25,.27),.4,0),
        ('pipe',(.055,.30,.32),.6,0),('orange',(.8,.19,.035),.2,0),
        ('yellow',(.95,.56,.07),.25,0),('water',(.025,.14,.16),.35,0),
        ('rock',(.085,.12,.115),0,0),('glass',(.1,.45,.47),.5,.3),
        ('light',(.65,.9,1),0,3),('red',(.45,.055,.03),.1,0)]:
        M[key]=material('M_PF_'+key,rgb,metal,glow)
    stage('Materials ready; replacing baseline environment')
    original=list(A.get_all_level_actors())
    removed=[]
    for actor in original:
        name=actor.get_actor_label()
        if name.startswith(('ENV_Cliff','LABEL_','D_Machine','CAM_')) or name in ('E_MainBuilding','E_Door','E_ObjectiveMarker'):
            removed.append(name);A.destroy_actor(actor);continue
        comp=actor.get_component_by_class(unreal.StaticMeshComponent)
        if not comp:
            continue
        key='floor'
        if name.startswith('ENV_Water'):key='water'
        elif name.startswith('ENV_'):key='rock'
        elif 'Rail' in name or 'Wall' in name:key='concrete'
        elif name.startswith('C1'):key='steel'
        elif name.startswith('C2'):key='teal'
        elif 'Cover' in name or 'Crate' in name:key='orange'
        elif name.startswith('ENEMY_'):key='red'
        elif 'Control' in name or 'Shortcut' in name:key='yellow'
        comp.set_material(0,M[key])
    stage('Building civil works and cooling towers')
    # Concrete foundations replace floating cliff cubes with built civil works.
    box('Civil_RearApron',(0,4650,-20),(11200,3000,400),'concrete')
    box('Civil_WestRetaining',(-4120,-500,-50),(1000,9700,600),'concrete')
    box('Civil_EastRetaining',(4200,-500,-150),(1300,9700,600),'concrete')
    box('Civil_WaterBed',(0,0,-430),(22000,24000,40),'water',collision=False)
    # Large rear silhouettes leave the central objective visible from the approach.
    cooling_tower('Cooling_CT01',-4000,4800,1.12)
    cooling_tower('Cooling_CT02',3800,5000,.94)
    stage('Building control facility')
    # Goal building: glazed operations deck, ribbed switchgear hall, orange tower.
    box('Control_MainHall',(0,3980,1230),(3550,1300,1020),'chalk')
    box('Control_Skirting',(0,3320,840),(3550,80,230),'teal')
    box('Control_WindowBand',(0,3315,1430),(3300,35,280),'glass')
    for x in range(-1500,1600,300):
        box('Control_Mullion'+str(x),(x,3285,1430),(22,50,320),'steel')
    box('Control_Roof',(0,3980,1780),(3800,1550,100),'steel')
    for x in (-1400,-700,0,700,1400):
        box('Control_RoofVent'+str(x),(x,4100,1940),(340,520,240),'teal')
        for y in range(3900,4350,90):
            box('Control_VentSlat%d_%d'%(x,y),(x,y,2065),(320,25,15),'dark')
    box('Control_Tower',(1550,4100,2250),(680,800,2450),'orange')
    box('Control_TowerCap',(1550,4100,3510),(900,980,90),'steel')
    box('Control_TowerGlass',(1550,3685,2990),(540,25,410),'glass')
    pipe('Control_Antenna',(1550,4100,3550),(1550,4100,4400),18,'steel',False)
    sign('Control_Title','NORTH / POWER',(0,3260,1720),1850,210,'steel',125)
    sign('Control_TowerID','07',(1550,3680,2310),550,450,'orange',265)
    sign('Control_Goal','CONTROL',(1350,2820,1170),550,160,'teal',80)
    stage('Building turbine yard and service routes')
    # Open turbine yard: two horizontal generator housings with ribs and frames.
    for unit,(x,y) in enumerate(((-750,-350),(700,550)),1):
        pre='Turbine_Unit%d'%unit
        box(pre+'_Plinth',(x,y,385),(700,1450,170),'concrete')
        rot=unreal.Rotator(pitch=90)
        cyl(pre+'_Body',(x,y,690),260,1100,'teal',rot)
        for offset in (-500,-350,0,350,500):
            cyl(pre+'_Ring'+str(offset),(x+offset,y,690),285,35,'steel',rot)
        box(pre+'_Alternator',(x+650,y,620),(380,430,520),'orange')
        pipe(pre+'_SteamIn',(x,y,900),(x,y,1500),105)
        pipe(pre+'_SteamElbow',(x,y,1500),(x-450,y,1500),105)
        sign(pre+'_Plate','T-%02d'%unit,(x,y-310,570),390,140,'steel',85)
    # Industrial gantry frames flank the arena; high beams clear all routes.
    for y in (-1200,1350):
        for x in (-2000,2000):
            box('Gantry_Column%d_%d'%(x,y),(x,y,1450),(90,90,2300),'orange')
            box('Gantry_Foot%d_%d'%(x,y),(x,y,380),(220,220,160),'steel')
        box('Gantry_Crossbeam'+str(y),(0,y,2600),(4180,140,190),'orange')
        box('Gantry_DarkWeb'+str(y),(0,y-76,2600),(4100,10,70),'steel')
    for x in (-1900,1900):
        box('Gantry_LongBeam'+str(x),(x,75,2650),(110,2800,120),'steel')
    # West elevated service route: actual rails, supporting bents and edge paint.
    for y in range(-2900,2200,650):
        box('Service_Bent'+str(y),(-3050,y,230),(870,100,650),'steel')
        box('Service_EdgeL'+str(y),(-3410,y,607),(40,580,10),'yellow',collision=False)
        box('Service_EdgeR'+str(y),(-2690,y,607),(40,580,10),'yellow',collision=False)
    rail('Service_WestRail',(-3460,-3000),(-3460,2100),600)
    pipe('Service_SteamMain',(-3900,-3600,1150),(-3900,3200,1150),135)
    for y in (-2700,-900,900,2600):
        box('Service_PipeSupport'+str(y),(-3900,y,550),(110,180,1100),'steel')
    # East low channel: pipe banks outside the existing walkable corridor.
    for i,x in enumerate((3690,4040)):
        pipe('Cooling_Main'+str(i),(x,-3900,440),(x,3050,440),130)
        pipe('Cooling_Riser'+str(i),(x,3050,440),(x,3050,1750),130)
    for y in (-2600,-650,1650):
        for x in (3600,4130):
            box('Cooling_Support%d_%d'%(x,y),(x,y,140),(100,200,600),'steel')
        box('Cooling_Rack'+str(y),(3850,y,170),(900,140,140),'steel')
    # Intake tanks on the outer south-east corner.
    for i,(x,y) in enumerate(((4350,-4250),(4350,-5550))):
        cyl('Tank_%d'%i,(x,y,430),440,1300,'chalk')
        cyl('Tank_%d_Rim'%i,(x,y,1080),460,80,'steel')
        cyl('Tank_%d_Band'%i,(x,y,480),449,210,'teal')
        pipe('Tank_%d_Feed'%i,(x-400,y,420),(3600,y,420),95)
    # Arrival gate and small pump buildings break the empty forecourt silhouette.
    for x in (-930,930):
        box('Entry_GatePost'+str(x),(x,-5800,560),(180,220,1120),'steel')
    box('Entry_GateLintel',(0,-5800,1160),(2100,250,200),'orange')
    sign('Entry_Name','NORTH STATION',(0,-5940,1170),1800,180,'steel',105)
    for side in (-1,1):
        x=side*1420
        box('Entry_PumpHouse'+str(side),(x,-4350,380),(650,520,720),'chalk')
        box('Entry_PumpRoof'+str(side),(x,-4350,760),(750,620,80),'steel')
        box('Entry_PumpDoor'+str(side),(x,-4620,300),(260,25,520),'teal')
    for y in range(-6800,-4550,400):
        box('Entry_Lane'+str(y),(0,y,46),(25,180,8),'yellow',collision=False)
    sign('Service_Wayfinding','01 / SERVICE',(-2750,-2800,1050),700,200,'orange',90)
    sign('Cooling_Wayfinding','02 / COOLING',(2930,-2630,490),700,200,'teal',85)
    # Safety markings over existing cover maintain cover collision footprints.
    for actor in list(A.get_all_level_actors()):
        name=actor.get_actor_label()
        if name.startswith(('B_Cover','D_Cover')):
            pos=actor.get_actor_location();scale=actor.get_actor_scale3d()
            box('Safety_'+name,(pos.x,pos.y,pos.z+scale.z*50+3),(scale.x*100,scale.y*100,6),'yellow',
                actor.get_actor_rotation().yaw,False)
    # Daylight with cool shaded surfaces and a warm sun.
    for actor in A.get_all_level_actors():
        sun=actor.get_component_by_class(unreal.DirectionalLightComponent)
        if sun:
            sun.set_editor_property('intensity',4.0)
            actor.set_actor_rotation(unreal.Rotator(pitch=-42,yaw=-35),False)
        sky=actor.get_component_by_class(unreal.SkyLightComponent)
        if sky:
            sky.set_editor_property('intensity',1.1)
    stage('Setting cameras')
    cameras=[camera('CAM_PF_Overview',(-12500,-16200,12500),(0,-300,1200),52),
             camera('CAM_PF_Entry',(0,-7000,330),(0,2300,1200),75),
             camera('CAM_PF_Turbine',(-2300,-2050,1200),(500,1600,1250),75),
             camera('CAM_PF_Cooling',(3050,-2550,190),(3600,2000,1100),75)]
    unreal.EditorLevelLibrary.set_level_viewport_camera_info(cameras[0].get_actor_location(),cameras[0].get_actor_rotation())
    stage('Saving completed geometry')
    if not L.save_current_level():
        raise RuntimeError('Saving industrial map failed')
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True,True)
    stage('Reloading map for verification')
    if not L.load_level(MAP):
        raise RuntimeError('Reloading industrial map failed')
    labels=[actor.get_actor_label() for actor in A.get_all_level_actors()]
    checks={'map_reloaded':True,'generated_actors_present':all(n in labels for n in NAMES),
            'player_start_preserved':'PlayerStart_PublicPrototype' in labels,
            'dummy_count':sum(n.startswith('ENEMY_') for n in labels),
            'cameras':sum(n.startswith('CAM_PF_') for n in labels)}
    if not checks['generated_actors_present'] or not checks['player_start_preserved'] or checks['dummy_count']!=12:
        raise RuntimeError('Scene preservation checks failed: '+str(checks))
    os.makedirs(os.path.dirname(REPORT),exist_ok=True)
    with open(REPORT,'w',encoding='utf-8') as f:
        json.dump({'status':'PASS','map':MAP,'actor_count':len(labels),'new_mesh_actors':len(NAMES),
                   'checks':checks,'removed_baseline_actors':removed,
                   'scope':'Visual pass. Runtime movement and combat are not validated by this report.'},f,indent=2)
    unreal.log('POWER_FACILITY_BUILD_PASS '+str(checks))


try:
    build()
except Exception:
    os.makedirs(os.path.dirname(REPORT),exist_ok=True)
    with open(REPORT,'w',encoding='utf-8') as f:
        json.dump({'status':'FAIL','error':traceback.format_exc()},f,indent=2)
    raise
