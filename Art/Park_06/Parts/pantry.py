"""P06 additions for OF_009. Run once on an open working copy, before moving into floor coordinates. Metres."""
import bpy as b, math, random
from math import cos,sin,pi
S=b.context.scene
assert not b.data.collections.get('P06 Pantry Dressing'), 'P06 already present'
G=b.data.collections.new('P06 Pantry Dressing')
S.collection.children.link(G)
rng=random.Random(6107)
def material(name,color,rough=.47,metal=0,weave=0,alpha=1):
    m=b.data.materials.new('P06 Pantry '+name)
    m.use_nodes=True
    c=tuple((v/255)**2.2 for v in bytes.fromhex(color))
    m.diffuse_color=(*c,alpha)
    nt=m.node_tree
    sh=nt.nodes.get('Principled BSDF')
    for k,v in [('Base Color',(*c,1)),('Roughness',rough),('Metallic',metal),('Alpha',alpha)]:
        sh.inputs[k].default_value=v
    if weave:
        a=nt.nodes.new('ShaderNodeTexCoord');a.location=(-880,0)
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=weave;n.inputs['Detail'].default_value=2;n.location=(-675,0)
        r=nt.nodes.new('ShaderNodeValToRGB');r.location=(-432,68)
        r.color_ramp.elements[0].color=tuple(v*.56 for v in c)+(1,)
        r.color_ramp.elements[1].color=tuple(v*1.3 for v in c)+(1,)
        nt.links.new(a.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],sh.inputs['Base Color'])
    return m
steel=material('Brushed nickel','a1a8a9',.24,.8)
enamel=material('Glazed milk','e9e8dd',.21)
sage=material('Glazed thyme','728d7d',.24)
marine=material('Glazed ink','30424a',.22)
canvas=material('Coated canvas','265357',.86,0,392)
web=material('Woven binding','a6673b',.78,0,460)
ink=material('Zipper tape','1e2d2d',.7)
card=material('Kraft corrugated','ae7950',.77,0,202)
liner=material('Kraft flaps','c49a6e',.72,0,247)
paper=material('Paper sleeves','f1ecd8',.61)
amber=material('Foil pouch ochre','c87430',.48,.18)
foil=material('Foil pouch pine','47655a',.48,.18)
tea=material('Black tea','643613',.18)
drop=material('Clear water','adbed0',.08)
dd=drop.node_tree.nodes['Principled BSDF']
dd.inputs['Transmission Weight'].default_value=.75;dd.inputs['IOR'].default_value=1.33
scuff=material('Scuffed veneer','8c6748',.72,0,0,.46)
lightmark=material('Rubbed edge','e3c098',.52,0,0,.55)
def mesh(n,v,faces,m,pos=(0,0,0),bevel=0,smooth=False):
    data=b.data.meshes.new('P06_Pantry_'+n)
    data.from_pydata(v,[],faces);data.materials.append(m);data.update()
    o=b.data.objects.new('P06 Pantry / '+n,data);G.objects.link(o);o.location=pos
    if bevel:
        mod=o.modifiers.new('Soften','BEVEL');mod.width=bevel;mod.segments=3 if bevel>.003 else 2;mod.harden_normals=True
    if smooth:
        for p in data.polygons:p.use_smooth=True
    return o
def block(n,x,y,z,w,d,h,m,bev=0,angle=0):
    v=[(a*w*.5,t*d*.5,k*h*.5) for k in (-1,1) for a,t in ((-1,-1),(1,-1),(1,1),(-1,1))]
    o=mesh(n,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,(x,y,z),bev)
    o.rotation_euler.z=angle
    return o
def revolve(n,x,y,z,profile,m,steps=24):
    v=[(r*cos(2*pi*j/steps),r*sin(2*pi*j/steps),h) for r,h in profile for j in range(steps)]
    f=[(i*steps+j,i*steps+(j+1)%steps,(i+1)*steps+(j+1)%steps,(i+1)*steps+j) for i in range(len(profile)-1) for j in range(steps)]
    f.extend([tuple(reversed(range(steps))),tuple(range(len(v)-steps,len(v)))])
    return mesh(n,v,f,m,(x,y,z),smooth=True)
def cord(n,pts,r,m):
    d=b.data.curves.new('P06_Pantry_'+n,'CURVE');d.dimensions='3D';d.fill_mode='FULL';d.bevel_depth=r;d.bevel_resolution=1;d.use_fill_caps=True
    line=d.splines.new('POLY');line.points.add(len(pts)-1)
    for coord,p in zip(pts,line.points):p.co=(*coord,1)
    d.materials.append(m);o=b.data.objects.new('P06 Pantry / '+n,d);G.objects.link(o);return o
# A removable 32 x 24 cm drainer behind the original hanging dishcloth.
block('Drain base',1.686,2.779,.911,.316,.242,.010,sage,.0046)
for sgn in [-1,1]:
    block('Catch lip',1.686,2.779+.117*sgn,.919,.31,.005,.011,sage,.0018)
    block('Catch lip',1.686+.154*sgn,2.779,.919,.005,.229,.011,sage,.0018)
for y in (2.692,2.866):
    block('Anti slip rail',1.686,y,.923,.289,.008,.014,ink,.0025)
for j in range(14):
    x=1.55+j*.021
    block('Draining slat',x,2.779,.932,.004,.198,.004,steel,.0018)
for x in [1.545,1.577,1.609,1.641,1.673]:
    cord('Plate tine',[(x,2.694,.93),(x,2.718,.983),(x,2.723,.987),(x,2.835,.987),(x,2.84,.983),(x,2.864,.93)],.0019,steel)
for j,m in enumerate([enamel,sage,enamel,marine]):
    x=1.55+.032*j
    r=[.081,.087,.079,.089][j]
    # Profile spun about X with rim seated at z=0.934.
    plate=revolve('Rinsed side plate',x,2.779,.934+r,[(.001,0),(.039,0),(.045,.001),(r*.93,.013),(r,.018),(r,.021),(r*.97,.022),(r*.86,.016),(.042,.005),(.001,.005)],m,36)
    plate.rotation_euler.y=pi/2
for j,m in enumerate([enamel,marine]):
    x=1.759;y=2.733+j*.091
    revolve('Inverted tumbler',x,y,.934,[(.033,0),(.037,0),(.038,.002),(.033,.094),(.031,.096),(.028,.096),(.028,.093),(.001,.093)],m,28)
    revolve('Foot ring',x,y,1.030,[(.025,0),(.027,.001),(.026,.003),(.024,.003),(.023,0),(.025,0)],steel,28)
# Modest splash droplets are concentrated on the tray foot side.
for j in range(11):
    rr=rng.uniform(.001,.0037)
    x=rng.uniform(1.506,1.825);y=rng.uniform(2.593,2.65)
    revolve('Water beads',x,y,.9061,[(rr*.74,0),(rr,rr*.2),(rr*.75,rr*.49),(rr*.12,rr*.62)],drop,9)
# Tea steeping in the existing terracotta mug. Thread draped over its front outside corner.
revolve('Brew',1.975,2.552,.981,[(.038,0),(.039,.001),(.0385,.002),(.002,.002)],tea,30)
cord('Tea thread',[(1.972,2.549,.982),(1.986,2.516,.9962),(1.989,2.509,.9966),(1.991,2.507,.99),(1.991,2.506,.956)],.00051,paper)
block('Tea tag',1.991,2.505,.954,.019,.001,.019,foil,.00025,.24)
block('Tea tag stripe',1.991,2.504,.957,.014,.0004,.002,paper,0,.24)
# Torn sachet on the dry side, with crimped seams and an unprinted paper seal.
for j,(x,y,z,w,m) in enumerate([(1.855,2.422,.90615,.064,foil),(1.919,2.389,.9061,.010,amber)]):
    def point(u,v,dz=0):
        t=-.24+j*.69
        return (x+u*cos(t)-v*sin(t),y+v*cos(t)+u*sin(t),z+dz)
    verts=[];faces=[]
    for f in range(15):
        v=.077*(f/14-.5)
        for i in range(7):
            u=w*(i/6-.5)
            if i==(0 if j else 6):u+=.0009*(1 if f%2 else -1)
            verts.append(point(u,v,.003*sin(i*pi/6)*sin(f*pi/14)+(.0004 if f%2 else 0)))
            if i and f:
                k=len(verts)-1;faces.append((k-8,k-7,k,k-1))
    o=mesh('Opened tea packet' if not j else 'Torn seal',verts,faces,m)
    o.modifiers.new('Paper edge','SOLIDIFY').thickness=.00014
    for f in [-1,1]:
        for t in [0,.0014]:cord('Crimp', [point(w*.46*side,(.036+t)*f,.00065) for side in [-1,1]],.00021,paper)
block('Sachet wrapping',1.853,2.42,.9094,.035,.022,.00055,amber,.00021,-.24)
# A soft insulated tote left beside the phone on the 905.5 mm-high breakfast ledge.
prior=set(G.objects)
X,Y=.255,1.112
block('Lunch tote',X,Y,1.0115,.226,.299,.212,canvas,.024)
block('Tote base tape',X,Y,.929,.229,.303,.041,ink,.013)
block('Zip track',X,Y,1.104,.228,.300,.013,ink,.005)
block('Insulated flap',X,Y,1.124,.23,.303,.029,canvas,.014)
block('Outer pocket',X+.109,Y,1.015,.017,.209,.119,canvas,.0075)
block('Pocket binding',X+.119,Y,1.073,.004,.204,.006,web,.001)
block('Blank fabric patch',X+.1186,Y,1.023,.002,.053,.023,web,.001)
for sign in (-1,1):
    # A flat woven webbing loop follows a curved centreline, one loop on each side.
    side=X+sign*(.121 if sign==1 else .114)
    pts=[(side,Y-.092,.935),(side,Y-.092,1.091),(side+sign*.011,Y-.092,1.142)]
    for i in range(13):
        a=pi*i/12
        pts.append((side+sign*.011-sign*.066*sin(a),Y-.092*cos(a),1.149+(.08+.017*sign)*sin(a)))
    pts.extend([(side+sign*.011,Y+.092,1.142),(side,Y+.092,1.091),(side,Y+.092,.935)])
    verts=[];faces=[]
    for i,(x,y,z) in enumerate(pts):
        _,y1,z1=pts[max(i-1,0)];_,y2,z2=pts[min(i+1,len(pts)-1)]
        length=math.hypot(z2-z1,y2-y1)
        for p in [-.009,.009]:verts.append((x,y+p*(z2-z1)/length,z-p*(y2-y1)/length))
        if i:faces.append((2*i-2,2*i-1,2*i+1,2*i))
    loop=mesh('Webbing loop',verts,faces,web,smooth=True)
    loop.modifiers.new('Tape thickness','SOLIDIFY').thickness=.0026
block('Zip pull',X+.117,Y-.044,1.098,.006,.012,.022,steel,.001)
for ob in set(G.objects)-prior:
    ob.location=(.198+(ob.location.x-X)*.7,1.057+(ob.location.y-Y)*.7,.9055+(ob.location.z-.9055)*.7)
    ob.scale=(.7,.7,.7)
# Stock carton and three nested stacks of paper cups on the fridge. Front smooth shipping label remains blank.
cx,cy=3.637,2.637
block('Kraft base',cx,cy,1.881,.405,.32,.006,card,.001)
for sign in [-1,1]:
    block('Carton side',cx+.1995*sign,cy,1.964,.006,.32,.16,card,.001)
    block('Carton wall',cx,cy+.157*sign,1.964,.394,.006,.16,card,.001)
    a=sign*.33
    flap=block('Angled flap',cx+.1995*sign+.052*sin(a),cy,2.044+.052*cos(a),.005,.292,.104,liner,.001)
    flap.rotation_euler.y=a
block('Strip of tape',cx+.044,cy-.1607,1.959,.038,.001,.149,liner)
block('Delivery label',cx-.084,cy-.161,1.949,.127,.001,.068,paper)
block('Packing colour',cx-.118,cy-.1618,1.949,.034,.00045,.051,foil)
for i,(x,y,levels) in enumerate([(3.531,2.58,12),(3.657,2.61,18),(3.775,2.667,9)]):
    z=1.884
    for j in range(levels):
        t=z+.010*j
        if j==0:
            revolve('Paper cup',x,y,t,[(.026,0),(.042,.102),(.043,.103),(.043,.107),(.041,.107),(.025,.002)],paper,20)
        else:
            revolve('Cup stack lip',x,y,t,[(.041,.094),(.042,.102),(.043,.103),(.043,.107),(.041,.107),(.040,.097)],paper,20)
# A few rubbed edges and minor wet marks below the sink. Existing oak slab front is at Y=2.3885.
for j in range(21):
    x=rng.choice([1.006,1.468,2.390])+rng.uniform(-.005,.005)
    z=rng.uniform(.124,.183)
    if 1.011<x<1.016 or 1.473<x<1.478:continue
    length=rng.uniform(.008,.032)
    cord('Rubbed veneer',[(x-length,2.38802,z),(x-.003,2.38802,z+.0022)],rng.uniform(.00035,.00085),rng.choice([scuff,lightmark]))
for x in (.972,1.083,1.185):
    cord('Faint drip',[(x,2.3882,.858),(x-.0008,2.3881,.838),(x+.0005,2.3881,.805+rng.uniform(-.02,.02))],.00068,scuff)
print('P06 Pantry made',len(G.objects),'objects')
