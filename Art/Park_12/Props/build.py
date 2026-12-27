"""Assemble independently replaceable ground props in district world metres."""
import bpy as b
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin,radians
from random import Random
import csv
D=Path(__file__).resolve().parent
import json
shop='Props';pre='Props '
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.name=shop
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
s.cycles.transparent_max_bounces=6;s.cycles.sample_clamp_indirect=5;s.cycles.use_denoising=False
s.render.resolution_x=604;s.render.resolution_y=380;s.render.resolution_percentage=100
s.render.threads_mode='FIXED';s.render.threads=1;s.render.image_settings.file_format='PNG'
s.world=b.data.worlds.new(pre+'daylight');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.57,.72,.91,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.65
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.08
rng=Random(70804);R=rng.uniform
C=b.data.collections.new(shop);s.collection.children.link(C)
def object_(name,data,col=C,p=None):
    o=b.data.objects.new(name,data);col.objects.link(o);o.parent=p
    if data is None:o.empty_display_size=.16
    return o
root=object_('CTRL '+shop,None)
for key,val in [('Night',0.),('Interior',1.),('Sign',1.)]:
    root[key]=val;root.id_properties_ui(key).update(min=0.,max=1.,soft_min=0.,soft_max=1.)
root['Anchor']='World metres. Road z -0.006. Walk z 0.'
def driver(ob,field,prop,expr,idx=None):
    fc=ob.driver_add(field) if idx is None else ob.driver_add(field,idx)
    d=fc.driver;d.type='SCRIPTED';v=d.variables.new();v.name='v';v.type='SINGLE_PROP'
    v.targets[0].id=root;v.targets[0].data_path='["'+prop+'"]';d.expression=expr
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
def wheelring(x,y,z,r,c,m,n=26):
    pts=[(x+r*cos(2*pi*j/n),y,z+r*sin(2*pi*j/n)) for j in range(n+1)]
    line(pts,c,m,6)
rubber=mat('Tyre','262624',.69,grain=('393a3a',74,(1,1,1),.001))
rim=mat('Machined rim','c2c5c4',.27,.79)
gun=mat('Galvanised steel','626967',.45,.65)
black=mat('Dark trim','282b2d',.43)
wind=mat('Heat absorbing glass','364854',.17,.53)
frost=mat('Reflector','d5e2df',.2,.32)
tail=mat('Brake reflector','ae2b21',.39,.3)
sand=mat('Aluminium scratches','b8b8a9',.61,.39)
rust=mat('Patina','795335',.8)
paint=[mat('Paint '+str(i),h,.258,.34) for i,h in enumerate(['e7e5dc','456473','762d24','a0a9ad','394338','b9c3bd','375c60','dda539'])]
timber=mat('Oiled timber','764425',.53,grain=('c99662',6,(1,24,15),.002))
canvas=mat('Umbrella fabric','d7d0b4',.74,grain=('ece5d8',71,(2,2,1),.001))
amber=mat('Delivery amber','ebb83e',.45)
jade=mat('Courier teal','276c65',.48)
sky=mat('Sorting blue','336e97',.55)
orange=mat('Maintenance orange','de621c',.52)
paper=mat('Card','ede5cf',.71)
boxboard=mat('Corrugated carton','bf9d70',.76)
tape=mat('Kraft tape','b88c53',.5)
night=mat('Side marker','ffad41',.46,glow=('Night',1.67))
ind=mat('Chilled fridge','e9efff',.5,glow=('Interior',1.58))
badge=mat('Waiting point','ffd480',.4,glow=('Sign',1.65))
rows=[];banks={};groups={}
def add(tag,kind,x,y,z,yaw,group,make):
    global col,p
    if group not in groups:
        groups[group]=b.data.collections.new(pre+group);C.children.link(groups[group])
    col=groups[group];p=object_(tag,None,col,root)
    p.location=(x,y,z);p.rotation_euler.z=radians(yaw);p['Asset']=kind;p['Placement']=group
    if kind in banks:o=object_(pre+kind,banks[kind],col,p)
    else:
        make();o=flush(kind);banks[kind]=o.data
    rows.append([tag,kind,group,x,y,z,yaw])
def tire(x,y,z,r,side):
    # Axle runs across Y. Sidewall, cast alloy hub, six paired spokes.
    out=y+side*r*.294
    rod((x,y-r*.292,z),(x,y+r*.292,z),r,rubber,24)
    def disc(rad,y0,y1,m,n=20):
        rod((x,out+y0*side,z),(x,out+y1*side,z),rad*r,m,n)
    disc(.687,.0,.007,rim)
    disc(.582,.007,.009,black)
    disc(.19,.009,.023,rim,12)
    for i in range(6):
        a=2*pi*i/6
        rod((x+r*.148*cos(a),out+side*.019,z+r*.148*sin(a)),
            (x+r*.61*cos(a+.09),out+side*.015,z+r*.61*sin(a+.09)),.046*r,rim,5)
def panel(q,m):mesh(q,[tuple(range(len(q)))],m)
def car(typ,c):
    L,W,H=[(4.53,1.812,1.47),(4.129,1.79,1.51),(4.696,1.881,1.69),(4.768,1.923,2.114)][typ]
    m=paint[c];u=L/2;v=W/2;wheel=.337 if typ<2 else .36
    ax=u-.866;belt=.91 if typ<2 else .989
    back=-u+[.14,.093,.103,.052][typ];front=u-[.762,.713,.75,.417][typ]
    roof0=back+[.983,.478,.412,.103][typ];roof1=front-[.801,.819,.766,.551][typ]
    # Tapered rocker, shoulder and roof section.
    rounded(0,0,.357,L-.08,W-.091,.293,.188,black)
    rounded(0,0,(belt+.308)*.5,L,W,belt-.308,.191,m,7)
    rounded(0,0,belt+.004,L-.13,W-.076,.024,.269,m,7)
    def bodyring(x1,x2,v,z):
        return [(x1,-v,z),(x2,-v,z),(x2,v,z),(x1,v,z)]
    loops([bodyring(back,front,v-.059,belt),bodyring(roof0,roof1,v-.181,H-.062)],wind)
    rounded((roof0+roof1)/2,0,H-.032,roof1-roof0+.068,2*v-.311,.064,.117,m)
    for sx in [-1,1]:
        for xx in [ax,-ax]:
            y=sx*(v-.034)
            rod((xx,y-sx*.031,wheel),(xx,y+sx*.048,wheel),wheel*.986,black,20)
            tire(xx,y,wheel,wheel,sx)
        # Pinstripe, door splits, handles, mirrors and weathered wheel arches.
        box(0,sx*(v+.003),belt-.057,L-.422,.011,.022,rim)
        box(0,sx*(v+.008),.322,ax*2-.742,.014,.069,black)
        for x0,x1 in [(back,roof0),(front,roof1),((roof0+roof1)*.5,(roof0+roof1)*.5)]:
            rod((x0,sx*(v-.056),belt),(x1,sx*(v-.177),H-.06),.039,m if x0 in [back,front] else black,6)
        for xx in [-.77,.124]:
            box(xx,sx*(v+.018),belt-.121,.152,.035,.023,rim)
            box(xx-.174,sx*(v+.009),belt-.291,.005,.006,.423,gun)
        box(front-.158,sx*(v+.036),belt+.054,.155,.143,.098,black)
        box(front-.198,sx*(v+.1),belt+.059,.123,.108,.093,m)
        for j in range(5):box(R(-.735,.412),sx*(v+.016),.318+j*.005,R(.036,.116),.003,.002,sand)
        box(u-.022,sx*.575,belt-.106,.062,.39,.128,frost)
        box(-u+.018,sx*.571,belt-.154,.064,.425,.144,tail)
        box(-u+.019,sx*.576,belt-.199,.067,.27,.017,frost)
        if typ==2:box(-.274,sx*.602,H+.018,1.624,.039,.046,gun)
        if typ==3:
            # Rear quarter covered by an opaque cargo panel.
            panel([(back+.053,sx*(v-.049),belt),(roof0+.02,sx*(v-.171),H-.068),(-.153,sx*(v-.171),H-.068),(-.153,sx*(v-.049),belt)],m)
    rounded(0,0,.223,L-.061,W-.133,.087,.137,gun)
    for a in [-1,1]:
        box(u*a,0,.399,.024,.449,.131,steelblue)
        box(u*a,0,.293,.037,1.023,.043,gun)
    box(u,.0,.673,.019,.685,.186,black)
    for zz in (.618,.675,.731):
        box(u+.012,.0,zz,.018,.672,.011,gun)
    for yy in [-1,1]:
        for x in [-ax,ax]:
            points=[(x+(wheel+.046)*cos(t*pi/14),yy*(v+.052),wheel+(wheel+.046)*sin(t*pi/14)) for t in range(15)]
            line(points,.016,m,5)
steelblue=mat('Plate backing','395470',.45)
def parcel(x,y,z,w=.381,h=.274):
    box(x,y,z+h*.5,w,w*.823,h,boxboard)
    box(x,y,z+h*.5,w*.139,w*.826,h+.001,tape)
    box(x+w*.249,y-w*.416,z+h*.551,.108,.002,.063,paper)
    box(x-w*.269,y+.021,z+h+.001,.136,.085,.002,paper)
def truck(opened=False):
    # 5.68 m distribution truck, opening curb side. Slatted aluminium body and separate liftgate.
    box(-.022,0,.513,5.563,1.587,.296,black)
    for side in [-1,1]:
        for x in [-1.71,1.872]:
            tire(x,.941*side,.395,.395,side)
            box(x,side*.956,.841,.944,.27,.067,gun)
        box(0,.932*side,.367,2.518,.07,.033, gun)
        box(0,.932*side,.546,2.518,.07,.033, gun)
        for x in [-1.124,1.124]:box(x,side*.929,.448,.029,.022,.22, gun)
    rounded(1.943,0,1.135,1.607,2.002,.526,.168,paint[0])
    rounded(1.936,0,1.828,1.515,1.91,.879,.119,wind)
    rounded(1.936,0,2.278,1.656,1.99,.111,.149,paint[0])
    for side in [-1,1]:
        for xx in [1.291,2.551]:box(xx,.941*side,1.784,.093,.09,.862,paint[0])
        box(1.919,side,.984,1.401,.014,.054,jade)
        box(1.413,side*1.024,1.276,.131,.035,.031,black)
        rod((2.514,.948*side,1.769),(2.504,1.117*side,1.953),.016,gun)
        box(2.49,1.128*side,1.908,.072,.078,.269,black)
        box(2.744,.677*side,1.087,.033,.342,.111,frost)
    box(2.723,0,.711,.105,1.856,.224,gun)
    box(2.746,0,1.092,.043,.853,.309,black)
    for j in range(4):box(2.772,0,.991+j*.066,.022,.848,.008,rim)
    box(2.801,0,.72,.015,.43,.128,steelblue)
    box(-.917,0,.913,3.818,2.083,.101,gun)
    box(-.917,0,2.871,3.818,2.083,.111,paint[0])
    for x in [-2.773,.944]:box(x,0,1.898,.089,2.092,1.894,paint[0])
    for side in [-1,1]:
        if side>0 and opened:
            for j in range(3):
                for i in range(3):
                    for h in range(1+(i+j)%3):parcel(-2.075+.827*i,.716-j*.524,.964+h*.322,.564,.321)
            for y in [-.427,.436]:
                for x in [-2.501,.772]:box(x,y,1.885,.029,.045,1.842,gun)
            box(-.918,1.056,2.651,3.782,.065,.284,paint[0])
        else:
            box(-.917,side,1.899,3.781,.083,1.911,paint[0])
            for i in range(32):box(-2.68+i*.113,side*1.047,1.912,.021,.014,1.828,paint[5])
            box(-.917,side*1.066,1.452,3.753,.018,.143,jade)
        for j in range(6):box(-2.559+.655*j,side*1.05,.918,.093,.022,.035,night)
    for q in [-.68,-.472,.472,.68]:box(-2.831,q,1.938,.041,.026,1.671,gun)
    box(-2.748,0,.533,.141,1.961,.119,gun)
    for y in [-.814,.814]:box(-2.824,y,.535,.016,.238,.062,tail)
def bicycle(m):
    for a in [-.55,.55]:
        wheelring(a,0,.335,.309,.026,black,32);wheelring(a,0,.335,.28,.009,rim,24)
        for j in range(12):
            t=j*pi/6
            rod((a,0,.335),(a+.279*cos(t),0,.335+.279*sin(t)),.0025,rim,4)
        rod((a,-.054,.335),(a,.054,.335),.019,gun)
    line([(-.55,0,.335),(-.16,0,.772),(.398,0,.765),(.005,0,.326),(-.55,0,.335)],.022,m)
    rod((.005,0,.326),(-.18,0,.846),.022,m)
    rod((-.179,0,.846),(-.223,0,.934),.015,rim)
    rounded(-.214,0,.947,.241,.153,.036,.054,black)
    for t in [-1,1]:rod((.55,.046*t,.335),(.355,0,.831),.015,m)
    rod((.355,0,.831),(.329,0,.963),.017,rim)
    rod((.327,-.308,.96),(.327,.308,.96),.014,rim)
    for t in [-1,1]:
        rod((.327,.184*t,.96),(.327,.309*t,.96),.022,black)
        rod((0,t*.072,.326),(.103*t,.074*t,.268*t+.326),.009,rim)
        box(.103*t,.129*t,.268*t+.326,.063,.129,.019,gun)
    wheelring(.003,-.061,.326,.084,.012,gun,15)
    rod((-.149,.029,.339),(-.231,.145,.006),.008,gun)
def scooter(m,cargo):
    for x in [-.537,.548]:
        rod((x,-.067,.203),(x,.067,.203),.203,rubber,20)
        for k in [-1,1]:
            rod((x,.067*k,.203),(x,.077*k,.203),.131,rim,16)
            rod((x,.078*k,.203),(x,.083*k,.203),.083,gun)
            rod((x,.084*k,.203),(x,.086*k,.203),.031,rim)
    rounded(.012,0,.291,.865,.372,.093,.107,black)
    rounded(-.369,0,.444,.657,.423,.25,.148,m)
    rounded(-.358,0,.607,.491,.327,.162,.126,m)
    rounded(-.323,0,.717,.581,.349,.084,.149,black)
    for k in [-1,1]:
        rod((.548,.079*k,.203),(.414,.079*k,.706),.026,rim)
        rod((.38,.126*k,.761),(.427,.169*k,1.169),.008,black)
        rounded(.432,.17*k,1.188,.041,.098,.051,.016,gun,3)
    rounded(.381,0,.643,.186,.372,.481,.083,m)
    rod((.379,0,.793),(.29,0,1.011),.023,gun)
    rod((.29,-.324,1.011),(.29,.324,1.011),.019,black)
    rounded(.29,0,1.019,.161,.207,.108,.061,m)
    rod((.371,0,1.024),(.391,0,1.024),.049,frost,16)
    rod((-.102,.109,.253),(-.181,.252,.009),.011,gun)
    if cargo:
        rounded(-.724,0,.765,.459,.456,.051,.032,gun,3)
        rounded(-.724,0,.995,.438,.434,.416,.029,m,4)
        rounded(-.724,0,1.208,.457,.453,.064,.026,black)
        rounded(-.724,0,.913,.442,.442,.038,.025,paper,3)
        for k in [-1,1]:
            box(-.722,.222*k,1.068,.202,.01,.091,paper)
            box(-.722,.228*k,1.068,.109,.004,.026,m)
    else:
        rounded(-.536,0,.803,.364,.314,.179,.139,m)
        rounded(-.536,0,.82,.387,.327,.047,.122,black)
def bench():
    for x in [-.815,.815]:
        box(x,0,.193,.086,.435,.386,gun)
        box(x,0,.392,.133,.616,.046,gun)
        rod((x,.217,.304),(x,.353,.966),.023,gun)
        line([(x,-.18,.424),(x,-.149,.653),(x,.191,.653),(x,.238,.442)],.021,gun)
    for i in range(5):box(0,(i-2)*.12,.441,2.117,.106,.054,timber)
    for j in range(3):box(0,.253+j*.025,.681+j*.112,2.127,.053,.099,timber)
    for j in range(17):
        box(R(-.846,.89),R(-.014,.014)+rng.randint(-2,2)*.12,.4685,R(.048,.13),.003,.001,sand)
    for s in [-1,1]:
        for k in range(5):cyl(s*.813,(k-2)*.12,.47,.006,.004,rim,6)
def umbrella():
    cyl(0,0,.065,.263,.13,gun,16)
    cyl(0,0,1.386,.026,2.773,gun)
    cyl(0,0,2.839,.044,.149,gun)
    for i in range(12):
        a=i*pi/6;c=(i+1)*pi/6
        x,y=1.33*cos(a),1.33*sin(a);u,v=1.33*cos(c),1.33*sin(c)
        m=canvas if i%2 else jade
        panel([(0,0,2.859),(x,y,2.423),(u,v,2.423)],m)
        panel([(x,y,2.423),(x,y,2.317),(u,v,2.317),(u,v,2.423)],m)
        rod((x,y,2.412),(0,0,2.806),.01,gun)
        rod((x*.452,y*.452,2.628),(0,0,2.306),.008,gun,5)
    cyl(0,0,.77,.629,.058,timber,28)
    for i in range(4):
        a=i*pi/2;x,y=.931*cos(a),.931*sin(a)
        cyl(x,y,.192,.061,.384,gun)
        cyl(x,y,.399,.227,.062,timber,20)
        cyl(x,y,.027,.179,.054,gun)
    cyl(.374,.2,.862,.044,.126,paper)
    cyl(.374,.2,.929,.047,.013,black)
def recycle():
    for j,m in enumerate([sky,jade,rust,gun]):
        x=(j-1.5)*.462
        rounded(x,0,.076,.413,.502,.152,.037,black,4)
        rounded(x,0,.521,.432,.536,.782,.053,m,4)
        rounded(x,0,.946,.445,.549,.091,.042,gun,4)
        box(x,-.276,.79,.292,.015,.105,black)
        box(x,-.27,.567,.143,.008,.13,paper)
        for k in range(j+1):box(x-.047+k*.027,-.275,.568,.017,.003,.089,m)
        for k in range(4):box(x+R(-.128,.131),-.27,.191+.042*k,R(.021,.079),.004,.004,sand)
def repair():
    # A barricade on bolted feet, hose, cable reel and stacked pavers.
    for x in [-.732,.732]:
        box(x,.441,.052,.211,.489,.104,black)
        box(x,.441,.604,.052,.052,1.008,gun)
    for h in [.34,.834]:
        box(0,.445,h,1.89,.076,.202,orange)
        for j in range(6):box(-.757+j*.297,.402,h,.137,.012,.202,paper)
    cyl(-.735,.444,1.132,.056,.089,night)
    for j in range(2):
        x=(j-.5)*1.652;y=-.526
        box(x,y,.03,.398,.398,.06,black)
        turn(x,y,.06,[(.159,0),(.032,.562)],orange,12)
        for a in [.178,.352]:
            turn(x,y,.06,[(.161-.225*t,t) for t in [a,a+.087]],paper,12,False)
    for x in [-.421,-.222]:
        rod((x-.023,-.091,.257),(x+.023,-.091,.257),.257,tape,18)
    rod((-.38,-.091,.257),(-.261,-.091,.257),.213,black,18)
    for i in range(5):box(.308,-.118,.031+.067*i,.374,.408,.064,gun)
def trolley():
    rounded(0,0,.157,1.145,.667,.064,.059,gun)
    for x in [-.439,.439]:
        for y in [-.229,.229]:
            rod((x,y-.036,.074),(x,y+.036,.074),.074,rubber)
            box(x,y,.117,.04,.027,.081,rim)
    line([(.504,-.262,.174),(.542,-.262,.94),(.542,.262,.94),(.504,.262,.174)],.021,rim)
    for x in [-.276,.141]:
        parcel(x,0,.189,.382,.337)
    parcel(-.221,0,.529,.303,.234)
def booth():
    # Blind pickup lockers, open shelf, canopy, courier waiting ledge.
    rounded(0,0,.084,2.149,.631,.168,.032,black)
    box(0,0,1.126,2.091,.607,1.954,jade)
    for i in range(4):
        for k in range(4):
            x=-.767+i*.511;z=.415+.396*k
            box(x,-.312,z,.498,.025,.381,paint[0] if i!=3 else amber)
            box(x+.177,-.33,z,.034,.018,.083,black)
            box(x-.143,-.329,z+.112,.103,.013,.039,ind if i==3 and k==1 else gun)
    box(0,-.092,2.097,2.251,.82,.091,black)
    box(0,-.311,1.952,2.04,.026,.103,badge)
    for x in [-.978,.978]:box(x,-.609,.489,.033,.033,.979,gun)
    box(0,-.571,.99,2.22,.234,.036,timber)
    for j in range(2):
        x=.492*j-.346
        box(x,-.566,1.147,.235,.169,.279,boxboard)
        box(x,-.652,1.125,.137,.005,.065,paper)
        for y in [-.633,-.494]:
            line([(x+.068*cos(t*pi/8),y,1.269+.109*sin(t*pi/8)) for t in range(9)],.004,tape,5)
def bollards():
    for j in range(3):
        x=(j-1)*.988
        cyl(x,0,.031,.097,.062,gun)
        cyl(x,0,.389,.057,.721,gun)
        cyl(x,0,.649,.06,.062,amber)
        cyl(x,0,.748,.061,.022,sand)
path=D/'layout.py'
exec(compile(path.read_text(),str(path),'exec'))
b.context.view_layer.update()
with (D/'Placement.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('ID Asset Group X Y Z Yaw Xmin Ymin Zmin Xmax Ymax Zmax'.split())
    for u in rows:
        ob=s.objects[u[0]].children[0]
        bb=[ob.matrix_world@V(k) for k in ob.bound_box]
        out.writerow(u+[round(fn(c[i] for c in bb),5) for fn in [min,max] for i in range(3)])
s.render.filepath='//Props.png';b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'Props.blend'),compress=True)
print('Props',len(rows),'placements',len(b.data.meshes),'meshes',len(s.objects),'objects',sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),'tri',flush=True)
