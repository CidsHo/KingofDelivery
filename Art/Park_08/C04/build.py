"""C04. Run once in Blender 4.3 with --factory-startup -b -t 1 -P build.py."""
import bpy as b
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin
from random import Random
import csv
D=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.name='C04'
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
s.cycles.transparent_max_bounces=6;s.cycles.sample_clamp_indirect=5;s.cycles.use_denoising=False
s.render.resolution_x=740;s.render.resolution_y=488;s.render.resolution_percentage=100
s.render.threads_mode='FIXED';s.render.threads=1;s.render.image_settings.file_format='PNG'
s.world=b.data.worlds.new('C04 diffuse sky');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.57,.72,.91,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.65
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=-.53
rng=Random(70804);R=rng.uniform
C=b.data.collections.new('C04');s.collection.children.link(C)
def object_(name,data,col=C,p=None):
    o=b.data.objects.new(name,data);col.objects.link(o);o.parent=p
    if data is None:o.empty_display_size=.16
    return o
root=object_('C04 Root',None)
for key,val in [('Closed',0.),('Interior',1.),('Sign',1.)]:
    root[key]=val;root.id_properties_ui(key).update(min=0.,max=1.,soft_min=0.,soft_max=1.)
root['Anchor']='Arcade C04 • (-24,-44,0) m, Z +90 degrees'
def driver(ob,field,prop,expr,idx=None):
    fc=ob.driver_add(field) if idx is None else ob.driver_add(field,idx)
    d=fc.driver;d.type='SCRIPTED';v=d.variables.new();v.name='v';v.type='SINGLE_PROP'
    v.targets[0].id=root;v.targets[0].data_path='["'+prop+'"]';d.expression=expr
def module(name,loc=(0,0,0),yaw=0):
    global col,p
    col=b.data.collections.new('C04 '+name);C.children.link(col)
    p=object_('C04 '+name,None,col,root);p.location=loc;p.rotation_euler.z=yaw
def rgba(h):
    return tuple((c/255.)**2.2 for c in bytes.fromhex(h))+(1.,)
def mat(name,color,rough=.46,metal=0,grain=None,glow=None):
    m=b.data.materials.new('C04 '+name);m.use_nodes=True;m.diffuse_color=rgba(color)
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
light=mat('Cabinet ribbon','ffd59b',.49,glow=('Interior',3.4))
lamp=mat('Alabaster pendant','ffebbd',.48,glow=('Interior',2.8))
logo=mat('Petal backlight','ffe6bd',.35,.08,glow=('Sign',3.8))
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
    me=b.data.meshes.new('C04 '+name);me.from_pydata(verts,[],faces)
    for m in slots:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);me.polygons.foreach_set('use_smooth',smooth);me.update()
    obj=object_('C04 '+name,me,col,p)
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
def icon(x,y,z,k,m):
    # Three lens-shaped leaves, rising above a crescent.
    for a,h in [(0,.54),(-.96,.485),(.96,.485)]:
        pts=[]
        for t,side in ([(j/9,1) for j in range(10)]+[(j/9,-1) for j in range(8,0,-1)]):
            u=sin(pi*t)*.088*side;v=h*t+.039
            pts.append((x+k*(u*cos(a)-v*sin(a)),y,z+k*(u*sin(a)+v*cos(a))))
        mesh(pts,[tuple(range(len(pts)))],m)
    arc=[(x+r*k*cos(a),y,z+.235*k+r*k*sin(a)) for r in (.366,.394) for a in [pi*1.14+pi*.72*i/18 for i in range(19)]]
    mesh(arc,[(j,j+19,j+20,j+1) for j in range(18)],m)
def area(name,loc,target,power,w,h,tint=(1,.812,.61),prop='Interior'):
    l=b.data.lights.new('C04 '+name,'AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.color=tint
    driver(l,'energy',prop,str(power)+'*v')
    ob=object_('C04 '+name,l,col,p);ob.location=loc;ob.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
module('01 Shell')
box(4,3.9,-.074,8,7.8,.104,gun)
for i in range(8):
    for j in range(8):
        box(.5+i,.4875+j*.975,-.011,.9985,.9735,.022,floor)
# Inset locator strips and rubbed heel paths at the threshold.
for x in [2.733,5.267]:
    box(x,1.135,.0004,.008,1.646,.0007,brass)
for i in range(9):
    box(3.31+.151*i,.423+.142*cos(i*.772)**2,.0004,.021+.023*(i%3),.0014,.00065,linen,.6-.11*i)
flush('Floor')
for x in [.065,7.935]:
    box(x,3.9,2.09,.13,7.8,4.18,wall)
    box(x+(.073 if x<1 else -.073),4,.06,.016,7.55,.12,bronze)
    flush('Perimeter side')
box(4,7.735,2.09,7.74,.13,4.18,wall)
flush('Perimeter back')
box(4,3.9,4.105,7.74,7.54,.15,wall)
for x in [.46,7.54]:
    box(x,3.98,3.83,.66,7.31,.40,wall)
    box(x+(.33 if x<1 else -.33),3.98,3.67,.025,7.31,.06,brass)
for x in [1.24,6.76]:
    box(x,3.93,4.007,.094,6.72,.045,gun)
    for j in range(6):
        y=1.18+j*1.096
        cyl(x,y,3.945,.026,.086,bronze)
        cyl(x,y,3.822,.074,.165,gun,20)
        cyl(x,y,3.739,.061,.004,lamp)
for y in [1.3,6.95]:
    for x in [2.36,4,5.64]:
        cyl(x,y,4.021,.089,.018,brass,20)
        cyl(x,y,4.01,.072,.005,lamp)
flush('Shell and recessed track')
module('02 Shopfront')
for x in [.27,7.73]:
    box(x,.236,1.77,.54,.465,3.54,petrol)
    for i in range(13):
        box(x+(i-6)*.038,.002,1.78,.014,.004,3.46,bronze)
    flush('Facade fluting')
for x in [1.61,6.39]:
    box(x,.178,.124,2.14,.337,.248,counter)
    box(x,.176,.269,2.14,.225,.042,bronze)
    box(x,.147,1.894,2.11,.014,3.212,glass)
    for e in [-1,1]:
        box(x+1.053*e,.153,1.875,.034,.052,3.25,brass)
    for i in range(9):box(x+(i-4)*.195,.139,1.063,.067,.001,.008,paper)
    flush('Display glass')
for sign in [-1,1]:
    x=4+sign*1.365
    box(x,.25,1.75,.09,.5,3.50,bronze)
    box(4+sign*1.31,.128,1.75,.02,.052,3.5,brass)
    box(4+sign*1.31,.258,1.75,.02,.052,3.5,brass)
    box(4+sign*1.31,.091,1.75,.014,.022,3.46,logo)
    flush('Jamb pocket')
# Slotted lintel. Y 0.154 .. 0.232 stays clear all the way into its cassette.
box(4,.282,4.20,8,.544,1.20,petrol)
for a,c in [(.0065,.154),(.232,.554)]:
    box(4,(a+c)/2,3.55,7.992,c-a,.1,bronze)
for x in [1.33,6.67]:
    box(x,.193,3.55,2.66,.078,.1,bronze)
for z in [3.633,4.692]:
    box(4,.007,z,7.94,.012,.016,brass)
for sign in [-1,1]:
    for z in [4.093,4.13]:
        box(4+sign*2.191,.005,z,3.327,.006,.006,brass)
icon(4,.002,3.925,1.06,logo)
flush('Windows fins and petal')
# Segmented shutter stows within the lintel. Only its visible length is evaluated.
module('03 Rolling grille')
N=48;pitch=3.5/N
box(0,0,-pitch/2,2.620,.034,pitch,gun)
box(0,-.022,-pitch/2,2.620,.012,pitch-.006,bronze)
box(0,.020,-pitch/2,2.620,.006,pitch-.006,bronze)
box(0,-.03,-.007,2.620,.004,.004,brass)
slat=flush('Shutter blade 01')
for j in range(N):
    ob=slat if j==0 else object_('C04 Shutter blade %02d'%(j+1),slat.data,col,p)
    ob.location=(4,.193,3.56)
    # Blade zero is nearest the sill. Park retracted blades above the lintel.
    driver(ob,'location','Closed',f'3.56-max(0,3.5*v-{(j+1)*pitch:.10f})',2)
    driver(ob,'scale','Closed',f'min(1,max(.00001,48*v-{j}))',2)
box(0,0,.03,2.614,.064,.060,gun)
box(0,0,.003,2.614,.056,.006,black)
rail=flush('Shutter foot');rail.location=(4,.193,3.5);driver(rail,'location','Closed','3.5*(1-v)',2)
# Stock. Each family has a real silhouette at middle distance, a coloured band and a blank paper label.
def product(x,y,z,t=0,shade=0,k=1.,hero=False):
    btl=[umber,olive,clay,milk,petrol][shade%5];cap=[black,brass,milk,bronze,brass][shade%5]
    label=[paper,linen,petrol,sage,paper][shade%5]
    n=20 if hero else 10
    if t in [0,1,4]:
        prof=[(.033,0),(.038,.005),(.038,.139),(.033,.153),(.016,.164)] if t!=4 else [(.043,0),(.047,.006),(.047,.067),(.045,.077),(.026,.083)]
        neck=prof[-1][1]
        turn(x,y,z,[(r*k,u*k) for r,u in prof],btl,n)
        rad=prof[1][0];cz=.082 if t!=4 else .039;h=.070 if t!=4 else .043
        turn(x,y,z,[((rad+.00055)*k,k*(cz+d*h)) for d in (-.5,.5)],label,n,False)
        cyl(x,y,z+k*(neck+.013),.018*k if t!=4 else .048*k,.027*k,cap,n)
        if t==0:
            cyl(x,y,z+.201*k,.007*k,.023*k,black,8)
            box(x+.014*k,y,z+.216*k,.066*k,.018*k,.009*k,cap,R(-.45,.45))
        if t==1:cyl(x,y,z+.19*k,.012*k,.012*k,brass,8)
    elif t==2:
        w=.081*k
        box(x,y,z+.094*k,w,.071*k,.188*k,btl)
        box(x,y-.0355*k,z+.101*k,w*.74,.001*k,.084*k,label)
        box(x,y-.03585*k,z+.027*k,w*.92,.001*k,.004*k,cap)
        cz=.1;rad=.036
    else:
        w=.093*k
        rounded(x,y,z+.052*k,w,.061*k,.104*k,.013*k,btl,2)
        box(x,y-.0309*k,z+.053*k,.057*k,.001*k,.051*k,label)
        cyl(x,y,z+.115*k,.016*k,.022*k,brass,10)
        cyl(x,y,z+.148*k,.023*k,.044*k,cap,n)
        cz=.053;rad=.031
    if hero:
        face=y-(rad+.0018)*k
        icon(x,face,z+(cz+.002)*k,.024*k,btl)
        box(x,face,z+(cz-.012)*k,.016*k,.00032*k,.0012*k,cap)
        box(x,face,z+(cz-.016)*k,.010*k,.00032*k,.0009*k,cap)
def diffuser(x,y,z,size=1):
    turn(x,y,z,[(r*size,h*size) for r,h in [(.05,0),(.063,.008),(.065,.072),(.058,.086),(.027,.099),(.026,.12)]],umber,24)
    cyl(x,y,z+.118*size,.028*size,.016*size,brass)
    turn(x,y,z,[(.0655*size,a*size) for a in [.024,.062]],paper,24,False)
    for j in range(8):
        a=j*2.4;r=R(.052,.105)*size
        rod((x+.01*cos(a),y+.01*sin(a),z+.113*size),(x+r*cos(a),y+r*sin(a),z+R(.31,.38)*size),.0026*size,bronze,5)
def bag(x,y,z,m,k=1):
    box(x,y,z+.143*k,.214*k,.099*k,.286*k,m)
    box(x,y,z+.286*k,.206*k,.087*k,.001*k,bronze)
    for side in [-1,1]:
        line([(x+.054*k*cos(t*pi/12),y+.05*side*k,z+(.269+.111*sin(t*pi/12))*k) for t in range(13)],.003*k,linen,5)
    icon(x,y-.0503*k,z+.138*k,.086*k,brass)
def foliage(x,y,z,k=1):
    turn(x,y,z,[(r*k,d*k) for r,d in [(0.094,0),(.11,.01),(.136,.23),(.128,.27),(.062,.369),(.066,.408),(.056,.408),(.054,.375)]],snow,24,False)
    cyl(x,y,z+.381*k,.057*k,.014*k,bronze,20)
    for t in range(7):
        a=t*2.4;d=R(.21,.39)*k
        A=V((x,y,z+.369*k));B=V((x+d*cos(a),y+d*sin(a),z+R(.85,1.34)*k))
        U=V((cos(a),sin(a),.35));N=V((-sin(a),cos(a),0))
        mid=A.lerp(B,.5)-U*.038*k
        line([A,mid,B],.003*k,bronze,5)
        for i in range(10):
            u=(i+1)/10;v=(-1)**i
            start=mid.lerp(B,(u-.5)*2) if u>.5 else A.lerp(mid,u*2)
            end=start+(N*v*R(.48,.75)+U*R(.25,.70)+V((0,0,R(.05,.4))))*k*.191
            broad=(end-start).cross(V((0,0,1))).normalized()*.032*k
            center=start.lerp(end,.56);ridge=center+V((0,0,.023*k))
            mesh([start,center+broad,end,center-broad,ridge],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],rng.choice([sage,petrol,olive]))
def cabinet(x,y,w,h,d=.48):
    box(x,y,.045,w-.07,d-.039,.09,bronze)
    box(x,y,(h+.07)/2,w,d-.04,h-.11,oak)
    n=round(w/.47)
    for j in range(n):
        u=x-w/2+w/n*(j+.5)
        box(u,y-d/2+.011,(h+.07)/2,w/n-.004,.023,h-.116,oak)
        box(u,y-d/2-.005,h-.096,.08,.014,.012,brass)
    box(x,y,h-.02,w+.017,d+.02,.04,counter)
# Reconfigurable displays; module front points toward its local -Y.
def wallbay(id,loc,ang,w,index):
    module(id,loc,ang)
    cabinet(0,-.253,w,.71)
    box(0,-.041,1.999,w,.056,2.58,sage if index%3==1 else counter)
    for side in [-1,1]:
        box(side*(w/2-.033),-.2,2.,.066,.4,2.58,oak)
        box(side*(w/2-.033),-.403,2.,.049,.008,2.58,brass)
        box(side*(w/2-.079),-.219,1.952,.021,.027,2.48,bronze)
    levels=[.71,1.113,1.516,1.919,2.322,2.725]
    for h in levels[1:]+[3.228]:
        box(0,-.239,h-.021,w-.132,.336,.042,grain)
        box(0,-.411,h-.021,w-.131,.008,.019,brass)
        box(0,-.36,h-.046,w-.156,.038,.008,light)
    box(0,-.198,3.407,w,.39,.295,oak)
    for i in range(int(w/.047)):
        box(-w/2+.026+i*.047,-.401,3.403,.023,.023,.283,grain)
    flush('Wall millwork '+id)
    for row,h in enumerate(levels):
        if row==5:
            if index%2:
                for k in range(3):bag((k-1)*.333,-.232,h,[petrol,linen,petrol][k],1.11)
            else:
                for k in range(4):diffuser((k-1.5)*.319,-.259,h,1.07)
            continue
        count=3 if w>1.65 else 2
        for k in range(count):
            x=w*.82/count*(k-(count-1)/2)
            style=([2,2,3,0,1],[0,1,0,2,4],[4,3,2,1,0])[(index+k)%3][row]
            color=(index+row//2+k)%5
            scale=1.25 if style!=4 else 1.19
            for j in range(4):
                u=x+(j-1.5)*.132
                if j==2 and rng.random()<.14:continue
                product(u,R(-.334,-.305),h,style,color,scale)
                if j in [0,3] and row<2 and k==0:product(u,-.155,h,2,color,1.1)
            if row<3:box(x,-.417 if row else -.515,h-.021,.077,.004,.03,paper)
    flush('Stock '+id)
for t in range(2):
    for i in range(3):
        wallbay(('11 West ' if t==0 else '12 East ')+str(i+1),(.132 if t==0 else 7.868,2.06+i*1.845,0),pi/2 if t==0 else -pi/2,1.834,i+3*t)
for i in range(2):
    wallbay('13 Reserve '+str(i+1),(1.437+5.126*i,7.67,0),0,1.536,6+i)
# Rear wall medallion: elliptical plaster inset and hand-cut botanical relief.
module('14 Garden niche',(4,7.66,0))
w=3.57;box(0,-.046,2.014,w,.092,4.028,petrol)
for i in range(2):
    for j in range(9):
        x=(1.455+j*.037)*(-1 if i==0 else 1)
        box(x,-.119,2.072,.018,.048,3.88,oak)
def arch(r,h,y,m):
    pts=[(-r,y,.64),(r,y,.64)]+[(r*cos(t*pi/56),y,h+r*sin(t*pi/56)) for t in range(57)]
    mesh(pts,[tuple(range(len(pts)))],m)
arch(1.399,2.196,-.099,brass);arch(1.376,2.196,-.104,light);arch(1.352,2.196,-.106,rust)
def plaque(x,z,r,y,m):
    mesh([(x+r*cos(t*pi/28),y,z+r*sin(t*pi/28)) for t in range(56)],[tuple(range(56))],m)
plaque(0,2.603,.585,-.111,linen);plaque(0,2.603,.572,-.113,petrol)
icon(0,-.123,2.423,.939,logo)
for k in range(2):
    side=k*2-1
    pts=[(side*(.18+1.085*sin(.5*pi*t/24)), -.129,.837+1.711*t/24) for t in range(25)]
    line(pts,.008,brass)
    for j in range(12):
        x,y,z=pts[2*j]
        a=.91 if j%2 else -.28
        if j>6:a+=.34
        u=V((side*cos(a),0,sin(a)));v=V((-side*sin(a),0,cos(a)))
        L=R(.29,.56)
        if j>8:L=.26
        poly=[V((x,y-.001*j,z))+u*L*t+v*(.12*sin(t*pi)*q) for t,q in [(i/8,1) for i in range(9)]+[(i/8,-1) for i in range(7,0,-1)]]
        mesh(poly,[tuple(range(len(poly)))],(sage if j%3 else petrol) if j%2 else linen)
cabinet(0,-.42,3.39,.92,.56)
for side in [-1,1]:
    foliage(side*1.34,-.46,.92,.64)
    for j in range(2):bag(side*(.773+j*.245),-.551,.92,petrol if j==0 else paper)
flush('Garden and packaging station')
# Freestanding counters with profiled ends, recessed brass shoes and vertical timber fluting.
def island(w,d,h,body,top):
    r=min(w,d)*.38
    for cut,z,height,m in [(.129,.055,.11,bronze),(.095,.121,.022,brass),(.075,(.132+h-.085)/2,h-.217,body),(.067,h-.078,.014,brass),(0,h-.0355,.071,top)]:
        rounded(0,0,z,w-cut,d-cut,height,r-cut/2,m,10)
    for side in [-1,1]:
        count=max(2,int((w-2*r)/.045))
        for j in range(count):
            box((w-2*r)*((j+.5)/count-.5),side*(d/2-.031),(.132+h-.085)/2,.016,.014,h-.224,oak if body==oak else petrol)
        for j in range(max(2,int((d-2*r)/.045))):
            box(side*(w/2-.031), (d-2*r)*((j+.5)/max(2,int((d-2*r)/.045))-.5),(.132+h-.085)/2,.014,.016,h-.224,oak if body==oak else petrol)
        for s2 in [-1,1]:
            for j in range(14):
                a=pi*(j+.5)/28
                cyl((w/2-r+(r-.034)*cos(a))*side,(d/2-r+(r-.034)*sin(a))*s2,(.132+h-.085)/2,.008,h-.224,oak if body==oak else petrol,6)
def ring(x,y,z,r):
    for i in range(10):
        a=2*pi*i/14
        rod((x+r*cos(a),y+r*sin(a),z),(x+r*cos(a+.42),y+r*sin(a+.42),z),.0008,linen,4)
def tray(x,y,z,w,d):
    rounded(x,y,z+.008,w,d,.016,.034,brass)
    rounded(x,y,z+.016,w-.016,d-.016,.003,.03,linen)
def tap(x,y,z):
    turn(x,y,z,[(.039,0),(.04,.009),(.022,.019),(.022,.192),(.015,.198),(.015,.305)],brass,16)
    line([(x+.108-.108*cos(t*pi/20),y,z+.305+.108*sin(t*pi/20)) for t in range(21)],.015,brass,10)
    cyl(x+.216,y,z+.28,.019,.061,brass);cyl(x+.216,y,z+.249,.015,.004,steel)
    rod((x,y+.018,z+.14),(x,y+.048,z+.14),.018,brass)
    rod((x,y+.048,z+.14),(x,y+.047,z+.237),.006,brass)
def folded(x,y,z,num):
    for j in range(num):
        rounded(x+R(-.01,.01),y+R(-.01,.01),z+.025+j*.05,.257,.182,.049,.026,towel,4)
        box(x+.117,y,z+.021+j*.05,.022,.181,.006,sage)
module('21 Hand wash',(2.206,3.523,0))
island(1.137,2.249,.89,oak,counter)
turn(.07,0,.889,[(.146,.001),(.192,.014),(.237,.083),(.245,.119),(.228,.124),(.213,.087),(.166,.036),(.04,.024)],snow,40,False)
cyl(.07,0,.914,.042,.005,steel,16);cyl(.07,0,.917,.021,.002,bronze,16);tap(-.299,0,.89)
tray(.069,-.636,.89,.568,.291)
for j in range(3):product(-.092+.16*j,-.627,.9075,0,[0,1,4][j],1.49,True)
folded(-.234,-.904,.89,2);folded(.228,.526,.89,3)
for j in range(12):
    x=R(.321,.414);y=R(-.242,.174)
    cyl(x,y,.8903,R(.002,.006),.00059,steel,7)
foliage(-.186,.785,.89,.88)
ring(.262,-.373,.891,.053);ring(.271,-.388,.891,.046)
flush('Tester stone basin and towels')
module('22 Perfume',(5.805,3.523,0))
island(1.151,2.249,.879,petrol,counter)
rounded(.122,.052,.944,.591,1.251,.13,.23,oak)
rounded(.122,.052,1.019,.605,1.28,.02,.23,brass)
for i in range(3):
    for j in range(4):
        if (i,j)==(1,0):continue
        product(-.068+i*.184,-.344+.251*j,1.029,3 if i%2==0 else 2,(j+i)%5,1.471,True)
tray(-.076,-.812,.879,.646,.315)
for i in range(3):product(-.273+i*.19,-.825,.8965,3,i,1.394,True)
diffuser(.133,.857,.879,1.227)
for i in range(2):ring(-.315,.274-i*.19,.88,.047)
# Used blotters and a half-filled brass cup.
cyl(-.31,-.31,.94,.049,.122,brass,18)
for j in range(9):
    o=R(-.03,.03)
    box(-.309+o,-.31+R(-.018,.018),1.014,.017,.001,R(.095,.124),paper,j*.53)
for j in range(4):
    box(-.34+R(-.022,.013),-.114,.8796+j*.00053,.118,.013,.00052,paper,j*.582)
flush('Perfume test tray and blotters')
module('23 Cash desk',(4,5.824,0))
island(2.87,.778,.979,oak,counter)
bag(.876,.115,.979,petrol,1.16);bag(1.090,-.059,.979,paper,.87)
rounded(.669,-.133,.992,.139,.181,.026,.009,gun)
box(.669,-.133,1.006,.107,.148,.003,black)
rounded(.268,.079,.991,.27,.17,.024,.013,bronze)
box(.268,.079,1.116,.089,.047,.231,bronze)
rounded(.268,.053,1.26,.414,.034,.254,.012,black)
box(.268,.071,1.26,.386,.003,.226,petrol)
icon(.268,.034,1.26,.049,brass)
for j in range(6):box(-.286,.056,.981+.0036*j,.341,.192,.0036,paper if j%2 else linen,j*.007)
box(-.22,.054,1.004,.139,.012,.007,bronze,.61)
tray(-.834,-.078,.979,.467,.288)
for j in range(3):product(-.981+j*.148,-.064,.9965,4,1+j,1.17,True)
for j in range(7):
    x=R(-.71,.497)
    box(x,-.39,.943,R(.008,.051),.002,R(.0008,.002),linen,R(-.074,.066))
flush('Checkout and gift station')
for i in range(2):
    module('3'+str(i+1)+' Window display',(1.58+4.84*i,.729,0))
    for j in range(3):
        z=[.692,1.039,.863][(j+i)%3];x=(j-1)*.57
        cyl(x,0,.044,.23,.088,bronze,28)
        cyl(x,0,z/2+.028,.246,z-.12,[sage,counter,rust][(j+i)%3],36)
        cyl(x,0,z-.016,.256,.032,brass,36)
        if j==i*2:foliage(x,0,z,1.04)
        elif j==1:
            diffuser(x+.072,0,z,1.73);product(x-.138,-.03,z,2,i,1.68,True)
        else:
            for k in range(2):product(x+(k-.5)*.192,.018,z,0,k+i,1.985,True)
    flush('Showcase')
module('41 Pendants')
for j,(x,y,z,r) in enumerate([(3.617,3.22,3.112,.26),(4.248,3.401,2.863,.189),(4.225,3.982,3.303,.229),(3.69,4.16,2.954,.139)]):
    cyl(x,y,4.003,.078,.053,brass)
    rod((x,y,3.98),(x,y,z+r*.88),.007,bronze)
    cyl(x,y,z+r*.77,.057,.107,brass,18)
    turn(x,y,z,[(r*cos(a*pi/18),r*.808*sin(a*pi/18)) for a in range(-8,9)],lamp,28)
    cyl(x,y,z-.8*r,.039,.02,brass)
for x in [2.21,5.79]:
    for y in (3.014,4.029):
        cyl(x,y,4.003,.063,.053,brass)
        cyl(x,y,3.279,.006,1.45,bronze,8)
        cyl(x,y,2.506,.054,.147,brass)
        cyl(x,y,2.421,.045,.023,lamp)
flush('Opal cluster')
module('50 Circuits')
for x in [1.82,6.18]:
    for y in [2.018,5.674]:
        area('Ceiling panel',(x,y,3.76),(x,y,.54),194,2.63,2.93,(1,.867,.713))
    area('Shelf wash',(x,4.042,3.49),(.38 if x<4 else 7.62,4.042,1.22),143,4.4,.41)
area('Counter valance',(4,6.46,3.828),(4,6.501,.8),152,2.87,1.2)
area('Suspended glow',(4,3.57,2.584),(4,3.47,.33),92,1.42,1.33)
area('Entry glow',(4,.505,3.425),(4,.897,.65),113,5.917,.35,(1,.854,.718),'Sign')
module('90 Cameras')
views=[('Door',(4,-4.068,1.53),(4,3.508,1.53),18.9),('Inside',(3.851,.701,1.53),(3.838,5.472,1.706),18.75),('Wash',(3.402,2.208,1.53),(2.155,3.586,1.082),33)]
for name,a,c,mm in views:
    cam=b.data.cameras.new('C04 '+name);cam.lens=mm;cam.clip_start=.024;cam.shift_y=.11 if name=='Door' else 0
    o=object_('C04 '+name,cam,col,p);o.location=a;o.rotation_euler=(V(c)-V(a)).to_track_quat('-Z','Y').to_euler()
    if name=='Inside':s.camera=o
with (D/'Cameras.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n');out.writerow(['Camera','X_m','Y_m','Z_m','AimX_m','AimY_m','AimZ_m','Lens_mm','ShiftY'])
    for name,a,c,mm in views:out.writerow([name,*a,*c,mm,.11 if name=='Door' else 0])
b.context.view_layer.update()
s.render.filepath='//Preview.png';b.context.preferences.filepaths.save_version=0
b.ops.file.pack_all();b.ops.wm.save_as_mainfile(filepath=str(D/'C04.blend'),compress=True)
print('C04 meshes',len(b.data.meshes),'Objects',len(s.objects),'tris',sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'))
