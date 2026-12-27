"""Self-contained generators. Blender -b -t 1 --factory-startup -P build.py -- Bake or Noodle."""
import bpy as b
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin
from random import Random
import csv
D=Path(__file__).resolve().parent
import sys
shop=sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'Bake'
assert shop in ('Bake','Noodle')
bake=shop=='Bake'
pre=shop+' '
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.name=shop
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
s.cycles.transparent_max_bounces=6;s.cycles.sample_clamp_indirect=5;s.cycles.use_denoising=False
s.render.resolution_x=576;s.render.resolution_y=380;s.render.resolution_percentage=100
s.render.threads_mode='FIXED';s.render.threads=1;s.render.image_settings.file_format='PNG'
s.world=b.data.worlds.new(pre+'daylight');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.57,.72,.91,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.65
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.45
rng=Random(70804);R=rng.uniform
C=b.data.collections.new(shop);s.collection.children.link(C)
def object_(name,data,col=C,p=None):
    o=b.data.objects.new(name,data);col.objects.link(o);o.parent=p
    if data is None:o.empty_display_size=.16
    return o
root=object_('CTRL '+shop,None)
for key,val in [('Closed',0.),('Interior',1.),('Sign',1.)]:
    root[key]=val;root.id_properties_ui(key).update(min=0.,max=1.,soft_min=0.,soft_max=1.)
root['Anchor']='Local 8 x 7.80 m. Entry (4,0), walks to +Y.'
def driver(ob,field,prop,expr,idx=None):
    fc=ob.driver_add(field) if idx is None else ob.driver_add(field,idx)
    d=fc.driver;d.type='SCRIPTED';v=d.variables.new();v.name='v';v.type='SINGLE_PROP'
    v.targets[0].id=root;v.targets[0].data_path='["'+prop+'"]';d.expression=expr
def module(name,loc=(0,0,0),yaw=0):
    global col,p
    col=b.data.collections.new(pre+name);C.children.link(col)
    p=object_(pre+name,None,col,root);p.location=loc;p.rotation_euler.z=yaw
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
brand=umber if bake else chili
font=b.data.fonts.load(str(D/'Food.otf'));font.name=pre+'Proof SC'
with (D/'Strings.csv').open(encoding='utf-8-sig') as cf:copy={r['Key']:r for r in csv.DictReader(cf)}
types=b.data.collections.new(pre+'85 Text');C.children.link(types)
letter=object_(pre+'85 Text',None,types,root)
plates=[]
def label(key,x,y,z,sz,m=paper):
    key=shop+'.'+key
    for code,mul,dy in [('zh-CN',1,.204),('en',.504,-.473)]:
        n=key+' '+code
        txt=b.data.curves.new(n,'FONT');txt.body=copy[key][code];txt.font=font;txt.align_x='CENTER';txt.align_y='CENTER'
        txt.size=sz*mul;txt.extrude=.0005;txt.resolution_u=4;txt.materials.append(m)
        o=object_(n,txt,types,letter);o.location=(x,y,z+dy*sz);o.rotation_euler.x=pi/2
        o['Key']=key;o['Locale']=code;o['Review']=copy[key]['Status'];plates.append(o)
def medallion(x,y,z,r,m):
    mesh([(x+r*cos(i*pi/24),y,z+r*sin(i*pi/24)) for i in range(48)],[tuple(range(48))],m)
def emblem(x,y,z,k,m):
    def pen(points,w):
        for (u,v),(a,c) in zip(points,points[1:]):
            h=V((c-v,u-a)).normalized()*w
            poly=[(x+k*(i+h.x*q),y,z+k*(j+h.y*q)) for i,j,q in ((u,v,1),(a,c,1),(a,c,-1),(u,v,-1))]
            mesh(poly,[(0,1,2,3)],m)
    if bake:
        pen([(0,-.45),(0,.436)],.019)
        for side in [-1,1]:
            for j in range(3):
                v=-.288+j*.199
                pts=[(x+k*side*(.051+.238*t),y,z+k*(v+.244*t+.079*q*sin(t*pi))) for t,q in [(j/8,1) for j in range(9)]+[(j/8,-1) for j in range(7,0,-1)]]
                mesh(pts,[tuple(range(len(pts)))],m)
        pen([(-.328,-.327),(0,-.423),(.328,-.327)],.023)
    else:
        pts=[(x+k*.493*cos(i*pi/22),y,z-k*(.04+.36*sin(i*pi/22))) for i in range(23)]
        mesh(pts,[tuple(range(23))],m);pen([(-.193,-.455),(.193,-.455)],.037)
        for j in [-1,0,1]:pen([(j*.17+.034*sin(i*pi/5),.047+i*.034) for i in range(12)],.027)
def module_at(name,pos):
    module(name,pos)
def slab(x,y,w,d,h,body=oak,cap=counter):
    box(x,y,.049,w-.075,d-.065,.098,bronze)
    box(x,y,(h+.046)/2,w-.02,d-.02,h-.15,body)
    box(x,y,h-.026,w,d,.052,cap)
    for j in range(round(w/.42)):
        u=x-w/2+(j+.5)*w/round(w/.42)
        box(u,y-d/2+.001,(h+.046)/2,w/round(w/.42)-.018,.019,h-.163,body)
        box(u,y-d/2-.012,h-.144,.109,.021,.014,brass)
def bag(x,y,z,w=.207,logoM=brand):
    h=w*1.45
    box(x,y,z+h/2,w,.55*w,h,linen)
    box(x,y,z+h,w*.96,w*.49,.001,bronze)
    box(x,y,z+h*.12,w*1.001,.551*w,.035,brand)
    for d in [-1,1]:
        line([(x+.273*w*cos(a*pi/12),y+d*.278*w,z+h-.012+.458*w*sin(a*pi/12)) for a in range(13)],.003,bronze,5)
    emblem(x,y-w*.285,z+h*.55,.36*w,logoM)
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
module('01 Shell')
box(4,3.9,-.071,8,7.8,.096,gun)
for i in range(12):
    for j in range(12):
        ft=floor if bake else marble
        if i in (0,11) or (j in (0,9) and i in (1,10)):ft=rust if bake else cement
        box((i+.5)*8/12,(j+.5)*.65,-.0115,8/12-.002,.648,.023,ft)
flush('Tiles')
for x in (.055,7.945):
    box(x,3.9,1.852,.11,7.8,3.704,wall)
    side=1 if x<1 else -1
    box(x+.066*side,4,.613,.022,7.22,1.226,honey if bake else cement)
    for i in range(35):
        box(x+.081*side,.525+.205*i,.626,.015,.015,1.19,grain if bake else gun)
    box(x+.071*side,4,1.235,.056,7.22,.032,bronze)
    flush('Dado')
box(4,7.745,1.852,7.78,.11,3.704,wall)
flush('Back')
box(4,4.046,3.654,7.78,7.276,.116,wall if bake else cement)
for x in (1.182,6.818):
    box(x,3.902,3.567,.094,6.71,.056,bronze if bake else black)
    for j in range(7):
        y=.988+j*.962
        cyl(x,y,3.487,.051,.117,gun)
        cyl(x,y,3.425,.044,.008,lamp)
for i in range(12):
    if bake:box(4,.773+i*.568,3.564,4.536,.034,.06,grain)
    else:box(1.656+.426*i,3.94,3.491,.044,6.768,.202,gun)
flush('Baffles')
module('02 Shopfront')
for side in (-1,1):
    x=4+side*2.66
    box(x,.129,.181,2.68,.253,.362,brand)
    box(x,.136,1.684,2.68,.012,2.632,glass)
    for p1 in [-1,0,1]:
        box(x+1.28*p1,.133,1.681,.062,.134,2.638,oak if bake else gun)
    box(x,.115,.379,2.68,.205,.044,brass if bake else gun)
    box(4+side*3.91,.215,1.5,.18,.41,3.0,brand)
    box(4+side*1.365,.217,1.5,.09,.434,3.,brand)
    for y in (.128,.258):box(4+side*1.31,y,1.5,.02,.052,3.,brass if bake else steel)
    box(4+side*1.33,.02,1.48,.015,.012,2.904,logo)
    flush('Window and track')
box(4,.223,3.605,8,.436,1.01,brand)
for u,v in [(.005,.154),(.232,.441)]:box(4,(u+v)/2,3.05,8,v-u,.1,bronze if bake else black)
for x in (1.33,6.67):box(x,.193,3.05,2.66,.078,.1,bronze)
for side in (-1,1):
    for j in range(24):
        x=4+side*(1.24+.112*j)
        box(x,.003,3.586,.029,.006,.936,bronze if bake else umber)
flush('Lintel and cassette')
module('04 Badge')
emblem(3.427,.002,3.604,.609,logo)
label('Front',4.326,.002,3.602,.437,logo)
flush('Brand emblem')
module('03 Shutter')
N=40;pitch=3/N
box(0,0,-pitch/2,2.62,.034,pitch,gun)
box(0,-.022,-pitch/2,2.62,.012,pitch-.006,bronze if bake else glasssteel)
box(0,.02,-pitch/2,2.62,.006,pitch-.006,bronze if bake else glasssteel)
slat=flush('Shutter blade 01')
for j in range(N):
    ob=slat if j==0 else object_(pre+'Shutter blade %02d'%(j+1),slat.data,col,p)
    ob.location=(4,.193,3.06)
    driver(ob,'location','Closed',f'3.06-max(0,3*v-{(j+1)*pitch:.10f})',2)
    driver(ob,'scale','Closed',f'min(1,max(.00001,40*v-{j}))',2)
box(0,0,.03,2.614,.064,.060,black)
rail=flush('Shutter foot');rail.location=(4,.193,3.)
driver(rail,'location','Closed','3*(1-v)',2)
# Shared seating, tables and luminaires.
def booth(y0,length,side):
    x=.529 if side<0 else 7.471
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
def plate(x,y,z):
    turn(x,y,z,[(.074,0),(.112,.008),(.126,.021),(.123,.025),(.092,.011),(.001,.008)],snow,24)
def cup(x,y,z):
    turn(x,y,z,[(.036,0),(.044,.119)],paper,16);cyl(x,y,z+.119,.047,.012,black)
    turn(x,y,z,[(.039,.027),(.043,.083)],linen,16,False);emblem(x,y-.043,z+.055,.034,brand)
def tray(x,y,z,w,d,base):
    rounded(x,y,z+.012,w,d,.024,.022,base)
    rounded(x,y,z+.024,w-.032,d-.033,.003,.019,paper if bake else black)
def tongs(x,y,z):
    for i in [-1,1]:
        rod((x-.117,y,z+.006),(x+.104,y+i*.024,z+.006),.006,steel)
        rounded(x+.106,y+i*.024,z+.006,.069,.027,.012,.011,steel,3)
def bread(x,y,z,t=0,k=1.,a=0,n=12):
    fx,fy,fz=[(.108,.071,.092),(.064,.057,.069),(.168,.044,.074),(.055,.053,.054)][t]
    fx*=k;fy*=k;fz*=k
    def pt(dx,dy,dz):
        return (x+dx*fx*cos(a)-dy*fy*sin(a),y+dx*fx*sin(a)+dy*fy*cos(a),z+dz*fz)
    rings=[]
    for r,h in [(.78,0),(.96,.068),(1,.264),(.899,.618),(.598,.886),(.223,1.)]:
        rings.append([pt(r*cos(2*pi*i/n),r*sin(2*pi*i/n),h) for i in range(n)])
    loops(rings,toast if t!=3 else dough,True)
    if t in [0,2]:
        for j in range(3):
            q=(j-1)*.416
            body=[]
            for u in [-.54,-.24,0,.24,.54]:
                for v in [-.045,.045]:
                    d=q+u*.228+v
                    body.append(pt(d,u,1.012-.491*(d*d+u*u)))
            mesh(body,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(4)],dough)
    else:
        for j in range(6):
            dx,dy=R(-.398,.398),R(-.335,.335)
            cx,cy,cz=pt(dx,dy,1.008-.48*(dx*dx+dy*dy))
            box(cx,cy,cz,.006,.002,.0019,sesame if t==1 else raisin,R(0,2.46))
def crescent(x,y,z,k=1.):
    rings=[]
    for j in range(17):
        a=-1.1+j*2.2/16;r=(.013+.021*sin(j*pi/16)+.005*(j%2))*k
        rings.append([(x+(.067*k+r*cos(u*pi/5))*sin(a),y+(.067*k+r*cos(u*pi/5))*cos(a)-.046*k,z+.037*k+r*sin(u*pi/5)) for u in range(10)])
    loops(rings,toast,True)
def baking():
    module('11 Bakery gallery')
    slab(3.955,5.477,6.392,.79,.916,honey,counter)
    # Low glass vitrine, brass channels and curved trays.
    for x in [.824,2.353,3.916,5.541]:
        for y in [5.101,5.748]:box(x,y,1.238,.023,.022,.649,brass)
    for z in [.936,1.557]:
        box(3.185,5.1,z,4.742,.033,.026,brass)
    box(3.185,5.103,1.247,4.697,.007,.601,glass)
    box(3.185,5.424,1.554,4.736,.648,.007,glass)
    for x in [.823,5.54]:box(x,5.424,1.238,.007,.621,.608,glass)
    for row in range(2):
        z=.918+.29*row
        if row:
            box(3.184,5.424,z-.014,4.686,.617,.022,counter)
            box(3.184,5.133,z-.029,4.675,.023,.014,light)
        for j in range(6):
            x=1.233+j*.78
            tray(x,5.412,z,.719,.53,grain)
            for k in range(3):
                for v in range(2):
                    u=x+(k-1)*.218;y=5.294+.197*v
                    if j==2 and v==0 and row and k!=2:continue
                    if j%3==0:crescent(u,y,z+.025)
                    else:bread(u,y,z+.025,[0,1,3][(j+row)%3],.948,R(-.12,.12))
            box(x,5.157,z+.047,.142,.008,.073,paper)
            box(x,5.151,z+.047,.051,.002,.008,brand)
    register(5.961,5.459,.916)
    bag(6.687,5.493,.916,.237);bag(6.985,5.391,.916,.192)
    box(6.79,5.065,.608,.753,.029,.329,brand)
    label('Collect',6.79,5.047,.605,.167)
    for j in range(8):box(5.822+.086*j,5.081,.888,R(.02,.055),.002,.002,linen)
    flush('Vitrine checkout and pickup')
    module('12 Oven and cooling racks')
    slab(4.019,7.253,2.312,.784,.896,honey,counter)
    box(4,7.563,2.286,2.34,.132,1.506,umber)
    box(4,7.484,2.286,2.271,.028,1.437,linen)
    medallion(4,7.46,2.558,.317,brand);emblem(4,7.454,2.558,.471,logo)
    label('Bread',4,7.449,1.959,.325,brand)
    for j in range(5):bag(3.283+.248*j,7.182,.896,.212)
    for x in (1.548,6.457):
        box(x,7.249,1.281,2.112,.872,2.562,glasssteel)
        for j in range(4):
            z=.587+j*.546
            box(x,6.799,z,2.048,.035,.483,steel)
            box(x-.113,6.771,z,1.699,.028,.331,black)
            box(x-.113,6.752,z,1.581,.012,.246,umber)
            for side in [-1,1]:box(x-.113+side*.754,6.683,z+.151,.029,.122,.023,steel)
            rod((x-.901,6.625,z+.151),(x+.675,6.625,z+.151),.022,black)
            for h in [-1,1]:box(x+.87,6.77,z+h*.071,.073,.028,.041,light if j==0 and h==1 else gun)
        for j in range(18):box(x-.815+j*.095,6.805,.169,.044,.024,.131,black)
        box(x,7.18,2.578,2.278,.995,.089,steel)
    flush('Deck ovens')
    module('13 Bread wall')
    slab(.463,2.816,.612,3.961,.672,oak,counter)
    box(.189,2.816,1.717,.108,3.986,2.124,grain)
    for i in range(4):
        z=.772+i*.509
        box(.53,2.816,z-.03,.567,3.906,.06,honey)
        box(.782,2.816,z-.064,.026,3.851,.014,light)
        for t in range(5):
            y=1.26+.777*t
            tray(.522,y,z,.481,.701,grain)
            for j in range(3):
                if i==3:bag(.532,y+(j-1)*.203,z+.026,.179)
                elif i==0:bread(.55,y+(j-1)*.203,z+.026,2,1.15,.022)
                else:
                    for u in [-1,1]:bread(.554+u*.103,y+(j-1)*.203,z+.026,t%2,.81,.6)
    for j in range(5):box(.267,1.239+j*.777,1.741,.048,.039,1.993,brass)
    box(.456,2.818,2.797,.641,4.099,.082,oak)
    flush('Self-service racks')
    module('21 Bread island',(2.25,2.74,0))
    slab(0,0,1.21,2.461,.85,honey,counter)
    for j in range(4):
        y=-.916+j*.603
        tray(-.142,y,.85,.801,.554,oak)
        for i in range(3):
            for k in range(2):
                x=-.386+.246*i
                if j==1 and k==0 and i!=0:continue
                if j==2:crescent(x,y+(k-.5)*.218,.876,1.152)
                else:bread(x,y+(k-.5)*.218,.876,[0,3,1,1][j],1.01,R(-.202,.203))
    for i in range(7):tray(.429,-.768,.85+i*.027,.251,.597,grain)
    rounded(.427,-.765,1.044,.204,.531,.011,.025,paper)
    for i in range(3):
        rod((.388+i*.044,-.95,1.064),(.373+i*.044,-.614,1.064),.006,steel)
        rod((.388+i*.044,-.95,1.064),(.407+i*.044,-.614,1.064),.006,steel)
    for j in range(2):bag(.422,.556+j*.302,.85,.231)
    for j in range(22):box(R(-.263,.192),R(-.481,-.262),.878,.006,.005,.006,toast,R(0,3))
    flush('Crumbed sampling island')
    module('31 Window baskets')
    for x in (1.441,6.572):
        slab(x,.612,1.88,.419,.638,oak,counter)
        for j in range(4):
            u=x-.63+.42*j
            if j==3:bag(u,.579,.638,.242)
            else:
                cyl(u,.631,.764,.152,.252,honey,20)
                for k in range(8):cyl(u,.631,.664+k*.03,.155,.008,grain,20)
                for k in range(4):
                    a=k*pi*.5
                    x1=u+.076*cos(a);y=.631+.076*sin(a)
                    turn(x1,y,.844,[(.047,0),(.053,.297),(.04,.396),(.012,.427)],toast,10)
                    for d in range(3):rod((x1-.033,y-.044,.125+d*.071+.83),(x1+.033,y-.044,1.005+d*.071),.009,dough)
    flush('Baguettes')
    module('32 Cafe')
    booth(2.706,3.19,1)
    for j in range(2):
        y=2.16+j*1.632
        table(6.676,y,1)
        plate(6.67,y,.747);crescent(6.676,y,.757)
        cup(6.596,y+.267,.747);scuff(6.519,y-.235,.747,.042)
    flush('Window bench and chairs')
    module('41 Bell pendants')
    for x in [1.29,2.682,4.072,5.46,6.85]:shade(x,4.916,2.492,.984)
    for x in [2.25,6.676]:
        for y in [2.262,3.636]:shade(x,y,2.222,.853)
    flush('Pendants')
if bake:baking()
else:
    path=D/'noodle.py'
    exec(compile(path.read_text(),str(path),'exec'))
module('50 Circuits')
for x in [2.199,5.801]:
    for y in [2.499,5.741]:
        area('Work light',(x,y,3.259),(x,y,.6),202 if bake else 232,2.87,2.881,(1,.817,.641) if bake else (1,.91,.821))
area('Service',(4,5.809,2.03),(4,6.484,.85),102,5.622,.507,(1,.897,.762))
area('Valance',(4,.553,2.892),(4,.78,.5),85,6.212,.378,(1,.911,.802),'Sign')
module('90 Cameras')
views=[('Door',(4,-3.94,1.53),(4,2.41,1.63),18.2),('Inside',(3.94,.444,1.53),(4,5.424,1.445),19.1),
       ('Pickup',(5.662,4.188,1.53),(6.471,5.272,1.168),26) if bake else ('Pickup',(4.957,4.176,1.53),(5.773,5.412,1.294),25)]
for n,a,c,mm in views:
    cam=b.data.cameras.new(pre+n);cam.lens=mm;cam.clip_start=.024
    o=object_(pre+n,cam,col,p);o.location=a;o.rotation_euler=(V(c)-V(a)).to_track_quat('-Z','Y').to_euler()
    if n=='Inside':s.camera=o
with (D/(shop+'Cameras.csv')).open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n');out.writerow(['Camera','X_m','Y_m','Z_m','AimX_m','AimY_m','AimZ_m','Lens_mm'])
    for name,a,c,mm in views:out.writerow([name,*a,*c,mm])
b.context.view_layer.update()
s.render.filepath='//'+shop+'_Inside.png';b.context.preferences.filepaths.save_version=0
b.ops.file.pack_all();font.filepath='//Food.otf'
b.ops.wm.save_as_mainfile(filepath=str(D/(shop+'.blend')),compress=True)
print(shop,'mesh',len(b.data.meshes),'objects',len(s.objects),'lights',len(b.data.lights),'tri',sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),flush=True)
