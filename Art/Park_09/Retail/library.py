"""Local metric mesh and shader tools shared by these two scenes. Based on P08 C03."""
import bpy as b, bmesh, math, random, csv
from math import sin,cos,pi,radians as rad
from mathutils import Vector as V, Matrix as M
from pathlib import Path
path=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene
s.name=shop+' | Retail'
s.unit_settings.system='METRIC'
s.render.engine='CYCLES'
s.cycles.samples=8
s.cycles.use_denoising=False
s.cycles.max_bounces=3
s.cycles.diffuse_bounces=1
s.cycles.glossy_bounces=2
s.cycles.transparent_max_bounces=8
s.cycles.sample_clamp_indirect=5
s.render.resolution_x=560
s.render.resolution_y=350
s.render.resolution_percentage=100
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.36
s.world=b.data.worlds.new(shop+' | Preview sky')
s.world.use_nodes=True
bg=s.world.node_tree.nodes['Background']
bg.inputs[0].default_value=(.89,.94,1,1)
bg.inputs[1].default_value=.825
rng=random.Random(219 if sport else 321)
sections={}
def section(n):
    global group
    if n not in sections:
        sections[n]=b.data.collections.new(shop+' | '+n)
        s.collection.children.link(sections[n])
    group=sections[n]
def obj(name,data=None,p=(0,0,0),a=0,k=1):
    o=b.data.objects.new(shop+' '+name,data)
    group.objects.link(o)
    if data:o.parent=root
    o.location=p
    o.rotation_euler.z=rad(a)
    o.scale=(k,k,k)
    return o
section('00 Controls')
root=obj('Root')
root.name='CTRL '+shop
root.empty_display_size=.15
for key in ('Closed','Interior','Sign'):
    root[key]=float(key!="Closed")
    root.id_properties_ui(key).update(min=0.,max=1.,precision=3)
def drive(item,attr,prop,expr,i=-1):
    d=item.driver_add(attr,i).driver
    d.type='SCRIPTED'
    v=d.variables.new()
    v.name='x'
    v.type='SINGLE_PROP'
    v.targets[0].id=root
    v.targets[0].data_path='["'+prop+'"]'
    d.expression=expr
def col(value):
    return tuple(((int(value[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1.,)
def mat(name,base,rough=.5,metal=0,noise=None,light=None):
    m=b.data.materials.new(shop+' '+name)
    m.use_nodes=True
    m.diffuse_color=col(base)
    nodes=m.node_tree.nodes
    link=m.node_tree.links.new
    bs=nodes['Principled BSDF']
    inp=bs.inputs
    inp['Base Color'].default_value=col(base)
    inp['Roughness'].default_value=rough
    inp['Metallic'].default_value=metal
    if noise:
        alt,freq,amp=noise
        tc=nodes.new('ShaderNodeTexCoord');tc.location=(-1180,0)
        sc=nodes.new('ShaderNodeVectorMath');sc.operation='MULTIPLY';sc.location=(-970,0)
        sc.inputs[1].default_value=freq
        link(tc.outputs['Object'],sc.inputs[0])
        t=nodes.new('ShaderNodeTexNoise');t.location=(-760,0)
        t.inputs['Scale'].default_value=1
        t.inputs['Detail'].default_value=3.2
        t.inputs['Distortion'].default_value=.26
        link(sc.outputs[0],t.inputs['Vector'])
        ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-520,120)
        for e,c,v in zip(ramp.color_ramp.elements,(alt,base),(.3,.68)):
            e.position=v;e.color=col(c)
        link(t.outputs['Fac'],ramp.inputs[0]);link(ramp.outputs[0],inp['Base Color'])
        bump=nodes.new('ShaderNodeBump');bump.location=(-260,-150)
        bump.inputs['Strength'].default_value=.36
        bump.inputs['Distance'].default_value=amp
        link(t.outputs['Fac'],bump.inputs['Height']);link(bump.outputs[0],inp['Normal'])
    if light:
        k,energy=light
        inp['Emission Color'].default_value=col(base)
        drive(inp['Emission Strength'],'default_value',k,f'x*{energy}')
    return m
lime=mat('Shell limestone','ebdebf',.49,noise=('c6b7a3',(2.7,3.1,3),.004))
tile=mat('Honed porcelain','c9b99f',.27,noise=('a99f92',(1.7,1.8,2),.001))
oak=mat('Oak quarter cut','aa7851',.41,noise=('5e3926',(33,33,1.5),.002))
nut=mat('Smoked ash','553824',.33,noise=('241711',(41,43,2.7),.002))
suede=mat('Clay suede','bd5b35',.7,noise=('9e4827',(16,16,16),.002))
cream=mat('Pale oak','e1c6a0',.41,noise=('b18e66',(36,38,2),.001))
bronze=mat('Patinated bronze','71523d',.36,.72)
brass=mat('Champagne','d4a869',.27,.8)
iron=mat('Graphite','332f2c',.32,.47)
sat=mat('Anodised','aba9a4',.28,.76)
shut=mat('Shutter bronze','816756',.34,.53)
rubber=mat('Rubber','181714',.62)
black=mat('Enamel','25201d',.26)
snow=mat('Eggshell','f3ebdb',.48)
tag=mat('Recycled card','ccad7a',.75)
red=mat('Flame orange','ed631e',.28)
dove=mat('Pebble ABS','d7c9ae',.25,.16)
blue=mat('Tidal ABS','314854',.22,.24)
moss=mat('Olive ABS','697461',.32,.16)
wine=mat('Burnished ABS','944332',.26,.18)
alu=mat('Silver ABS','969694',.25,.38)
hide=mat('Saddle calfskin','a7522a',.37,noise=('864021',(215,215,215),.001))
hide2=mat('Oxblood calfskin','633026',.33,noise=('4a2019',(240,240,240),.001))
hide3=mat('Black calfskin','302a25',.32,noise=('171412',(210,210,210),.001))
canvas=mat('Canvas flax','bd9c72',.8,noise=('8d7654',(380,380,120),.0014))
olive=mat('Canvas olive','5e6553',.8,noise=('3d4336',(380,380,120),.0016))
indigo=mat('Canvas indigo','36485d',.77,noise=('20293a',(380,380,120),.0016))
led=mat('Interior LED','e1f3ff' if sport else 'ffe2be',light=('Interior',5.5))
logo=mat('Fascia opal','d4fc57' if sport else 'fff2cd',light=('Sign',3.9))
glass=mat('Display glass','e9faff',.13,.5)
ns=glass.node_tree.nodes;link=glass.node_tree.links.new
mix=ns.new('ShaderNodeMixShader');mix.location=(290,90)
clear=ns.new('ShaderNodeBsdfTransparent');clear.location=(0,300)
clear.inputs[0].default_value=(.96,.99,.99,1)
mix.inputs[0].default_value=.023
link(clear.outputs[0],mix.inputs[1]);link(ns['Principled BSDF'].outputs[0],mix.inputs[2])
ns['Material Output'].location=(520,120)
link(mix.outputs[0],ns['Material Output'].inputs[0])
# Assemble each reusable SKU in one local mesh. Repeated products share mesh datablocks.
cache={}
def reset():
    global verts,faces,slots,indices
    verts=[];faces=[];slots=[];indices=[]
reset()
def add(v,f,m):
    i=len(verts);verts.extend(v);faces.extend(tuple(j+i for j in face) for face in f)
    if m not in slots:slots.append(m)
    indices.extend([slots.index(m)]*len(f))
def mesh(name):
    me=b.data.meshes.new(shop+' '+name)
    me.from_pydata(verts,[],faces)
    for m in slots:me.materials.append(m)
    me.polygons.foreach_set('material_index',indices)
    me.update()
    reset()
    return me
def finish(name,p=(0,0,0),a=0,k=1):
    return obj(name,mesh(name),p,a,k)
def box(x,y,z,w,d,h,m,r=0,turn=0,n=2):
    key=(w,d,h,r,n)
    if key not in cache:
        bm=bmesh.new()
        bmesh.ops.create_cube(bm,size=1)
        bmesh.ops.scale(bm,vec=(w,d,h),verts=list(bm.verts))
        if r:bmesh.ops.bevel(bm,geom=list(bm.edges),offset=min(r,.489*min(w,d,h)),segments=n,affect='EDGES',profile=.5)
        bm.verts.index_update()
        cache[key]=([tuple(p.co) for p in bm.verts],[tuple(q.index for q in f.verts) for f in bm.faces])
        bm.free()
    v,f=cache[key]
    co=cos(rad(turn));si=sin(rad(turn))
    add([(x+a*co-bb*si,y+a*si+bb*co,z+c) for a,bb,c in v],f,m)
def loft(rings,m,end=True,loop=False):
    n=len(rings[0]);l=len(rings)
    ff=[(j*n+i,j*n+(i+1)%n,((j+1)%l)*n+(i+1)%n,((j+1)%l)*n+i) for j in range(l if loop else l-1) for i in range(n)]
    if end:ff.extend([tuple(reversed(range(n))),tuple(range((l-1)*n,l*n))])
    add([tuple(p) for ring in rings for p in ring],ff,m)
def rod(path,r,m,n=8,loop=False):
    pts=list(map(V,path));rings=[]
    for j,p in enumerate(pts):
        t=(pts[(j+1)%len(pts) if loop else min(j+1,len(pts)-1)]-pts[j-1 if j or loop else j]).normalized()
        if j==0:axis=V((0,1,0)) if abs(t.y)<.91 else V((1,0,0))
        axis=(axis-t*axis.dot(t)).normalized();perp=t.cross(axis)
        rings.append([p+r*(axis*cos(i*2*pi/n)+perp*sin(i*2*pi/n)) for i in range(n)])
    loft(rings,m,not loop,loop)
def cyl(x,y,z,r,h,m,n=16):
    rod([(x,y,z-h/2),(x,y,z+h/2)],r,m,n)
def orb(x,y,z,r,w,m):
    rod([(x+r*cos(i*pi/28),y,z+r*sin(i*pi/28)) for i in range(56)],w,m,8,True)
def plate(x,y,z,r,d,m):
    rod([(x,y-d/2,z),(x,y+d/2,z)],r,m,48)
def light(name,origin,at,watts,size,color=(1,.81,.61),prop='Interior',width=None):
    data=b.data.lights.new(shop+' '+name,'AREA')
    data.color=color;data.size=size
    if width:data.shape='RECTANGLE';data.size_y=width
    d=obj(name,data,origin)
    d.rotation_euler=(V(at)-V(origin)).to_track_quat('-Z','Y').to_euler()
    drive(data,'energy',prop,f'x*{watts}')
    return d
ash=mat('Silver fir','9f8c78',.48,noise=('6c5845',(35,36,1.8),.001))
plaster=mat('Ivory plaster','fbf1dc',.69,noise=('ddcfbc',(19,19,18),.001))
concrete=mat('Mineral wall','737a79',.64,noise=('4c534f',(13,13,11),.0017))
dark=mat('Black anodised','282e31',.38,.45)
grass=mat('High visibility','cded43',.37)
reflect=mat('Mirror','dddfe0',.065,1)
figure=mat('Stone display form','b9b5ab' if sport else 'ddd3bc',.58)
sky=mat('Track flash','7cced4',.44)
umber=mat('Burnished metal','9e7851',.32,.58)
cotton=[]
for name,hex1,hex2 in (('Linen','f7ead1','d4c9b6'),('Rose','c28573','955b51'),('Plum','562535','3d1d2a'),('Denim','4e6179','303b52'),('Fawn','b48356','946b46'),('Charcoal','393939','15181c'),('Amber','fa772d','d45611'),('Pine','3a6052','223e32'),('Lagoon','337480','24485f'),('Saffron','eca624','cb7918')):
    cloth=mat(name+' fabric',hex1,.71,noise=(hex2,(190,190,65),.0013))
    cloth.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.2
    cotton.append(cloth)
ivory,rose,plum,denim,fawn,coal,orange,pine,lagoon,mustard=cotton
feature=pine if sport else plum
fixture=dark if sport else brass
wall=concrete if sport else plaster
panel=ash if sport else cream
flash=grass if sport else rose
clothset=[pine,orange,coal,lagoon,mustard,denim] if sport else [ivory,fawn,plum,denim,rose,coal]
def oval(x,y,z,a,d,n=16,crease=0,phase=0):
    return [(x+a*cos(i*2*pi/n),y+d*sin(i*2*pi/n)+crease*sin(5*i*2*pi/n+phase),z) for i in range(n)]
def body(rows,m,n=16):
    loft([oval(x,y,z,width,depth,n) for x,y,z,width,depth in rows],m)
def roll(x,y,z,r,length,m):
    rod([(x-length/2,y,z),(x+length/2,y,z)],r,m,16)
def pictogram(x,y,z,k,m):
    if sport:
        for i in range(2):
            ridge=[(-.326,-.12),(-.076,.149),(.031,.028),(.117,.106),(.313,-.12)]
            rod([(x+k*u,y,z+k*(v-i*.077+.052)) for u,v in ridge],k*.019,m,6)
        plate(x+.213*k,y,z+.174*k,.033*k,.015*k,m)
    else:
        for i in (-2,-1,0,1,2):
            a=i*.385
            lobes=oval(0,0,0,.035,.167,18)
            rod([(x+k*(u*cos(a)-(v+.152)*sin(a)),y,z+k*(u*sin(a)+(v+.152)*cos(a)-.141)) for u,v,_ in lobes],.0085*k,m,6,True)
        plate(x,y,z-.183*k,.024*k,.018*k,m)
def label(role,lang,center,target_h,m,stretch=1.):
    import json
    text,paths=json.loads((path/'Outlines.json').read_text())[shop][role][lang]
    assert text==json.loads((path/'Strings.json').read_text())[shop][role][lang]
    x,y=zip(*(q for line in paths for q in line))
    x0,y0=(min(x)+max(x))/2,(min(y)+max(y))/2
    scale=target_h/(max(y)-min(y))
    section('60 Text | '+lang)
    curve=b.data.curves.new(shop+' '+role+' '+lang,'CURVE')
    curve.dimensions='2D'
    curve.fill_mode='BOTH'
    curve.extrude=.001
    for line in paths:
        sp=curve.splines.new('POLY')
        sp.points.add(len(line)-1)
        for p,(u,v) in zip(sp.points,line):
            p.co=((u-x0)*scale*stretch,(v-y0)*scale,0,1)
        sp.use_cyclic_u=True
    curve.materials.append(m)
    o=obj(role+' '+lang,curve,center)
    o.rotation_euler.x=pi/2
    o['Key']=shop+'.'+role+'.'+lang
    o['Display']=text
    return o
