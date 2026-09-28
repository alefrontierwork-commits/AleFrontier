from pathlib import Path

city_source=(Path(__file__).resolve().parent.parent/'city_lowpoly_20260928'/'build_city.py').read_text(encoding='utf-8')
exec(compile(city_source.split('def tower(')[0],'city_helpers','exec'))
random.seed(58)

for name,color in {'BrokenConcrete':(.31,.32,.30),'ConcreteEdge':(.51,.49,.43),'Soot':(.10,.105,.11),'Rust':(.28,.15,.09),'Dust':(.29,.265,.22)}.items():
    palette[name]=color
    mat=bpy.data.materials.new(name)
    mat.diffuse_color=(*color,1)
    mat.use_nodes=True
    mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*color,1)
    mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.93
    materials[name]=mat

def box(name,loc,size,mat,rz=0,bevel=0):
    # Direct mesh construction avoids an editor-wide dependency update per fragment.
    sx,sy,sz=(v/2 for v in size)
    vertices=[(-sx,-sy,-sz),(sx,-sy,-sz),(sx,sy,-sz),(-sx,sy,-sz),(-sx,-sy,sz),(sx,-sy,sz),(sx,sy,sz),(-sx,sy,sz)]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    obj.location=loc
    obj.rotation_euler.z=math.radians(rz)
    return finish(obj,name,mat)

def cylinder(name,loc,radius,depth,mat,vertices=8):
    n=vertices
    coords=[(radius*math.cos(math.tau*i/n),radius*math.sin(math.tau*i/n),z) for z in (-depth/2,depth/2) for i in range(n)]
    faces=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(coords,[],faces)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    obj.location=loc
    return finish(obj,name,mat)

def prism(name,points,z,thickness,mat):
    n=len(points)
    vertices=[(x,y,z) for x,y in points]+[(x,y,z+thickness) for x,y in points]
    faces=[tuple(reversed(range(n))),tuple(range(n,n*2))]
    faces += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(vertices,[],faces)
    mesh.update()
    obj=bpy.data.objects.new(name,mesh)
    scene.collection.objects.link(obj)
    return finish(obj,name,mat)

def collapsed_tower(name,x,y,w,d):
    debris_rng=random.Random(name+'_flattened')
    box(name+'_CollapsedFoundation',(x,y,.32),(w,d,.64),'Soot')
    for i in range(32):
        px=x+debris_rng.uniform(-w*.39,w*.39)
        py=y+debris_rng.uniform(-d*.4,d*.4)
        piece=box(name+'_GroundSlab_%02d'%i,(px,py,debris_rng.uniform(.5,1.15)),(debris_rng.uniform(2,4.5),debris_rng.uniform(1.3,3.3),debris_rng.uniform(.25,.55)),debris_rng.choice(['ConcreteEdge','BrokenConcrete','Dust']),debris_rng.uniform(-60,60))
        piece.rotation_euler.x=debris_rng.uniform(-.18,.18)
        piece.rotation_euler.y=debris_rng.uniform(-.18,.18)
    for i,(dx,dy) in enumerate([(-w*.42,-d*.4),(w*.42,d*.4),(-w*.42,d*.4)]):
        box(name+'_ColumnStump_%s'%i,(x+dx,y+dy,.7),(.55,.55,1.4),'BrokenConcrete')
        cylinder(name+'_Rebar_%s'%i,(x+dx,y+dy,1.65),.04,.5,'Rust',5)

def tower(name,x,y,w,d,h,style):
    if -20<=y<=25:
        collapsed_tower(name,x,y,w,d)
        tower_info.append({'name':name,'x':x,'y':y,'height_m':2.2,'original_height_m':h,'damaged':True,'fully_collapsed':True})
        return
    if style in (2,5,10,14):
        h*=.44
    floors=max(3,int(h/3.6))
    box(name+'_SealedBase',(x,y,1.6),(w+1,d+1,3.2),'Soot',bevel=.15)
    # Exposed, irregular floor plates create actual missing building volumes.
    for floor in range(floors):
        z=3.2+floor*3.6
        upper=floor/max(1,floors-1)
        cut=w*(.10+upper*.48+random.uniform(-.04,.06))
        xmin,xmax=x-w/2,x+w/2
        ymin,ymax=y-d/2,y+d/2
        points=[(xmin,ymin),(xmax-cut,ymin),(xmax-cut,ymin+cut*.75),(xmax,ymin+cut*.75),(xmax,ymax),(xmin,ymax)]
        prism(name+'_BrokenSlab_%02d'%floor,points,z,.32,'ConcreteEdge')
        for dx,dy in [(-w/2,-d/2),(-w/2,d/2),(w/2,d/2),(0,d/2),(0,0)]:
            if upper>.6 and random.random()<.25:
                continue
            height=3.6 if floor<floors-1 else random.uniform(.7,3)
            box(name+'_Column',(x+dx,y+dy,z+height/2),(.48,.48,height),'BrokenConcrete')
            if floor==floors-1:
                for offset in (-.13,.13):
                    rod=cylinder(name+'_ExposedRebar',(x+dx+offset,y+dy,z+height+.45),.035,.9,'Rust',5)
                    rod.rotation_euler.y=random.uniform(-.3,.3)
        # Facade islands survive between destroyed bays, not an intact box behind holes.
        for bay in range(4):
            px=x-w/2+w*(bay+.5)/4
            keep=(random.random()>.24+upper*.28)
            if keep and px<xmax-cut-.5:
                box(name+'_FrontFacade',(px,ymin-.04,z+1.8),(w/4-.2,.24,3.1),'Glass' if bay%2 else 'Facade')
                box(name+'_FrontFrame',(px,ymin-.19,z+.55),(w/4-.2,.12,.18),'BrokenConcrete')
            if random.random()>.2+upper*.25:
                box(name+'_BackFacade',(px,ymax+.04,z+1.8),(w/4-.2,.24,3.1),'GlassLight')
        for bay in range(5):
            py=y-d/2+d*(bay+.5)/5
            if random.random()>.25+upper*.27:
                box(name+'_LeftFacade',(xmin-.04,py,z+1.8),(.24,d/5-.18,3.1),'Ivory' if bay%3==0 else 'Glass')
            if py>ymin+cut*.75 and random.random()>.32+upper*.3:
                box(name+'_RightFacade',(xmax+.04,py,z+1.8),(.24,d/5-.18,3.1),'GlassLight')
    top=3.2+floors*3.6
    # Sheared upper wall shards and damaged rooftop machinery.
    for j in range(3):
        shard=box(name+'_RoofFragment',(x-w*.35+j*w*.22,y+d*.3,top-.5),(w*.2,.45,random.uniform(2,5)),'BrokenConcrete')
        shard.rotation_euler.y=random.uniform(-.35,.35)
    box(name+'_RoofDebris',(x-w*.2,y,top-1.8),(w*.35,d*.25,1.1),'DarkMetal',rz=25)
    tower_info.append({'name':name,'x':x,'y':y,'height_m':top,'original_height_m':h,'damaged':True})

# Reuse the authored city layout and prop definitions, stopping before export.
layout=city_source[city_source.index('# Layered skyline:'):city_source.index('suffix=base')]
exec(compile(layout,'city_layout','exec'))

current='CollapseBarriers'
closures=[]
def collapse(name,x,y,width,depth,yaw=0,height=5):
    # A connected angular solid core keeps rubble gaps from opening an unintended route.
    pts=[(-width/2,-depth/2),(-width*.15,-depth*.58),(width/2,-depth*.42),(width*.53,depth*.25),(width*.30,depth*.55),(-width/2,depth*.42)]
    a=math.radians(yaw)
    world=[(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)) for px,py in pts]
    core=prism(name+'_RubbleCore',world,0,height,'Dust')
    for i in range(11):
        px=random.uniform(-width*.42,width*.42)
        py=random.uniform(-depth*.38,depth*.38)
        wx=x+px*math.cos(a)-py*math.sin(a)
        wy=y+px*math.sin(a)+py*math.cos(a)
        block=box(name+'_CollapsedFloor',(wx,wy,height+random.uniform(-.7,.8)),(random.uniform(3,7),random.uniform(2,4),random.uniform(.4,1.1)),random.choice(['ConcreteEdge','BrokenConcrete']),random.uniform(-50,50)+yaw)
        block.rotation_euler.x=random.uniform(-.55,.55)
        block.rotation_euler.y=random.uniform(-.45,.45)
    for i in range(5):
        px=random.uniform(-width*.35,width*.35)
        py=random.uniform(-depth*.3,depth*.3)
        column=box(name+'_FallenColumn',(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a),height+1),(.6,.6,random.uniform(4,8)),'BrokenConcrete')
        column.rotation_euler=(random.uniform(.55,1.2),random.uniform(-.6,.6),a+random.uniform(-1,1))
    closures.append({'name':name,'center_m':[x,y],'width_m':width,'depth_m':depth,'yaw':yaw,'solid_height_m':height})

# Close terminal streets and back alleys. Reinforcement approach corridors stop at rubble.
collapse('NorthStreetClosed',0,48,37,8,0,6)
collapse('EastNorthClosed',49,34,18,10,90,6)
collapse('EastSouthClosed',49,-31,18,10,90,5)
collapse('WestNorthClosed',-49,34,18,10,90,6)
for x in (-39,39):
    for y in (-39,23,44):
        collapse('Alley_%s_%s'%(x,y),x,y,7,7,0,4.5)
# Continuous perimeter rubble. The south entry and southwest exit remain open.
for x in (-59,59):
    spans=[(-70,-38),(-24,70)] if x<0 else [(-70,70)]
    for lo,hi in spans:
        pieces=math.ceil((hi-lo)/16)
        step=(hi-lo)/pieces
        for j in range(pieces):
            collapse('Edge_%s_%s_%s'%(x,lo,j),x,lo+(j+.5)*step,step+1,5,90,4.8)
for y,spans in [(70,[(-61,61)]),(-70,[(-61,-8),(8,61)])]:
    for lo,hi in spans:
        pieces=math.ceil((hi-lo)/17)
        step=(hi-lo)/pieces
        for j in range(pieces):
            collapse('End_%s_%s_%s'%(y,lo,j),lo+(j+.5)*step,y,step+1,5,0,4.5)

current='RubbleDetails'
for i in range(100):
    # Debris hugs buildings; the center lane and objective remain legible.
    x=random.choice([-1,1])*random.uniform(18.7,22)
    y=random.uniform(-66,65)
    if abs(y+31)<9 or abs(y-34)<9:
        continue
    shard=box('StreetRubble_%03d'%i,(x,y,random.uniform(.15,.5)),(random.uniform(.4,1.5),random.uniform(.4,1.2),random.uniform(.2,.7)),random.choice(['ConcreteEdge','BrokenConcrete','Soot']),random.uniform(-90,90))
    shard.rotation_euler.y=random.uniform(-.5,.5)

# Actual mesh ray queries check continuous clearance along a planned main route
# and closure coverage at standing torso height. This is not controller playtesting.
from mathutils.bvhtree import BVHTree
bpy.context.view_layer.update()
verts=[]
faces=[]
for obj in [o for o in scene.objects if o.type=='MESH']:
    start=len(verts)
    verts.extend(obj.matrix_world@v.co for v in obj.data.vertices)
    faces.extend(tuple(start+i for i in p.vertices) for p in obj.data.polygons)
tree=BVHTree.FromPolygons(verts,faces)
route=[(0,-68),(0,-46),(2,-40),(2,-17),(2,-7),(3,-4),(3,0)]
exit_route=[(3,0),(2,-7),(2,-17),(2,-31),(-15,-31),(-25,-31),(-43,-31),(-59,-31)]
route_results=[]
for name,points in [('entry_to_relay',route),('relay_to_exit',exit_route)]:
    for start,end in zip(points,points[1:]):
        delta=Vector((end[0]-start[0],end[1]-start[1],0))
        direction=delta.normalized()
        normal=Vector((-direction.y,direction.x,0))
        for offset in (-.45,0,.45):
            origin=Vector((*start,1.3))+normal*offset
            hit=tree.ray_cast(origin,direction,delta.length)
            route_results.append({'route':name,'start':start,'end':end,'offset':offset,'clear':hit[0] is None})
closure_results=[]
for info in closures:
    a=math.radians(info['yaw'])
    tangent=Vector((math.cos(a),math.sin(a),0))
    normal=Vector((-math.sin(a),math.cos(a),0))
    for t in (-.38,-.19,0,.19,.38):
        origin=Vector((*info['center_m'],1.3))+tangent*(info['width_m']*t)-normal*(info['depth_m']+2)
        hit=tree.ray_cast(origin,normal,info['depth_m']*2+4)
        closure_results.append({'barrier':info['name'],'offset':t,'blocked':hit[0] is not None})
(ROOT/'evidence'/'routes.json').write_text(json.dumps({'status':'PASS' if all(x['clear'] for x in route_results) and all(x['blocked'] for x in closure_results) else 'FAIL','route_checks':route_results,'closure_checks':closure_results,'scope':'mesh rays at 1.3m; not capsule movement or navigation simulation'},indent=2))

suffix=city_source[city_source.index('suffix=base'):]
suffix=suffix.replace("'Downtown_LowPoly.blend'","'Ruined_Downtown.blend'")
exec(compile(suffix,'ruined_export','exec'))
(ROOT/'evidence'/'collapse_layout.json').write_text(json.dumps({'closures':closures,'tower_count':len(tower_info),'gameplay':'not implemented'},indent=2))
