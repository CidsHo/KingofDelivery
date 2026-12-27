"""C03 luggage boutique. Metres, +Y to back. Blender 4.3.2, factory startup."""
import bpy as b, bmesh, math, random, csv
from math import sin,cos,pi,radians as rad
from mathutils import Vector as V, Matrix as M
from pathlib import Path
path=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene
s.name='C03 | Luggage'
s.unit_settings.system='METRIC'
s.render.engine='CYCLES'
s.cycles.samples=12
s.cycles.use_denoising=False
s.cycles.max_bounces=4
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=2
s.cycles.transparent_max_bounces=8
s.cycles.sample_clamp_indirect=5
s.render.resolution_x=624
s.render.resolution_y=390
s.render.resolution_percentage=100
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.62
s.world=b.data.worlds.new('C03 | Preview sky')
s.world.use_nodes=True
bg=s.world.node_tree.nodes['Background']
bg.inputs[0].default_value=(.89,.94,1,1)
bg.inputs[1].default_value=.825
rng=random.Random(219)
sections={}
def section(n):
    global group
    if n not in sections:
        sections[n]=b.data.collections.new('C03 | '+n)
        s.collection.children.link(sections[n])
    group=sections[n]
def obj(name,data=None,p=(0,0,0),a=0,k=1):
    o=b.data.objects.new('C03 '+name,data)
    group.objects.link(o)
    if data:o.parent=root
    o.location=p
    o.rotation_euler.z=rad(a)
    o.scale=(k,k,k)
    return o
section('00 Controls')
root=obj('Root')
root.name='CTRL C03'
root.empty_display_size=.15
for key in ('Closed','Interior','Sign'):
    root[key]=1.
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
    m=b.data.materials.new('C03 '+name)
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
led=mat('Interior LED','ffe2ae',light=('Interior',5.5))
logo=mat('Fascia opal','ffdfa1',light=('Sign',3.9))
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
    me=b.data.meshes.new('C03 '+name)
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
    data=b.data.lights.new('C03 '+name,'AREA')
    data.color=color;data.size=size
    if width:data.shape='RECTANGLE';data.size_y=width
    d=obj(name,data,origin)
    d.rotation_euler=(V(at)-V(origin)).to_track_quat('-Z','Y').to_euler()
    drive(data,'energy',prop,f'x*{watts}')
    return d
# Twin-wheel spinners. Nested body profiles form the zipper reveal and two shell halves.
def outline(a,b,r,n=4):
    return [(sx*(a-r)+r*cos((j+i/n)*pi/2),sy*(b-r)+r*sin((j+i/n)*pi/2)) for j,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))) for i in range(n+1)]
def case(m,extended=False,stock=False):
    def section(y,dr):
        return [(x,y,.401+z) for x,z in outline(.225-dr,.316-dr,.062-dr*.6,2 if stock else 4)]
    for sign in (1,-1):
        steps=[(.01,.005),(.025,0),(.101,.003),(.125,.012),(.14,.034),(.145,.055)]
        if stock:steps=steps[1::2]
        if sign==1:steps=steps[::-1]
        loft([section(y*sign,dr) for y,dr in steps],m)
    loft([section(.025,.012),section(-.025,.012)],rubber)
    for yy in (() if stock else (-.008,.008)):
        rod(section(yy,.004),.003,iron,5,True)
    for i in range(-4,5):
        length=.492-.025*max(abs(i)-3,0)
        if i==0:length-=.083
        box(i*.037,-.144,.397-(.041 if not i else 0),.014,.014,length,m,0 if stock else .006,n=1)
    box(0,-.148,.614,.089,.006,.032,iron,.002,n=1)
    box(0,-.152,.614,.026,.003,.007,brass)
    box(.225,0,.571,.008,.046,.111,iron,.003,n=1)
    for zz in (.55,.563,.576):box(.23,0,zz,.005,.023,.007,sat)
    for side in (-1,1):
        for yy in (-.089,.089):
            x=side*.155
            if stock:
                box(x,yy,.064,.042,.057,.061,iron)
                rod([(x-.022,yy,.028),(x+.022,yy,.028)],.028,rubber,8)
                continue
            box(x,yy,.083,.069,.072,.039,rubber,.011,n=1)
            box(x,yy,.056,.034,.045,.039,iron,.006,n=1)
            for dx in (-.016,.016):
                rod([(x+dx-.006,yy,.028),(x+dx+.006,yy,.028)],.028,rubber,12)
            rod([(x-.024,yy,.028),(x+.024,yy,.028)],.016,sat,10)
        box(side*.079,-.03,.712,.043,.046,.02,iron,.005,n=1)
        cyl(side*.086,.094,.719,.018,.012,iron,10)
        if extended:
            cyl(side*.086,.094,.879,.009,.319,sat,10)
            cyl(side*.086,.094,.805,.011,.16,iron,10)
    if extended:box(0,.094,1.041,.21,.045,.035,rubber,.015)
    box(0,-.03,.729,.164,.031,.019,rubber,.008)
    if extended:
        rod([(.06,-.045,.734),(.094,-.15,.679),(.093,-.158,.575)],.002,hide3,5)
        box(.093,-.16,.536,.059,.009,.091,hide,.003)
        box(.093,-.166,.538,.046,.005,.07,tag)
        plate(.093,-.166,.573,.005,.008,brass)
    return mesh('Spinner '+m.name[4:]+(' shelf' if stock else ' travel' if extended else ''))
def soft(m,trim,tote):
    # Slouched mouth, side gussets, separate rolled top, piping, pad, tabs and studs.
    h=.31 if tote else .257
    def band(z,w,d,fold=0):
        return [(x-.006*fold,y+fold*.01*sin(24*x+11*y),z+fold*(.03*(x/w)**2-.019+.005*sin(24*x))) for x,y in outline(w,d,.036,3)]
    rows=[(0,.165,.069,0),(.012,.181,.076,0),(.045,.185,.084,.1),(.16,.201,.071,.65),(.294,.226,.056,1),(.303,.222,.053,1)] if tote else [(0,.233,.09,0),(.018,.255,.114,0),(.082,.261,.125,.2),(.181,.244,.117,.45),(.243,.217,.066,.55),(.255,.204,.038,.58)]
    loft([band(*v) for v in rows],m)
    rod(band(*rows[-1]),.004,trim,6,True)
    rod(band(*rows[1]),.003,trim,5,True)
    for side in (-1,1):
        x=.093*side
        if not tote:
            rod([(x,y,z) for y,z in [(-.1,.012),(-.127,.076),(-.119,.171),(-.084,.213)]],.012,trim,6)
            rod([(side*xx,yy,zz) for xx,yy,zz in [(.229,-.095,.013),(.242,-.109,.086),(.226,-.09,.184),(.216,-.051,.239),(.205,0,.261),(.216,.051,.239),(.226,.095,.184),(.236,.107,.086),(.225,.095,.013)]],.004,trim,6)
            box(x,-.11,.192,.032,.02,.034,brass,.005,n=1)
        else:
            box(x,-.067,.24,.027,.012,.096,trim,.005,n=1)
            plate(x,-.075,.217,.005,.004,brass)
    for sign in (-1,1):
        z0=h-(.04 if not tote else .023)
        arc=[(.093*cos(i*pi/12),sign*((.082 if not tote else .064)-.025*sin(i*pi/12)),z0+(.13 if not tote else .186)*sin(i*pi/12)) for i in range(13)]
        rod(arc,.009 if tote else .011,trim,7)
        if not tote:rod(arc[4:9],.014,trim,7)
    y=-.082 if tote else -.126
    box(0,y,.138,.074,.009,.034,trim,.003,n=1)
    box(0,y-.005,.141,.029,.003,.006,brass)
    if not tote:
        rod([(-.195,0,.265),(-.122,0,.253),(-.01,0,.248),(.125,0,.254),(.195,0,.269)],.004,sat,5)
        rod([(.179,0,.267),(.211,-.069,.21),(.215,-.09,.168)],.006,trim,5)
    return mesh(('Tote ' if tote else 'Weekender ')+m.name[4:])
hard=[case(m,ext) for m,ext in [(dove,True),(wine,False),(blue,False),(alu,True),(moss,False),(dove,False),(blue,True)]]
stock=[case(m,stock=True) for m in (dove,blue,moss,wine)]
totes=[soft(m,t,True) for m,t in ((hide,hide2),(hide2,hide2),(hide3,hide3),(canvas,hide))]
week=[soft(m,t,False) for m,t in ((canvas,hide),(olive,hide3),(indigo,hide2),(hide2,hide3))]
def place(ref,index,x,y,z,angle=0,k=1):
    data=ref[index%len(ref)]
    return obj(data.name[4:],data,(x,y,z),angle,k)
def seal(x,y,z,k,m):
    # Two intertwined vertical luggage straps, constant relief; no baked lettering.
    for side in (-1,1):
        a=rad(-33*side)
        path=[]
        for u,v in outline(.116,.239,.11,8):
            path.append((x+k*(.105*side+u*cos(a)-v*sin(a)),y+.008*side*k,z+k*(u*sin(a)+v*cos(a))))
        rod(path,.023*k,m,10,True)
    plate(x,y-.012*k,z-.134*k,.037*k,.03*k,brass)
section('10 Envelope')
box(4,3.9,-.047,8,7.8,.086,bronze)
for i in range(8):
    for j in range(8):
        box(i+.5,(j+.5)*.975,-.01,.997,.972,.02,tile,.001,n=1)
finish('Stone floor')
box(4,7.742,2.16,8,.116,4.32,lime)
for x in (.052,7.948):box(x,3.9,2.16,.104,7.8,4.32,lime)
finish('Perimeter')
box(4,4.105,4.12,8,7.39,.18,lime)
for x in (1.05,2.92,5.08,6.95):
    box(x,3.91,3.996,.065,6.94,.069,iron)
    for i,y in enumerate((.93,2.32,3.67,5.19,6.88)):
        cyl(x,y,3.854,.068,.21,iron)
        cyl(x,y,3.748,.051,.006,led)
for y in (1.77,6.84):box(4,y,4.014,7.34,.035,.034,bronze)
box(4,4.16,4.018,2.77,.796,.032,snow)
for i in range(16):box(4,3.875+i*.037,3.996,2.52,.015,.014,bronze)
finish('Tracks and return air')
section('20 Front')
for side in (-1,1):
    x=4+side*2.66
    box(4+side*3.90,.138,2.4,.20,.276,4.8,lime,.008)
    box(4+side*1.375,.159,1.75,.11,.245,3.5,bronze)
    box(4+side*1.33,.054,1.75,.017,.016,3.5,brass)
    box(4+side*1.344,.044,1.75,.012,.012,3.5,led)
    for zz,hh in ((.078,.156),(3.448,.104)):box(x,.156,zz,2.48,.22,hh,bronze,.004)
    for xx in (x-1.211,x+1.211):box(xx,.139,1.75,.047,.129,3.5,bronze)
    for j in range(8):box(x-.955+j*.275,.099,1.085,.051,.005,.012,snow)
finish('Bronze door channels')
for x in (1.34,6.66):box(x,.111,1.78,2.393,.011,3.289,glass)
finish('Safety glass')
box(4,.241,4.15,7.61,.393,1.30,nut,.008)
for i in range(100):box(.275+i*.07525,.043,4.161,.044,.019,1.176,nut,.003,n=1)
for z in (3.522,4.772):box(4,.038,z,7.58,.043,.039,brass,.002)
box(4,.061,3.556,7.52,.013,.011,logo)
finish('Fluted fascia')
seal(0,0,0,1.41,logo)
finish('Woven strap emblem',(4,.048,4.14))
section('21 Roller')
# The projected portion of each slat slides into an opaque cassette, with the
# retracted blades stacked out of sight. Keep bottom bar height independent of scale.
for i in range(50):
    if i<2:
        box(0,0,0,2.64,.036,.07,shut,.002,n=1)
        box(0,-.022,-.023,2.632,.015,.011,bronze)
    if i==0:
        box(0,-.021,-.012,2.632,.026,.044,iron,.003)
        box(0,-.041,.041,.134,.018,.045,brass,.004)
    if i<2:blade=mesh('Bottom rail' if not i else 'Slat')
    o=obj(f'Shutter {i:02}',blade,(4,.334,0))
    drive(o,'location','Closed',f'min({3.535+i*.007:.5f},{3.535+i*.07:.5f}-3.5*x)',2)
for x in (2.653,5.347):
    box(x,.342,1.775,.054,.122,3.55,iron)
box(4,.441,3.712,2.84,.121,.424,nut)
finish('Roller case and guides')
section('30 Window displays')
# Leather banners are offset so both windows leave views into the store.
for index,x in enumerate((1.385,6.615)):
    side=1 if index==0 else -1
    box(x,.893,.145,2.16,1.375,.29,nut,.028)
    box(x,.893,.297,2.17,1.380,.05,lime,.013)
    box(x,.205,.244,2.08,.016,.016,brass)
    xx=x-side*.265
    for t in (-1,1):cyl(xx+t*.62,1.562,3.071,.007,1.179,brass)
    # Two arches with a circular head and vertical feet.
    for off,r,material in [(.006,.871,brass),(-.014,.836,led)]:
        arch=[(xx+r,1.539+off,.324)]+[(xx+r*cos(i*pi/32),1.539+off,1.907+r*sin(i*pi/32)) for i in range(33)]+[(xx-r,1.539+off,.324)]
        rod(arch,.011 if material==led else .019,material)
    plate(xx,1.585,1.916,.793,.036,suede if index==0 else oak)
    box(xx,1.591,1.114,1.586,.036,1.605,suede if index==0 else oak)
    seal(xx,1.488,2.26,.765,snow)
    cyl(x-side*.28,1.05,.529,.466,.414,cream,36)
    cyl(x-side*.28,1.05,.732,.473,.029,brass,36)
    cyl(x+side*.469,.896,.423,.293,.202,bronze,36)
    cyl(x+side*.469,.896,.524,.299,.023,lime,36)
    finish('Window plinth '+str(index+1))
    place(hard,0 if index==0 else 6,x-side*.28,1.027,.7465,-side*15,1.225)
    place(hard,1 if index==0 else 5,x+side*.469,.90,.5355,side*18,.965)
    place(week,1 if index==0 else 0,x+.02,.394,.322,-side*4,1.066)
    place(totes,0 if index==0 else 1,x+side*.779,1.393,.322,side*18,.881)
section('31 Shelving')
# Side runs. Local X points along the shelving and -Y faces customers.
for side in (1,-1):
    x=.108 if side==1 else 7.892
    for j in range(3):
        y=3.026+j*1.625
        box(0,.038,1.744,1.604,.11,3.488,cream if side<0 else oak,.006)
        box(0,-.23,.16,1.598,.465,.32,nut,.007)
        for xx in (-.396,.396):
            box(xx,-.473,.171,.783,.024,.256,oak,.004)
            box(xx,-.494,.226,.192,.023,.012,brass)
        for xx in (-.782,.782):
            box(xx,-.176,1.744,.035,.302,3.488,bronze)
            box(xx,-.347,1.744,.013,.047,3.488,brass)
        levels=(.33,1.182,2.04,2.93) if side>0 else (.33,.969,1.605,2.241,2.93)
        for k,height in enumerate(levels):
            box(0,-.232,height,1.567,.462,.048,nut if side>0 else cream,.005)
            box(0,-.464,height,1.554,.011,.041,brass)
            if k:box(0,-.398,height-.028,1.473,.033,.011,led)
            if k==len(levels)-1:continue
            for l in range(3):
                along=side*(l-1)*.49
                p=x+side*.24,y+along,height+.024
                if side>0:
                    choose=((l+j*2+k)%4)
                    place(stock,choose,*p,90+rng.uniform(-8,9),rng.uniform(.88,1.028))
                elif k in (0,2):
                    place(week,(j+l+k+1)%4,*p,-90+rng.uniform(-11,12),rng.uniform(.77,.88))
                else:
                    place(totes,(k+j+l)%4,*p,-90+rng.uniform(-20,11),rng.uniform(.87,1.07))
        box(0,-.163,3.212,1.537,.311,.492,nut,.005)
        for z in (3.02,3.391):box(0,-.322,z,1.5,.015,.007,brass)
        finish('Spinners bay' if side>0 else 'Soft goods bay',(x,y,0),side*90)
section('32 Islands')
for j,(x,y,w,d,h) in enumerate(((2.19,3.779,1.04,1.893,.367),(5.87,3.685,1.169,1.961,.728))):
    box(x,y,h/2,w-.122,d-.113,h,nut,.023)
    for dx in (-1,1):
        box(x+dx*(w/2-.066),y,h/2,.016,d-.15,h-.067,oak,.005)
        for t in range(24):box(x+dx*(w/2-.047),y-(d-.21)*.5+(d-.21)*t/23,h/2,.021,.025,h-.067,oak,.002,n=1)
    box(x,y,h-.034,w,d,.052,brass,.011)
    box(x,y,h+.003,w+.018,d+.014,.035,lime,.012)
    box(x,y-d*.5+.045,h*.51,w-.172,.035,h-.12,oak,.003)
    seal(x,y-d*.5+.013,h*.52,.33 if j==0 else .71,brass)
    finish('Trip table' if j==0 else 'Leather table')
place(hard,3,2.059,3.58,.3875,-6,1.228)
place(hard,6,2.365,4.282,.3875,53,1.243)
place(hard,1,2.313,3.067,.3875,26,.915)
place(week,0,5.788,2.968,.7485,-20,1.17)
box(5.953,4.172,.8735,.794,.847,.25,cream,.023)
box(5.953,4.172,.992,.81,.856,.025,brass,.008)
finish('Stepped tray')
place(totes,0,5.878,4.058,1.0045,-20,1.221)
place(totes,2,5.896,4.397,1.0045,5,.856)
place(week,2,5.874,3.499,.7485,13,1.009)
# Unlettered swatch stands and layered folded straps.
for x,y,z in [(2.567,3.636,.388),(5.426,3.416,.749),(6.319,2.917,.749),(1.933,.486,.322),(6.109,.497,.322)]:
    box(x,y,z+.008,.128,.098,.016,brass,.004)
    box(x,y,z+.083,.117,.006,.137,tag)
    box(x,y-.004,z+.126,.107,.004,.037,snow)
    plate(x,y-.005,z+.126,.015,.004,suede)
for j in range(3):
    x=6.33;y=3.304+.128*j
    box(x,y,.765,.123,.111,.031,nut,.004)
    cyl(x,y,.788,.045,.037,hide if j==1 else hide3)
    cyl(x,y,.803,.024,.012,iron)
    box(x,y-.04,.789,.033,.012,.024,brass,.003)
finish('Leather swatches')
section('33 Wrap desk')
# Rift-cut rear feature wall; a copper panel and boxed stock are visible.
for x in (1.717,6.283):
    box(x,7.584,1.859,2.416,.175,3.718,oak)
    box(x,7.481,1.944,2.29,.048,3.516,nut)
    for z in (.422,1.315,2.211,3.114):
        box(x,7.237,z,2.296,.505,.059,oak,.007)
        box(x,7.001,z-.03,2.22,.047,.019,led)
    for j in range(3):
        for k in range(4):
            xx=x-.796+k*.534
            z=(.4515,1.3445,2.2405)[j]
            if j==1:
                place(totes,(k+j+int(x))%4,xx,7.231,z,(-1)**k*15,1.08)
            elif j==0 and x<2:
                for t in range(2):
                    box(xx,7.225,z+.093+t*.19,.463,.354,.186,tag,.003)
                    box(xx,7.225,z+.164+t*.19,.477,.37,.047,cream,.002)
                    box(xx,7.041,z+.082+t*.19,.09,.014,.041,snow)
            else:
                place(stock,(k+j)%4,xx,7.238,z,(-1)**k*9,.96)
box(4,7.564,1.953,2.145,.23,3.906,suede,.009)
for x in (2.91,5.09):
    box(x,7.403,1.964,.042,.146,3.928,brass)
    box(x,7.323,1.964,.015,.019,3.837,led)
orb(4,7.42,2.3,.751,.012,brass)
seal(4,7.355,2.3,1.616,led)
finish('Rear shelving and strap motif')
box(4,5.775,.467,2.565,.744,.934,oak,.018)
box(4,5.775,.065,2.6,.763,.13,bronze,.011)
box(4,5.775,.959,2.641,.800,.065,lime,.018)
box(4,5.383,.911,2.536,.023,.02,led)
for i in range(40):
    box(2.763+i*.0634,5.388,.508,.031,.038,.733,cream,.004,n=1)
finish('Fluted cash desk')
# POS stand, reader and coiled lead. Till faces the shop assistant.
box(4.228,5.85,1.011,.268,.202,.039,iron,.011)
cyl(4.228,5.886,1.132,.035,.232,sat)
box(4.228,5.831,1.288,.512,.047,.309,black,.013)
box(4.228,5.857,1.288,.475,.008,.273,blue)
box(4.228,5.802,1.288,.098,.014,.061,iron,.004)
box(4.52,5.537,1.023,.11,.167,.063,black,.015,-19)
box(4.53,5.557,1.056,.089,.078,.006,blue,.003,-19)
rod([(4.548,5.603,1.018),(4.553,5.681,1.001),(4.469,5.758,.998),(4.273,5.83,.998)],.004,rubber,6)
for i in range(5):box(4.819,5.827,.995+i*.006,.232,.309,.006,snow,0,rng.uniform(-11,9))
box(4.798,5.799,1.028,.012,.139,.011,blue,.002,-29)
cyl(4.977,5.565,1.075,.049,.167,cream)
cyl(4.977,5.565,1.16,.051,.024,iron)
box(3.802,5.88,1.071,.213,.22,.157,iron,.014)
box(3.802,5.835,1.144,.109,.071,.022,snow)
# Collection sacks have an open mouth and rolled handles.
for i in range(2):
    x=3.172+.316*i;y=5.73+.112*i;h=.397-.098*i
    for t in (-1,1):
        box(x,y+t*.069,.992+h/2,.301,.005,h,tag)
        box(x+t*.149,y,.992+h/2,.005,.138,h,tag)
        rod([(x+.067*cos(j*pi/12),y+t*.07,.978+h+.108*sin(j*pi/12)) for j in range(13)],.004,hide2,6)
    seal(x,y-.081,.99+h*.55,.277,hide2)
finish('Till and customer pickups')
section('40 Lighting')
for x in (1.45,6.55):
    light('Window wash',(x,.524,3.342),(x,1.114,.811),132,1.122,(1,.83,.66))
    for y in (3.26,5.774):
        light('Wall wash',(x,y,3.661),(.305 if x<4 else 7.695,y,1.348),143,1.51,(1,.795,.58))
for x in (2.29,5.71):
    light('Display island',(x,3.508,3.64),(x,3.57,.734),164,1.812,(1,.882,.73))
    light('Counter',(x,6.179,3.661),(x,7.474,1.592),132,1.307)
light('Crest',(4,6.946,3.69),(4,7.397,2.404),88,1.02)
light('Entry glow',(4,.548,3.445),(4,.378,2.87),19,2.144,(1,.682,.38),'Sign',.075)
section('90 Cameras')
cams=[]
def camera(name,pos,target,lens,shift=0):
    d=b.data.cameras.new('C03 '+name)
    d.lens=lens;d.clip_start=.03;d.clip_end=200;d.shift_y=shift;d.display_size=.18
    cam=obj(name,d,pos)
    cam.rotation_euler=(V(target)-V(pos)).to_track_quat('-Z','Y').to_euler()
    cams.append((cam,*pos,*target,lens,shift))
    return cam
s.camera=camera('Arcade',(4,-4.926,1.53),(4,0,1.53),20.5,.096)
camera('Entry',(3.731,1.061,1.53),(4.269,5.69,1.483),17.9,.019)
camera('Goods',(3.785,2.314,1.53),(5.963,3.631,1.15),28)
camera('Spinner',(3.528,2.056,1.53),(2.119,3.714,1.083),29)
with (path/'Cameras.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('camera x_m y_m z_m aim_x_m aim_y_m aim_z_m lens_mm shift_y'.split())
    for c,*row in cams:w.writerow([c.name,*row])
b.context.view_layer.update()
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(path/'C03.blend'),compress=True)
print('SHOP',len(s.objects),sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),flush=True)
