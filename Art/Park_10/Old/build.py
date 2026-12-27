"""Four old street buildings. World space, no S03 and no ground plane beyond each parcel."""
import bpy as b
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin,radians
from random import Random
import csv
D=Path(__file__).resolve().parent
import json
shop='Old';pre='Old '
with (D/'Lots.csv').open() as f:lots={u['ID']:u for u in csv.DictReader(f)}
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.name=shop
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
s.cycles.transparent_max_bounces=6;s.cycles.sample_clamp_indirect=5;s.cycles.use_denoising=False
s.render.resolution_x=632;s.render.resolution_y=394;s.render.resolution_percentage=100
s.render.threads_mode='FIXED';s.render.threads=1;s.render.image_settings.file_format='PNG'
s.world=b.data.worlds.new(pre+'daylight');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.57,.72,.91,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.65
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.49
rng=Random(70804);R=rng.uniform
C=b.data.collections.new(shop);s.collection.children.link(C)
def object_(name,data,col=C,p=None):
    o=b.data.objects.new(name,data);col.objects.link(o);o.parent=p
    if data is None:o.empty_display_size=.16
    return o
root=object_('CTRL '+shop,None)
for key,val in [('Night',0.),*[(tag+'Closed',0.) for tag in lots],('Interior',1.),('Sign',1.)]:
    root[key]=val;root.id_properties_ui(key).update(min=0.,max=1.,soft_min=0.,soft_max=1.)
root['Anchor']='World XYZ metres. North entrances on Y -80.'
def driver(ob,field,prop,expr,idx=None):
    fc=ob.driver_add(field) if idx is None else ob.driver_add(field,idx)
    d=fc.driver;d.type='SCRIPTED';v=d.variables.new();v.name='v';v.type='SINGLE_PROP'
    v.targets[0].id=root;v.targets[0].data_path='["'+prop+'"]';d.expression=expr
def module(name,loc=(0,0,0),yaw=0):
    global col,p
    col=b.data.collections.new(pre+name);zone.children.link(col)
    p=object_(pre+name,None,col,base);p.location=loc;p.rotation_euler.z=yaw
def rgba(h):
    return tuple((c/255.)**2.2 for c in bytes.fromhex(h))+(1.,)
def mat(name,color,rough=.46,metal=0,grain=None,glow=None):
    m=b.data.materials.new(pre+name);m.use_nodes=True;m.diffuse_color=rgba(color)
    nt=m.node_tree;bs=nt.nodes['Principled BSDF'];i=bs.inputs
    i['Base Color'].default_value=rgba(color);i['Roughness'].default_value=rough;i['Metallic'].default_value=metal
    def node(k,x,y):
        n=nt.nodes.new('ShaderNode'+k);n.location=(x,y);return n
    if grain:
        h,f,xyz,amp=grain
        uv=node('TexCoord',-1150,80);scale=node('VectorMath',-940,80);scale.operation='MULTIPLY'
        scale.inputs[1].default_value=xyz;noise=node('TexNoise',-755,80);noise.inputs['Detail'].default_value=4
        noise.inputs['Scale'].default_value=f;noise.inputs['Roughness'].default_value=.68;noise.inputs['Distortion'].default_value=.19
        ramp=node('ValToRGB',-500,230)
        for e,hexcol,a in zip(ramp.color_ramp.elements,[color,h],[.28,.72]):e.color=rgba(hexcol);e.position=a
        bump=node('Bump',-405,-65);bump.inputs['Strength'].default_value=.24;bump.inputs['Distance'].default_value=amp
        for a1,a2 in [(uv.outputs['Object'],scale.inputs[0]),(scale.outputs[0],noise.inputs[0]),(noise.outputs[0],ramp.inputs[0]),(noise.outputs[0],bump.inputs['Height']),(bump.outputs[0],i['Normal']),(ramp.outputs[0],i['Base Color'])]:nt.links.new(a1,a2)
    if glow:
        prop,power=glow;i['Emission Color'].default_value=rgba(color);driver(i['Emission Strength'],'default_value',prop,str(power)+'*v')
    return m
brass=mat('Champagne satin','cda367',.29,.78)
bronze=mat('Dark brass','745237',.35,.78)
gun=mat('Patinated flutes','3a352d',.37,.62)
steel=mat('Brushed silver','c2c3ba',.28,.77)
black=mat('Graphite','262624',.34)
floor=mat('Sand limestone','c8b6a3',.41,grain=('e6dac8',6,(1,1.7,1),.0014))
counter=mat('Honed travertine','ad8d70',.37,grain=('ebdac4',5,(1,1,9),.0027))
wall=mat('Mineral plaster','d8c4ac',.75,grain=('f3e9d8',3.4,(1.2,1.2,1),.0011))
oak=mat('Smoked walnut','432b21',.38,grain=('935f3e',4.5,(20,20,1),.0023))
grain=mat('Oak edges','5e3f2e',.45,grain=('aa7151',4,(1,1,22),.0015))
petrol=mat('Fir lacquer','224744',.33,grain=('38605a',3.6,(1,1,1),.0006))
sage=mat('Green clay','6a8270',.6,grain=('98aa8d',7,(1,1,2),.0006))
rust=mat('Sienna','aa6242',.55,grain=('d49468',3.3,(1,1,1.1),.0011))
paper=mat('Pulp labels','eae0ca',.77)
linen=mat('Paper wrap','b69d70',.64)
umber=mat('Amber glass','713416',.18,.12)
olive=mat('Olive glass','3c4230',.19,.07)
clay=mat('Blush porcelain','daab8e',.3)
snow=mat('Chalk','f5ead7',.31)
milk=mat('Matte enamel','dfd6bc',.36)
towel=mat('Terry','d8c9ac',.91,grain=('f4f0e0',234,(1,1,1),.001))
light=mat('Valance','ffd59b',.49,glow=('Interior',3.4))
lamp=mat('Alabaster pendant','ffebbd',.48,glow=('Interior',2.8))
logo=mat('Badge backlight','ffe6bd',.35,.08,glow=('Sign',3.8))
glass=mat('Low iron clear','ccd9d5',.145)
# Thin storefront: retain grazing reflections, no interior caustic noise.
nt=glass.node_tree
def gnode(t,pos):
    n=nt.nodes.new('ShaderNode'+t);n.location=pos;return n
tr=gnode('BsdfTransparent',(-10,510));tr.inputs[0].default_value=(.982,.993,.989,1)
mix=gnode('MixShader',(275,335));fres=gnode('Fresnel',(-230,660));fres.inputs[0].default_value=1.48
nt.nodes['Principled BSDF'].inputs['Metallic'].default_value=.91;nt.nodes['Material Output'].location=(510,360)
for a,c in [(fres.outputs[0],mix.inputs[0]),(tr.outputs[0],mix.inputs[1]),(nt.nodes['Principled BSDF'].outputs[0],mix.inputs[2]),(mix.outputs[0],nt.nodes['Material Output'].inputs[0])]:nt.links.new(a,c)
# Build batched meshes in the current module's local coordinates.
verts=[];faces=[];slots=[];mi=[];smooth=[]
def mesh(v,f,m,sm=False):
    if m not in slots:slots.append(m)
    n=len(verts);verts.extend(v);faces.extend(tuple(n+j for j in face) for face in f)
    mi.extend([slots.index(m)]*len(f));smooth.extend(sm if isinstance(sm,list) else [sm]*len(f))
def flush(name):
    assert verts
    me=b.data.meshes.new(pre+name);me.from_pydata(verts,[],faces)
    for m in slots:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',smooth);me.update()
    obj=object_(pre+name,me,col,p)
    for a in (verts,faces,slots,mi,smooth):a.clear()
    return obj
def loops(rings,m,rounds=False,close=True):
    n=len(rings[0]);f=[];smooth=[]
    for j in range(len(rings)-1):
        for i in range(n):
            a=j*n+i;c=j*n+(i+1)%n
            f.append((a,c,c+n,a+n));smooth.append(rounds)
    if close:
        f+= [tuple(reversed(range(n))),tuple(range((len(rings)-1)*n,len(rings)*n))];smooth+=[False,False]
    mesh([a for r in rings for a in r],f,m,smooth)
def box(x,y,z,w,d,h,m,a=0):
    co=cos(a);si=sin(a)
    loops([[(x+i*w*co/2-j*d*si/2,y+j*d*co/2+i*w*si/2,k) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]] for k in [z-h/2,z+h/2]],m)
def rounded(x,y,z,w,d,h,r,m,n=5):
    ring=[]
    r=min(r,w*.4999,d*.4999)
    for i,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
        for j in range(n+1):
            a=(i+j/n)*pi/2
            ring.append((x+(w/2-r)*u+r*cos(a),y+(d/2-r)*v+r*sin(a)))
    loops([[(xx,yy,t) for xx,yy in ring] for t in (z-h/2,z+h/2)],m)
def turn(x,y,z,prof,m,n=16,close=True):
    rings=[[(x+r*cos(2*pi*j/n),y+r*sin(2*pi*j/n),z+h) for j in range(n)] for r,h in prof]
    loops(rings,m,True,close)
def cyl(x,y,z,r,h,m,n=12):
    turn(x,y,z,[(r,-h/2),(r,h/2)],m,n)
def rod(a,c,r,m,n=8):
    v=V(c)-V(a);rot=v.to_track_quat('Z','Y')
    loops([[V(e)+rot@V((r*cos(j*2*pi/n),r*sin(j*2*pi/n),0)) for j in range(n)] for e in [a,c]],m,True)
def line(pts,r,m,n=7):
    for a,c in zip(pts,pts[1:]):rod(a,c,r,m,n)
def area(name,loc,target,power,w,h,tint=(1,.812,.61),prop='Interior'):
    l=b.data.lights.new(pre+name,'AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.color=tint
    driver(l,'energy',prop,str(power)+'*v')
    ob=object_(pre+name,l,col,p);ob.location=loc;ob.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
# Shared, unlettered shell. The two tenants own separate lettering collections, geometry and circuits.
chili=mat('Glazed oxblood','76231b',.34,grain=('a93825',4,(1,1,1),.0006))
marble=mat('Rice aggregate','aead9f',.44,grain=('d2d2c5',80,(1,1,1),.0013))
cement=mat('Slate green','495954',.51,grain=('65736a',17,(1,1,1),.0011))
honey=mat('Beech','ad7148',.41,grain=('ddad75',3.1,(16,16,1),.0016))
sesame=mat('Seed','d9b875',.63)
dough=mat('Wheat crumb','d98738',.63,grain=('f2cb87',71,(1,1,1),.002))
toast=mat('Browned crust','853817',.55,grain=('df8b36',22,(1,1,1),.002))
raisin=mat('Raisin','482310',.47)
scallion=mat('Greens','609140',.55)
glasssteel=mat('Blued steel','525758',.3,.63)
brand=umber
font=b.data.fonts.load(str(D/'Old.otf'));font.name=pre+'Proof SC'
with (D/'Strings.csv').open(encoding='utf-8-sig') as cf:copy={r['Key']:r for r in csv.DictReader(cf)}
types=b.data.collections.new(pre+'85 Text');C.children.link(types)
letter=object_(pre+'85 Text',None,types,root)
plates=[]
def label(key,x,y,z,sz,m=paper):
    key=tag+'.'+key
    for code,mul,dy in [('zh-CN',1,.204),('en',.504,-.473)]:
        n=key+' '+code
        txt=b.data.curves.new(n,'FONT');txt.body=copy[key][code];txt.font=font;txt.align_x='CENTER';txt.align_y='CENTER'
        txt.size=sz*mul;txt.extrude=.0005;txt.resolution_u=4;txt.materials.append(m)
        o=object_(n,txt,types,letter);o.location=(xmax-x,-80-y,z+dy*sz);o.rotation_euler=(pi/2,0,pi)
        o['Key']=key;o['Locale']=code;o['Review']=copy[key]['Status'];plates.append(o)
def medallion(x,y,z,r,m):
    mesh([(x+r*cos(i*pi/24),y,z+r*sin(i*pi/24)) for i in range(48)],[tuple(range(48))],m)
def slab(x,y,w,d,h,body=oak,cap=counter):
    box(x,y,.049,w-.075,d-.065,.098,bronze)
    box(x,y,(h+.046)/2,w-.02,d-.02,h-.15,body)
    box(x,y,h-.026,w,d,.052,cap)
    for j in range(round(w/.42)):
        u=x-w/2+(j+.5)*w/round(w/.42)
        box(u,y-d/2+.001,(h+.046)/2,w/round(w/.42)-.018,.019,h-.163,body)
        box(u,y-d/2-.012,h-.144,.109,.021,.014,brass)
def bag(x,y,z,w=.207):
    h=w*1.45
    box(x,y,z+h/2,w,.55*w,h,linen)
    box(x,y,z+h,w*.96,w*.49,.001,bronze)
    box(x,y,z+h*.12,w*1.001,.551*w,.035,brand)
    for d in [-1,1]:
        line([(x+.273*w*cos(a*pi/12),y+d*.278*w,z+h-.012+.458*w*sin(a*pi/12)) for a in range(13)],.003,bronze,5)
    medallion(x,y-w*.285,z+h*.56,w*.146,brand)
def register(x,y,z):
    rounded(x,y,z+.013,.328,.214,.026,.017,black)
    box(x,y,z+.121,.078,.052,.19,glasssteel)
    rounded(x,y,z+.266,.393,.046,.231,.019,black)
    box(x,y+.024,z+.266,.365,.004,.206,petrol)
    medallion(x,y-.024,z+.25,.019,bronze)
    rounded(x+.301,y-.088,z+.038,.137,.192,.076,.014,black)
    box(x+.301,y-.088,z+.078,.116,.132,.005,petrol)
    for j in range(3):box(x-.312,y-.075,z+.001+j*.0015,.082,.159,.0015,paper,j*.18)
def scuff(x,y,z,k):
    for j in range(7):
        a=.64*j
        rod((x+k*cos(a),y+k*sin(a),z+.00049),(x+k*cos(a+.61),y+k*sin(a+.61),z+.00049),.00062,linen,4)
def tilewall(x,y,z,w,h,n,m,shade,grout=paper):
    box(x,y+.018,z,w,.023,h,grout)
    for i in range(n):
        for j in range(m):
            box(x-w/2+(i+.5)*w/n,y,z-h/2+(j+.5)*h/m,w/n-.004,.016,h/m-.004,shade)

# Optional independent daylight rig for the standalone proof.
sun=b.data.lights.new('Old sun','SUN')
sun.angle=.17;sun.color=(1,.892,.747)
driver(sun,'energy','Night','2.6*(1-v)')
suno=object_('Old sun',sun,C,root);suno.rotation_euler=(radians(-42),radians(-28),radians(2))
driver(s.world.node_tree.nodes['Background'].inputs[1],'default_value','Night','0.72-0.697*v')
# The region above the ground-floor shop uses low-cost window bays, grilles and individual utility runs.
blue=mat('Faded cobalt','235173',.53,grain=('4b7597',7,(1,1,2),.0011))
plasters=[mat('Plaster '+str(i),c,.79,grain=(h,3,(1,1,.61),.003)) for i,(c,h) in enumerate([
    ('b79d7f','eadbc0'),('94897c','dcd7c5'),('bd8061','d8b08f'),('9a9e90','dbdacb')])]
pane=mat('Sky behind blinds','475354',.26,.38)
haze=mat('Warm lit windows','ba9570',.4,.17,glow=('Night',2.18))
patina=mat('Rain residue','827669',.72,grain=('a99780',8,(8,8,1),.0011))
red=mat('Fruit','bd3725',.33)
lime=mat('Produce','8fac44',.38)
orange=mat('Tangerine','eb8e22',.52)
asphalt=mat('Roof felt','555653',.75,grain=('757879',8,(2,1,1),.002))
def wheelring(x,y,z,r,c,m,n=26):
    pts=[(x+r*cos(2*pi*j/n),y,z+r*sin(2*pi*j/n)) for j in range(n+1)]
    line(pts,c,m,6)
def exterior():
    module('11 Apartments')
    stucco=plasters[index]
    box(mid,(dep+.43)/2,4.2+(height-4.2)*.5,w-.06,dep-.46,height-4.2,stucco)
    box(mid,.218,4.094,w-.05,.428,.212,stucco)
    box(mid,.14,4.218,w-.064,.224,.044,patina)
    for level in range(floors-1):
        z=4.2+level*3.46
        # Stains are set behind the sill rail and secondary metalwork, not painted on the shop glass.
        box(mid,.327,z+3.405,w-.06,.204,.11,stucco)
        box(mid,.404,z+.181,w-.074,.055,.257,stucco)
        spans=3 if w<9 else 4
        span=(w-.62)/spans
        for j in range(spans):
            x=.31+span*(j+.5);ww=span-.545
            warm=(index+j*2+level)%3==0
            box(x,.39,z+1.829,ww+.14,.084,1.921,patina)
            box(x,.339,z+1.825,ww,.024,1.786,haze if warm else pane)
            for k in [-1,0,1]:box(x+k*ww*.495,.299,z+1.824,.054,.068,1.853,milk if index%2 else gun)
            for dz in [.923,2.271,2.734]:box(x,.294,z+dz,ww+.038,.079,.05,steel)
            box(x,.289,z+.846,ww+.181,.282,.11,counter if index==0 else cement)
            for k in range(3):
                xx=x+R(-.42,.42)*ww;h=R(.123,.557)
                box(xx,.427,z+.793-h/2,R(.017,.079),.008,h,patina)
            if (j+level+index)%2:
                for k in range(7):
                    box(x+ww*.244,.324,z+2.169-k*.062,.439*ww,.007,.042,linen if warm else glasssteel)
            if (j+index+level)%3==0:
                for xx in [x-ww*.5,x+ww*.5]:box(xx,.224,z+1.213,.023,.196,.758,gun)
                for zz in [z+.906,z+1.557]:
                    rod((x-ww*.5,.119,zz),(x+ww*.5,.119,zz),.018,gun)
                for q in range(10):
                    xx=x-ww*.48+q*ww*.106
                    rod((xx,.119,z+.91),(xx,.119,z+1.551),.008,gun,5)
            elif (j+index)%2:
                # AC drip pipe, wall brackets, stamped front fan guard.
                box(x,.227,z+.466,.881,.373,.492,milk)
                for xx in [x-.316,x+.316]:box(xx,.24,z+.204,.042,.379,.042,glasssteel)
                medallion(x-.141,.038,z+.477,.196,gun)
                for q in range(11):box(x-.141,.033,z+.477+(q-5)*.033,.387,.009,.009,steel)
                for q in range(7):box(x+.267,.031,z+.429+(q-3)*.037,.183,.014,.011,glasssteel)
                line([(x+.432,.254,z+.42),(x+.589,.254,z+.42),(x+.589,.254,z+.111),(x+.589,.432,z+.111)],.022,steel)
        for k in range(3):
            x=.19+k*(w-.38)/2
            if k==1 and w<9:continue
            rod((x,.197,z),(x,.197,z+3.46),.041,steel)
            for dz in [.22,2.76]:cyl(x,.197,z+dz,.052,.044,gun)
    flush('Upper bays and split units')
    module('12 Roof')
    box(mid,dep/2,height+.007,w-.083,dep-.069,.014,asphalt)
    for x in (.106,w-.106):box(x,dep/2,height+.186,.124,dep-.102,.37,stucco)
    for y in (.119,dep-.119):box(mid,y,height+.186,w-.092,.133,.37,stucco)
    for j in range(4):box((j+1)*w/5,dep/2,height+.019,.029,dep-.45,.01,gun)
    box(w-1.923,dep-2.34,height+.824,2.629,3.169,1.62,stucco)
    box(w-1.923,dep-2.34,height+1.663,2.818,3.373,.107,cement)
    box(w-1.923,dep-3.934,height+.761,.911,.028,1.484,glasssteel)
    for k in range(2):
        x=1.977+1.371*k;y=dep*.557
        cyl(x,y,height+.161,.546,.281,cement,20)
        cyl(x,y,height+.951,.476,1.322,steel,22)
        for zz in [.353,.702,1.31,1.57]:cyl(x,y,height+zz,.492,.042,glasssteel,20)
        cyl(x,y,height+1.63,.234,.047,gun,18)
        line([(x,y-.437,height+.38),(x,y-.79,height+.38),(x,y-.79,height+.044),(x,2.0,height+.044)],.033,steel)
    flush('Roof tanks and access')
def walls():
    module('01 Floor')
    box(mid,dep/2,-.069,w-.016,dep,.102,gun)
    for i in range(int(w/.5)):
        for j in range(16):
            box(i*.5+.25,j*.5+.25,-.009,.498,.498,.018,[marble,cement,floor,counter][index])
    box(mid,(dep+8)/2,-.009,w-.02,dep-8,.018,cement)
    flush('Ground and tile')
    module('02 Enclosure')
    for x in (.089,w-.089):
        box(x,dep/2,1.997,.159,dep,3.994,plasters[index])
        box(x+(.084 if x<1 else -.084),4.01,.291,.014,7.598,.578,cement)
        flush('Side')
    box(mid,dep-.086,1.996,w-.312,.159,3.992,plasters[index])
    box(mid,7.727,1.898,w-.326,.156,3.796,wall)
    box(w-1.216,7.627,1.091,1.161,.038,2.182,gun)
    box(w-1.216,7.6,1.064,1.042,.023,2.107,cement)
    box(w-.779,7.566,.996,.109,.051,.033,steel)
    flush('Staff partition')
    box(mid,dep/2,3.794,w-.321,dep,.405,wall)
    for x in [mid-1.963,mid+1.963]:
        for y in [2.276,5.545]:
            for j in [-1,1]:rod((x,y+.498*j,3.59),(x,y+.498*j,3.142),.009,gun)
            box(x,y,3.122,.211,1.345,.064,gun)
            for j in [-1,1]:box(x+.051*j,y,3.081,.074,1.292,.019,lamp)
    flush('Lighting rails')
def graphic(x,y,z,k,m):
    if tag=='S01':
        for h in [-.227,.227]:box(x,y,z+h*k,.641*k,.006,.043*k,m)
        for j in [-1,0,1]:box(x+j*.21*k,y,z,.046*k,.006,.476*k,m)
    elif tag=='S02':
        for j in [-1,1]:wheelring(x+.226*k*j,y,z-.102*k,.157*k,.015*k,m,14)
        line([(x-.226*k,y,z-.103*k),(x-.077*k,y,z+.152*k),(x+.127*k,y,z+.152*k),(x+.226*k,y,z-.103*k)],.018,m)
    elif tag=='S04':
        medallion(x,y,z-.08*k,.236*k,m)
        leaf=[(x+u*k,y,z+v*k) for u,v in [(0,.182),(.049,.382),(.327,.398),(.201,.216)]]
        mesh(leaf,[(0,1,2,3)],m)
    else:
        mesh([(x+.342*k*cos(t*pi/18),y,z-.245*k*sin(t*pi/18)) for t in range(19)],[tuple(range(19))],m)
        for q in [-1,0,1]:line([(x+k*(q*.121+.029*cos(t*.93)),y,z+k*(.04+t*.039)) for t in range(8)],.015*k,m)
def storefront():
    module('03 Shopfront')
    for side in [-1,1]:
        x=mid+side*(mid+1.19)/2;w0=mid-1.19
        box(x,.224,.224,w0,.328,.448,brand)
        box(x,.229,1.624,w0,.014,2.352,glass)
        for j in [-1,0,1]:
            box(x+(w0*.5-.034)*j,.222,1.626,.066,.093,2.361,gun)
        for zz in [.451,2.516]:box(x,.219,zz,w0,.103,.049,brass if index==3 else steel)
        box(mid+side*1.232,.235,1.4,.104,.47,2.8,brand)
        box(mid+side*1.162,.119,1.4,.036,.059,2.8,gun)
        box(mid+side*1.162,.273,1.4,.036,.059,2.8,gun)
        for j in range(7):box(x+(j-3)*.255,.22,1.078,.113,.002,.011,paper)
        flush('Window')
    # Clear channel y=0.149..0.243, into the headbox.
    box(mid,.223,3.451,w-.028,.446,1.082,brand)
    for a,c in [(.013,.149),(.243,.442)]:box(mid,(a+c)/2,2.855,w-.04,c-a,.11,gun)
    box(mid,-.071,3.438,w-.351,.173,.992,brand)
    for zz in [2.992,3.898]:
        box(mid,-.161,zz,w-.41,.015,.029,brass if index>1 else steel)
    for xx in [-1,1]:
        box(mid+xx*(mid-.452),-.171,3.422,.091,.059,.799,logo)
    graphic(mid-1.805,-.18,3.426,.749,logo)
    label('Front',mid+.312,-.179,3.448,.493 if tag!='S04' else .419,logo)
    if tag in ('S04','S05'):
        for j in range(int(w*2)):
            x=.282+j*(w-.558)/(int(w*2)-1)
            mat1=brand if j%2 else linen
            pts=[(x+u,y,z) for y,z in [(.013,2.974),(-1.131,2.733),(-1.131,2.579)] for u in [-.249,.249]]
            mesh(pts,[(0,1,3,2),(2,3,5,4)],mat1)
        for x in [.277,w-.277]:
            rod((x,.01,2.804),(x,-1.131,2.72),.017,steel)
    else:
        box(mid,-.327,2.847,w-.304,.747,.08,gun)
        box(mid,-.645,2.798,w-.424,.037,.017,logo)
    flush('Header awning emblem')
    module('04 Roll')
    # Forty slats use a single mesh. Translation and visible length are clamped inside the housing.
    box(0,0,-.035,2.339,.038,.07,gun)
    box(0,-.024,-.035,2.339,.017,.063,glasssteel)
    box(0,.02,-.035,2.339,.009,.063,steel)
    slat=flush('Shutter blade 01')
    for j in range(40):
        o=slat if j==0 else object_(pre+'Shutter blade %02d'%(j+1),slat.data,col,p)
        o.location=(mid,.193,2.86)
        driver(o,'location',tag+'Closed',f'2.86-max(0,2.8*v-{.07*(j+1):.4f})',2)
        driver(o,'scale',tag+'Closed',f'min(1,max(.00001,40*v-{j}))',2)
    box(0,0,.03,2.339,.064,.06,black)
    o=flush('Shutter foot');o.location=(mid,.193,2.8);driver(o,'location',tag+'Closed','2.8*(1-v)',2)
def effector():
    # Shared structure, independently removable service desk, open staff paths at both ends.
    module('21 Handover')
    slab(mid,5.528,3.448,.832,.937,brand,steel if index in (1,2) else counter)
    register(mid-.923,5.491,.937)
    for j in range(2):bag(mid+.354+j*.438,5.431,.937,.245 if index!=1 else .202)
    box(mid+.229,5.071,.616,.867,.062,.379,brand)
    label('Collect',mid+.229,5.028,.616,.204,logo)
    for i in range(16):
        box(mid+R(-1.6,1.6),5.11,.915,R(.013,.078),.004,R(.001,.005),patina)
    scuff(mid-.204,5.312,.937,.049)
    for j in range(12):
        x=mid+R(-.83,.83)
        box(x,R(.32,4.94),.0004,R(.026,.112),.002,.00066,patina,R(-.464,.802))
    flush('Service and worn surface')
def bottle(x,y,z,m,k=1.):
    turn(x,y,z,[(.037*k,0),(.042*k,.016*k),(.042*k,.164*k),(.018*k,.197*k),(.017*k,.227*k)],m,8)
    cyl(x,y,z+.228*k,.019*k,.018*k,black,8)
    turn(x,y,z,[(.043*k,.042*k),(.043*k,.13*k)],paper,8,False)
def package(x,y,z,m,h=.178):
    box(x,y,z+h*.5,.117,.128,h,m)
    box(x,y-.065,z+h*.547,.092,.002,.042,paper)
    box(x,y-.066,z+h*.165,.098,.002,.013,linen)
def stockrack(n,x,y,ang,mode):
    module(n,(x,y,0),ang)
    hh=2.382 if mode!='centre' else 1.254
    width=1.785
    box(0,.207,hh/2,width,.057,hh,cement if mode!='cold' else milk)
    box(0,0,.086,width,.436,.171,gun)
    for i in [-1,1]:box(i*.869,0,hh*.5,.048,.427,hh,steel)
    rows=6 if mode!='centre' else 3
    for j in range(rows):
        z=.195+j*.356
        box(0,0,z-.014,width-.048,.412,.028,steel)
        box(0,-.211,z-.021,width-.014,.012,.047,brand)
        for k in range(10):
            if (2*k+j)%11==0:continue
            u=(k-4.5)*.158;v=R(-.105,-.044)
            m=[blue,rust,petrol,umber,red,sage,linen][(j+k//3)%7]
            if mode=='cold' or (mode=='centre' and j==0):bottle(u,v,z,m,1.21)
            else:package(u,v,z,m,.207+.048*(k//4%2))
        for k in [-1,0,1]:box(.559*k,-.219,z-.021,.104,.005,.042,paper)
    box(0,0,hh-.036,width,.469,.072,brand)
    if mode=='cold':
        box(0,-.237,1.22,1.721,.011,2.057,glass)
        box(0,-.247,2.283,width,.051,.152,light)
        for k in [-1,1]:box(.083*k,-.27,1.264,.031,.042,.466,steel)
        box(0,-.252,1.196,.046,.036,2.177,gun)
    flush('Cold drinks' if mode=='cold' else 'Grocery shelf')
def cartons(x,y,z,n):
    for j in range(n):
        box(x,y,z+.138+j*.277,.453,.389,.274,linen)
        box(x,y,z+.138+j*.277,.059,.391,.275,patina)
        box(x+.122,y-.197,z+.162+j*.277,.122,.003,.074,paper)
def grocery():
    for j in range(3):
        stockrack('31 Fridge '+str(j),.464,1.56+j*1.798,pi/2,'cold')
        stockrack('32 Staples '+str(j),w-.464,1.56+j*1.798,-pi/2,'grocery')
    for side in [-1,1]:
        stockrack('33 Island '+str(side),mid+side*1.714,2.582,-side*pi/2,'centre')
    for j in range(2):stockrack('34 Back stock '+str(j),mid-.917+j*1.842,7.359,0,'grocery')
    module('35 Window displays')
    for x in [mid-2.619,mid+2.619]:
        slab(x,.562,1.302,.465,.65,brand,honey)
        for j in range(7):bottle(x-.49+j*.163,.58,.65,[orange,petrol,umber][j//3],1.248)
        cartons(x,.932,0,2)
    flush('Window stock')
def bike(x,y,z,m,ang=0):
    # A local bicycle module, independently replaceable.
    module('36 Bicycle',(x,y,z),ang)
    for a in [-.55,.55]:
        wheelring(a,0,.335,.309,.026,black,30);wheelring(a,0,.335,.28,.009,steel,24)
        for j in range(12):
            t=j*pi/6
            rod((a,0,.335),(a+.279*cos(t),0,.335+.279*sin(t)),.0025,steel,4)
        rod((a,-.054,.335),(a,.054,.335),.019,gun)
    line([(-.55,0,.335),(-.16,0,.772),(.398,0,.765),(.005,0,.326),(-.55,0,.335)],.022,m)
    rod((.005,0,.326),(-.18,0,.846),.022,m)
    rod((-.179,0,.846),(-.223,0,.934),.015,steel)
    rounded(-.214,0,.947,.241,.153,.036,.054,black)
    for t in [-1,1]:rod((.55,.046*t,.335),(.355,0,.831),.015,m)
    rod((.355,0,.831),(.329,0,.963),.017,steel)
    rod((.327,-.308,.96),(.327,.308,.96),.014,steel)
    for t in [-1,1]:
        rod((.327,.184*t,.96),(.327,.309*t,.96),.022,black)
        rod((0,t*.072,.326),(.103*t,.074*t,.268*t+.326),.009,steel)
        box(.103*t,.129*t,.268*t+.326,.063,.129,.019,gun)
    wheelring(.003,-.061,.326,.084,.012,gun,15)
    rod((-.149,.029,.339),(-.231,.145,.006),.008,gun)
    flush('Frame drivetrain and stand')
def workshop():
    for j in range(2):
        x=.947 if not j else w-.947
        for h in range(2):bike(x,1.793+h*2.23,0,[chili,orange,blue,petrol][2*j+h],pi*.5)
    bike(mid-2.642,.896,0,blue)
    bike(mid+2.642,.896,0,chili)
    module('37 Mechanics')
    slab(mid,7.137,5.346,.808,.916,blue,steel)
    box(mid,7.539,1.933,5.341,.045,1.632,cement)
    for j in range(5):
        x=mid-2.077+j*1.014
        if j<2:wheelring(x,7.436,1.987,.344,.027,black,24)
        else:
            for k in range(4):
                u=x+(k-1.5)*.192
                rod((u,7.481,2.341),(u,7.481,1.893),.023,steel)
                cyl(u,7.481,1.88,.036,.19,[blue,chili,honey,black][k])
                wheelring(u,7.481,2.389,.051,.01,steel,10)
    for j in range(6):
        package(mid-2.184+j*.172,7.027,.916,[honey,black,chili][j%3])
        bottle(mid+1.222+j*.155,7.037,.916,umber,1.27)
    for j in range(2):
        x=mid+(-1 if j==0 else 1)*2.151
        slab(x,3.505,1.13,.675,.859,blue,steel)
        for k in range(4):box(x,3.147,.174+k*.16,.821,.042,.036,steel)
        for k in range(7):box(x+R(-.304,.301),3.444+k*.023,.869,.291,.024,.016,gun if k%2 else steel,R(-.47,.388))
        for k in range(4):cyl(x+.287,3.586,.914+k*.105,.189,.1,black,22)
    # Oil pan, air compressor and hose sit beside the bench, outside the walking strip.
    rounded(1.261,6.369,.036,.602,.466,.072,.079,gun)
    rounded(1.261,6.369,.072,.532,.419,.006,.044,umber)
    rod((.741,6.88,.346),(1.789,6.88,.346),.256,chili,20)
    for x in [.928,1.592]:box(x,6.88,.112,.123,.396,.224,gun)
    box(1.201,6.88,.659,.378,.281,.176,steel)
    for i in range(3):wheelring(1.701,6.611,.413,.211+i*.017,.011,black,20)
    for x in [w-1.091,w-1.677]:cartons(x,6.29,0,3)
    flush('Benches tools tyres and compressor')
def crate(x,y,z,m,typ):
    box(x,y,z+.082,.589,.49,.157,grain)
    for side in [-1,1]:
        for h in [.042,.135]:box(x,y+.248*side,z+h,.596,.024,.048,honey)
        box(x+.297*side,y,z+.09,.019,.49,.186,honey)
    for i in range(4):
        for j in range(3):
            if typ%3==0 and (i==3 or (j==1 and i==1)):continue
            u=x+(i-1.5)*.137+R(-.005,.005);v=y+(j-1)*.142+R(-.005,.005)
            r=R(.052,.064)
            turn(u,v,z+.16,[(q*r,t*r) for q,t in [(.573,0),(.976,.412),(.945,1.349),(.59,1.76),(.144,1.61)]],m,7)
            rod((u,v,z+.16+1.61*r),(u+.008,v,z+.16+1.915*r),.004,olive,4)
    box(x,y-.261,z+.112,.153,.005,.088,paper)
def market():
    for j in [-1,1]:
        module('38 Produce '+str(j))
        x=mid+j*1.794
        slab(x,2.777,1.289,2.234,.714,petrol,honey)
        for h in range(4):
            for t in [-1,1]:
                crate(x+.313*t,1.964+.539*h,.714,[orange,red,lime,scallion][(h+t+j)%4],h+t+j)
        x=mid+j*2.414
        slab(x,.721,2.003,.666,.649,petrol,grain)
        for n in range(3):crate(x-.632+.632*n,.742,.649,[orange,lime,red][n],1)
        for i in range(3):cartons(mid+j*3.417,1.756+i*.445,0,1+i%3)
        flush('Fresh bins and half empty crates')
    stockrack('39 Refrigeration',mid-.748,7.354,0,'cold')
    module('40 Scale')
    rounded(mid+1.212,5.492,.982,.38,.31,.09,.023,black)
    rounded(mid+1.212,5.492,1.041,.394,.308,.029,.027,steel)
    rod((mid+1.296,5.611,1.022),(mid+1.296,5.611,1.384),.014,steel)
    box(mid+1.296,5.611,1.35,.286,.059,.146,black)
    box(mid+1.296,5.576,1.35,.239,.011,.091,petrol)
    for i in range(3):cartons(mid+.61+i*.493,7.184,0,4-i)
    for i in range(8):
        box(mid-1.173+R(-.064,.064),3.257+R(-.069,.075),.0014,.037,.018,.002,scallion,i)
    flush('Scale and hand-packed stock')

def bowl(x,y,z,food=False,n=20):
    turn(x,y,z,[(.049,0),(.051,.013),(.076,.027),(.113,.088),(.119,.103),(.112,.106),(.079,.053),(.049,.019),(.002,.017)],snow,n)
    turn(x,y,z,[(.105,.073),(.111,.082)],petrol,n,False)
    turn(x,y,z,[(.114,.09),(.117,.095)],chili,n,False)
    if food:
        cyl(x,y,z+.077,.096,.004,toast,n)
        for j in range(8):
            pts=[]
            for i in range(16):
                a=(i*.27+j)*1.40
                r=.051+.021*sin(a*3+j)
                pts.append((x+r*cos(a),y+r*sin(a),z+.079+j*.0014+.001*sin(i)))
            line(pts,.0027,dough,5)
        for j in range(12):box(x+R(-.053,.048),y+R(-.039,.058),z+.094,.009,.006,.006,scallion,j*1.48)
def holder(x,y,z):
    cyl(x,y,z+.079,.048,.158,steel,14)
    cyl(x,y,z+.157,.041,.007,black)
    for j in range(13):
        a=j*2.4
        rod((x+.025*cos(a),y+.025*sin(a),z+.154),(x+.044*cos(a),y+.044*sin(a),z+R(.254,.299)),.0045,grain,5)
def condiments(x,y,z):
    rounded(x,y,z+.011,.354,.149,.022,.013,oak,3)
    holder(x-.114,y,z+.022)
    for j in range(2):
        u=x+.011+.109*j
        turn(u,y,z+.022,[(.035,0),(.041,.012),(.04,.073),(.027,.106),(.019,.119)],umber if j else chili,14)
        cyl(u,y,z+.149,.024,.018,steel)
        rod((u,y,z+.141),(u-.038,y,z+.167),.006,steel)
def kettle(x,y,z):
    turn(x,y,z,[(.154,0),(.166,.022),(.168,.362),(.182,.367),(.177,.39),(.159,.383),(.153,.016)],steel,28)
    cyl(x,y,z+.384,.175,.011,glasssteel,24)
    cyl(x,y,z+.401,.045,.028,black,16)
    for sign in (-1,1):rod((x+.157*sign,y,z+.29),(x+.234*sign,y,z+.29),.017,black)
def steamer(x,y,z,n=3):
    for j in range(n):
        u=z+j*.096
        cyl(x,y,u+.048,.158,.095,honey,20)
        for h in [.015,.081]:cyl(x,y,u+h,.163,.012,grain,20)
    cyl(x,y,z+n*.096+.009,.169,.018,grain,22)
    for i in range(9):
        t=(i-4)*.033
        box(x+t,y,z+n*.096+.02,.03,2*(.157**2-t*t)**.5,.009,honey)
    rod((x-.041,y,z+n*.096+.038),(x+.041,y,z+n*.096+.038),.014,oak)

bake=False
def booth(y0,length,side):
    x=.529 if side<0 else w-.529
    box(x,y0,.17,.688,length,.34,oak)
    for i in range(4):
        y=y0+(i-1.5)*length/4
        rounded(x-side*.061,y,.397,.596,length/4-.01,.114,.045,sage if bake else chili)
        rounded(x+side*.241,y,.755,.111,length/4-.01,.812,.039,sage if bake else chili)
        for u in range(7):
            cyl(x+side*.183,y+(u-3)*length/28,.777,.009,.736,honey if bake else umber,6)
    box(x+side*.241,y0,1.168,.211,length,.035,oak)
def table(x,y,side):
    rounded(x,y,.023,.522,.564,.046,.083,gun)
    cyl(x,y,.356,.063,.656,gun)
    rounded(x,y,.707,.861,.832,.058,.042,honey if bake else grain)
    rounded(x,y,.741,.848,.818,.012,.036,counter if bake else milk)
    cx=x-side*.642
    for dx in (-1,1):
        for dy in (-1,1):
            rod((cx+.208*dx,y+.206*dy,.01),(cx+.16*dx,y+.162*dy,.44),.021,oak,8)
            cyl(cx+.208*dx,y+.206*dy,.013,.023,.026,gun,8)
    rounded(cx,y,.455,.439,.454,.055,.095,oak)
    rounded(cx,y,.493,.425,.441,.024,.093,clay if bake else chili)
    for i in (-1,1):rod((cx-side*.192,y+.176*i,.447),(cx-side*.259,y+.176*i,.887),.019,oak)
    rounded(cx-side*.256,y,.819,.049,.425,.169,.02,oak)
def shade(x,y,z,k=1):
    cyl(x,y,3.572,.083,.044,gun)
    rod((x,y,3.55),(x,y,z+.15*k),.008,bronze)
    if bake:
        turn(x,y,z,[(u*k,v*k) for u,v in [(.25,0),(.26,.017),(.182,.058),(.121,.142),(.064,.168),(.047,.23)]],umber,28,False)
        cyl(x,y,z+.22*k,.051*k,.103*k,brass)
        cyl(x,y,z+.005*k,.239*k,.012,light,28)
    else:
        turn(x,y,z,[(u*k,v*k) for u,v in [(.128,0),(.173,.044),(.177,.355),(.125,.43)]],lamp,24)
        for j in range(8):cyl(x,y,z+(.061+j*.041)*k,.179*k,.0045,bronze,22)
        for zz in (.007,.429):cyl(x,y,z+zz*k,.133*k,.039*k,gun,22)
def kitchen():
    module('42 Tables')
    for side in [-1,1]:
        booth(2.811,3.479,side)
        x=1.336 if side<0 else w-1.336
        for j in range(2):
            y=1.984+1.678*j
            table(x,y,side);condiments(x,y+.293,.747)
            if j:bowl(x,y-.041,.747,side<0)
            else:scuff(x-.116,y-.098,.747,.041)
            for k in [-1,1]:rod((x-.148,y-.243+k*.012,.754),(x+.143,y-.212+k*.012,.754),.005,grain)
        x=mid+side*1.887
        for y in [2.234,3.728]:
            table(x,y,-side);holder(x+.198,y+.216,.747)
            if y>3:bowl(x,y,.747)
            shade(x,y,2.391,.873)
    flush('Dining')
    module('43 Dumpling kitchen')
    slab(mid-.331,7.19,5.872,.824,.931,glasssteel,steel)
    tilewall(mid-.331,7.601,1.61,5.976,1.676,31,8,milk)
    box(mid-.311,7.037,2.332,6.051,1.098,.581,steel)
    for i in range(36):box(mid-3.052+i*.157,6.477,2.314,.074,.023,.408,glasssteel)
    box(mid-.311,7.114,3.088,2.091,.744,.942,glasssteel)
    for i in range(3):
        kettle(mid-2.661+i*.574,7.134,.931)
        steamer(mid-.69+i*.425,7.124,.931,2+i)
        for j in range(4):bowl(mid+.935+i*.341,7.16,.931+.045*j,False,12)
    steamer(mid+1.245,5.579,.937,2)
    for i in range(2):
        shade(mid-.526+1.052*i,5.364,2.343,.915)
    for side in [-1,1]:
        x=mid+side*2.884
        slab(x,.671,2.126,.531,.661,oak,grain)
        for i in range(4):steamer(x-.694+i*.458,.676,.661,2+i%2)
    flush('Steamers and service')
def lighting():
    module('60 Lights')
    for x in [mid-1.953,mid+1.953]:
        for y in [2.276,5.545]:
            area('Room',(x,y,3.033),(x,y,.47),163 if index!=1 else 172,2.361,2.477,(1,.888,.761) if index in (2,3) else (.927,.971,1))
    area('Soffit',(mid,.313,2.684),(mid,-1.72,0),65,3.45,.307,(1,.812,.601),'Sign')
    area('Counter',(mid,6.249,2.34),(mid,5.671,1.02),77,2.193,.554)
routes={};entrances=[];cams=[]
for index,(tag,lot) in enumerate(lots.items()):
    xmin,xmax,ymin,ymax=[int(lot[k])/100 for k in ['Xmin_cm','Xmax_cm','Ymin_cm','Ymax_cm']]
    w=xmax-xmin;mid=w*.5;dep=ymax-ymin;cx=xmax-mid
    floors=int(lot['Floors']);height=4.2+3.46*(floors-1)
    brand=[petrol,blue,olive,chili][index]
    pre=tag+' ';zone=b.data.collections.new(tag);C.children.link(zone)
    base=object_('CTRL '+tag,None,zone,root);base.location=(xmax,ymax,0);base.rotation_euler.z=pi
    exterior();walls();storefront();effector()
    [grocery,workshop,market,kitchen][index]()
    lighting()
    routes[tag]={'z':0,'pts':[[cx,-79],[cx,-80],[cx,-84.621]]}
    entrances.append([tag,cx,-80,0,2.288,2.8,cx,-84.621,cx-.354,-85.431,.937])
    cams.append((tag+' Inside',(cx,-80.486,1.53),(cx,-85.427,1.353),18.,0))
cams.extend([('West pair',(-36.635,-67.55,1.53),(-39.317,-80,1.53),22,.195),
    ('Market',(-29.218,-72.255,1.53),(-25.07,-80,1.53),25,.139),
    ('Row',(-28.499,-54.971,4.003),(-28.499,-80,4.003),21,.036)])
cameras=b.data.collections.new('Old 90 Cameras');C.children.link(cameras)
for name,pos,aim,lens,shift in cams:
    cam=b.data.cameras.new('Old '+name);cam.lens=lens;cam.shift_y=shift;cam.clip_start=.025
    o=object_('Old '+name,cam,cameras,root);o.location=pos;o.rotation_euler=(V(aim)-V(pos)).to_track_quat('-Z','Y').to_euler()
    if name=='West pair':s.camera=o
with (D/'Cameras.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n');out.writerow(['Camera','X_m','Y_m','Z_m','AimX_m','AimY_m','AimZ_m','Lens_mm','ShiftY'])
    for name,a,c,mm,shift in cams:out.writerow([name,*a,*c,mm,shift])
with (D/'Entrances.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n');out.writerow('Tag X Y Z ClearWidth ClearHeight StopX StopY BagX BagY BagBaseZ'.split());out.writerows(entrances)
(D/'Routes.json').write_text(json.dumps(routes,indent=2)+'\n')
b.context.view_layer.update()
s.render.filepath='//Old_preview.png';b.context.preferences.filepaths.save_version=0
b.ops.file.pack_all();font.filepath='//Old.otf'
b.ops.wm.save_as_mainfile(filepath=str(D/'Old.blend'),compress=True)
print('Old',len(b.data.meshes),'meshes',len(s.objects),'objects',len(b.data.lights),'lights',sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),'tri',flush=True)
