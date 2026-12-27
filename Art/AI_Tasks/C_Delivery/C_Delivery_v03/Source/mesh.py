"""In centimetres until the vertex buffer is written. Material keys follow v02."""
import bpy as b, bmesh, random, math
from math import pi,cos,sin,exp,sqrt,atan2,hypot
from mathutils import Vector as V
TAU=2*pi
def clamp(x):return min(1,max(0,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
def bell(t):return exp(-t*t) if abs(t)<3.5 else 0.
def span(a,c,n):return [a+(c-a)*i/n for i in range(n+1)]
def start():
    global verts,faces,slots,uvs,groups,shading
    verts=[];faces=[];slots=[];uvs=[];groups={};shading=[]
def add(points,label):
    at=len(verts);verts.extend(points)
    ids=list(range(at,len(verts)));groups.setdefault(label,[]).extend(ids)
    return ids
def face(ids,slot,uv=None,flip=False,sm=True):
    if uv is None:uv=[(verts[i][0]*.1,verts[i][1]*.1+verts[i][2]*.1) for i in ids]
    faces.append(ids[::-1] if flip else ids);slots.append(slot);shading.append(sm);uvs.append(uv[::-1] if flip else uv)
def grid(rows,slot,label,uv=None,flip=False,omit=None,sm=True):
    h=len(rows)-1;w=len(rows[0])-1;idx=[add(row,label) for row in rows]
    for j in range(h):
        for i in range(w):
            if omit and omit(i,j):continue
            corners=((i,j),(i+1,j),(i+1,j+1),(i,j+1))
            face([idx[y][x] for x,y in corners],slot if type(slot)==str else slot[j],
                 [uv(x,y) for x,y in corners] if uv else None,flip,sm)
    return idx
def tube(path,r,slot,label,n=10,twist=0,caps=False):
    p=list(map(V,path));rows=[];u=V((0,1,0));length=0
    closed=(p[0]-p[-1]).length<.00001
    for i,a in enumerate(p):
        if i:length+=(a-p[i-1]).length
        t=((p[1]-p[-2]) if closed and i in (0,len(p)-1) else p[min(i+1,len(p)-1)]-p[max(i-1,0)]).normalized()
        if abs(t.dot(u))>.96:u=V((1,0,0)) if abs(t.x)<.9 else V((0,0,1))
        v=t.cross(u).normalized();u=v.cross(t)
        def point(q):
            rad=r
            if twist:
                # Round three-strand twist with valleys between the plies.
                a1=3*q-length*twist
                rad*=1-.32*(.5+.5*cos(a1))**2+.024*sin(7*q-4.5*length)+.018*sin(length*3)
            return a+rad*(cos(q)*u+sin(q)*v)
        rows.append([point(TAU*j/n) for j in range(n+1)])
    if closed:rows[-1]=rows[0]
    ids=grid(rows,slot,label,lambda i,j:(i/n,j/(len(p)-1)))
    if caps:
        face(ids[0][:-1],slot,flip=True,sm=False);face(ids[-1][:-1],slot,sm=False)
def finish(kind,keys):
    name='SM_KOD_CDL_'+kind+'_Hero_v03'
    if kind=='Bag':
        # Preserve the v02 outer envelope without moving the ticket or rope mounts.
        for i,(x,y,z) in enumerate(verts):
            if abs(x)>12.88:
                x=math.copysign(12.88+.678*math.tanh((abs(x)-12.88)/.678),x)
                verts[i]=(x,y,z)
    me=b.data.meshes.new(name);me.from_pydata([V(v)*.01 for v in verts],[],faces);me.update()
    for k in keys:me.materials.append(M[k])
    layer=me.uv_layers.new(name='UV0')
    for poly,mat,uv,sm in zip(me.polygons,slots,uvs,shading):
        poly.material_index=keys.index(mat);poly.use_smooth=sm
        for index,co in zip(poly.loop_indices,uv):layer.data[index].uv=co
    obj=b.data.objects.new(name,me);lib.objects.link(obj)
    for label,ids in groups.items():obj.vertex_groups.new(name=label).add(ids,1,'REPLACE')
    bm=bmesh.new();bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00000045)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS')
    for e in bm.edges:
        if e.is_manifold and e.calc_face_angle(0)>.8:e.smooth=False
    bm.to_mesh(me);bm.free();me.update()
    obj.asset_mark();obj['Front']='-Y';obj['Base']='Z=0, metric'
    print('BUILT',kind,len(me.vertices),len(me.loop_triangles),flush=True)
    return obj

# Each crease has its own centre line, width and signed depth.
def line(x,y,x0,y0,x1,y1,r,h):
    dx=x1-x0;dy=y1-y0;d=dx*dx+dy*dy
    t=((x-x0)*dx+(y-y0)*dy)/d
    if t<=0 or t>=1:return 0.
    k=4*t*(1-t)
    u=((x-x0)*dy-(y-y0)*dx)/(sqrt(d)*r*(.47+.62*k))
    if abs(u)>3.8:return 0.
    return h*k*(bell(u)-.45*bell((u-1.43)*.94))
folds=[
(-14.9,4.8,-3.5,9.2,.45,-.24),(-14,4.7,-8.1,12,.30,-.18),
(-13.8,6.4,-7.1,6.9,.31,.20),(-11,0,-7.4,5.8,.49,-.20),
(-14,17.7,-8.2,21.5,.44,.15),(-13.9,17,-9.2,17.5,.51,-.18),
(-7.6,29,-4.8,22,.24,.18),(-6.1,26.4,-10.1,19,.31,-.18),
(-6.7,26.1,-.9,20.6,.47,-.21),(-5.3,27,-5,22,.24,-.10),
(5.9,26.8,1.5,20.8,.45,-.16),(6.1,25.6,10.8,18.5,.44,-.20),
(5.6,23.6,7.7,29,.31,-.19),(4,29,5.9,24.5,.23,-.12),
(14.7,22.3,9.1,17.3,.39,-.23),(14,20.9,10,19.7,.35,.22),
(14.1,7,8.9,10.3,.45,.23),(13.9,6.6,8.4,4.3,.39,-.21),
(14.4,9.2,11.8,3.7,.24,-.17),(13.3,2.4,4.2,2,.38,-.17),
(-4.7,.1,1,4.9,.36,-.14),(12,0,10,5,.29,-.13)]
def edge(s,z):
    f=z/28
    return s*(13.48-.28*bell(z/.75)-.17*bell((z-7-s*.5)/1.6)-.45*f**5+.05*sin(.79*z+s)+.042*sin(z*1.4+3*s))*1.
def top(x,s):
    return 27.64+.17*sin(x*.34+1.5*s)+.1*sin(x*.81+.4*s)+.038*cos(x*1.85+s)+.18*bell((abs(x)-5.8)/1.55)
def point(s,x,z):
    f=z/28;t=x/13.5
    X=x+abs(t)**2*(edge(1 if x>0 else -1,z)-13.5*(1 if x>0 else -1))
    X+=.14*sin(z*.25+t+.3*s)*sin(f*pi)+.07*f**6*sin(1.2*x)
    Z=z+(top(x,s)-28)*f**7+.045*sin(z*.54+x*.8+s)*sin(f*pi)
    d=7.73-.28*bell(z/.75)-2.26*f**5
    d+=.11*sin(x*.52+f*6+s)*sin(pi*f)+.12*cos(z*.59-.22*x+s)*sin(pi*f)
    d+=.085*sin(.98*x+z*.4+.51*sin(.5*z))*sin(pi*f)
    d+=.44*(1-t*t)*sin(f*pi)*bell((z-11)/9)
    d+=f**4*(.71*bell((abs(x)-5.8)/2.3)-.57*bell((x-s*.8)/3.6)+.14*sin(x*1.28+s))
    d-=.20*bell((z-1.22-.062*sin(x))/.22)
    d-=.18*bell((z-6.24-.034*x-.12*sin(x*.6))/.38)
    d+=.11*bell((z-5.71-.035*x)/.54)
    d+=1.32*sum(line(x if s==-1 else -x,z,*params) for params in folds)
    d+=.022*sin(2.4*x+sin(z*2)+s)*sin(z*1.47-x*.49)*(.5+abs(t))
    d-=.095*bell((13.5-abs(x))/.14)
    # Flatten the seating surface under the four reinforced holes.
    d+=(6.63+.041*s-.015*(z-25)-d)*bell((abs(x)-5.8)/.87)*bell((z-25)/.86)
    d=min(d,8.085)-.047*bell((d-8.085)/.12)
    if s==-1:
        # The thermal slip stiffens the local paper, particularly at the upper glue line.
        w=smooth((X-1.35)/1.41)*smooth((11.2-X)/1.45)*smooth((Z-10.6)/1.61)*smooth((25.2-Z)/1.71)
        d+=.82*w*(7.48-.049*(Z-12)-d+.051*sin(.97*X+.35*Z))
    return V((X,s*d,Z))
def make_bag():
    start()
    xs=span(-13.5,-6.4,21)[:-1]+span(-6.4,-5.2,6)[:-1]+span(-5.2,5.2,30)[:-1]+span(5.2,6.4,6)[:-1]+span(6.4,13.5,21)
    zs=[0,.14,.32,.57,.87,1.1,1.22,1.38,1.62]+span(1.92,24.4,64)[:-1]+span(24.4,25.6,6)[:-1]+span(25.6,27.87,10)+[28]
    for s in [-1,1]:
        label='Front' if s<0 else 'Back'
        def uv(x,z):return (.5-s*x/27,z/28)
        def omit(i,j):return abs(abs((xs[i]+xs[i+1])/2)-5.8)<.6 and abs((zs[j]+zs[j+1])/2-25)<.6
        grid([[point(s,x,z) for x in xs] for z in zs],'Bag',label,lambda i,j:uv(xs[i],zs[j]),s>0,omit)
        # Return the top rim to the inside and double over the upper 23 mm.
        def turn(x,z,offset,up):return point(s,x,z)+V((0,-s*offset,up))
        paths=[(28,0,0),(28,.024,.04),(28,.068,.043),(28,.094,0),(27.86,.101,0),(27.57,.109,0),(27.17,.107,0),(26.77,.097,0),(26.31,.11,0),(25.85,.095,0),(25.78,.079,0),(25.78,.045,0)]
        grid([[turn(x,*p) for x in xs] for p in paths],'Kraft',label+' rolled hem',flip=s>0)
        for h in (-1,1):
            # Square grid to through-hole with a compressed annular paper insert.
            q=span(-.6,.6,6)[:-1]
            rim=[(x,-.6) for x in q]+[(.6,x) for x in q]+[(-x,.6) for x in q]+[(-.6,-x) for x in q]+[(-.6,-.6)]
            rr=[(hypot(x,z),atan2(z,x)) for x,z in rim]
            def rimxy(i,j):
                r,angle=rr[i]
                r=[r,.462,.419,.39,.355,.31,.28,.275,.302][j]
                return h*5.8+r*cos(angle),25+r*sin(angle)
            grid([[point(s,*rimxy(i,j))+V((0,s*d,0)) for i in range(25)] for j,d in enumerate([0,0,.033,.049,.065,.054,.022,-.11,-.137])],['Bag','Kraft','Kraft','Cord','Cord','Cord','Hole','Hole'],label+' pressed eyelets',lambda i,j:uv(*rimxy(i,j)),s>0)
        # Separate splines, different pull angles and a slightly slumped rear loop.
        path=[(-5.8,6.14,24.93),(-5.8,6.60,25),(-5.81,7.19,25.1),(-5.94,7.45,25.61)]
        if s==-1:
            path+=[(-6.18,7.18,27.48),(-6.37,6.5,30.17),(-5.78,5.58,33.73),(-4.5,4.48,36.3),(-2.26,3.31,38.04),(.38,2.98,38.69),(2.8,3.34,37.95),(4.46,4.24,36.25),(5.32,5.65,33.61),(5.87,6.98,29.84),(5.96,7.47,27.1)]
        else:
            path+=[(-5.63,7.15,27.57),(-5.11,6.46,30.18),(-4.58,5.87,33.6),(-3.56,4.92,36.2),(-1.55,3.47,37.9),(.54,2.46,38.19),(2.98,2.75,37.46),(4.76,3.78,35.8),(6.15,5.72,32.6),(6.39,6.85,29.57),(6.11,7.27,26.94)]
        path+=[(5.82,7.46,25.53),(5.8,7.23,25.14),(5.8,6.55,25),(5.8,6.1,24.91)]
        ps=[V((x,s*y,z)) for x,y,z in path];pts=[]
        for i in range(len(ps)-1):
            a,c,d,e=ps[max(0,i-1)],ps[i],ps[i+1],ps[min(i+2,len(ps)-1)]
            for t in span(0,1,max(5,round((d-c).length*9)))[:-1]:
                pts.append((2*c+(-a+d)*t+(2*a-5*c+4*d-e)*t*t+(-a+3*c-3*d+e)*t**3)*.5)
        tube(pts+[ps[-1]],.251,'Cord',label+' paper twist',24,7.12,True)
        for h in [-1,1]:
            tube([(h*5.8,s*6.24,z) for z in (24.59,24.64,25,25.38,25.43)],.285,'Cord',label+' stops',16,0,True)
    for h in [-1,1]:
        def side(u,z):
            p=point(-1,13.5*h,z).lerp(point(1,13.5*h,z),(u+1)*.5)
            f=z/28
            g=(1-abs(u))**.88
            t=z-6.5*(1-abs(u))*(1+.08*h)
            d=(.32+3.5*f**3+.22*sin(z*.43+h))*g
            d+=.27*bell(u/.075)*smooth(z/5)
            d+=.31*bell(t/.32)-.18*bell((t-.48)/.46)
            d+=.34*bell((z-6.55)/.39)*g
            d-=.36*sin(pi*abs(u))*sin(pi*f)
            d+=line(u*8,z,-9,20,0,12,.36,.34)+line(u*8,z,-7,5,2,13,.55,-.29)
            d+=.13*sin(z*.54+u*5+h)*g+.085*sin(14*u-z*.36)*sin(z*.42)*g
            p.x-=h*d*smooth((1-abs(u))/.11)*smooth(z/.6)
            p.y+=(.63*h*f**2+.26*sin(z*.56+h))*g
            p.z-=(.67+.2*h)*g*f**5
            return p
        us=span(-1,1,42)
        label='Gusset '+str(h)
        grid([[side(u,z) for u in us] for z in zs],'Kraft',label,flip=h<0)
        tube([side(u,28) for u in us],.052,'Kraft',label+' edge',8)
        if h==1:
            grid([[side(u,z)+V((.034,0,0)) for u in (.65,.71,.78)] for z in zs],'Kraft','Glued tab')
    def base_edge(h):
        return [point(-1,h*13.5,0).lerp(point(1,h*13.5,0),(u+1)*.5) for u in us[1:-1]]
    bottom=[point(-1,x,0) for x in xs]+base_edge(1)+[point(1,x,0) for x in xs[::-1]]+base_edge(-1)[::-1]
    face(add(bottom,'Bottom'),'Kraft',flip=True,sm=False)
    return finish('Bag',['Bag','Kraft','Cord','Hole'])

def make_ticket():
    start()
    def slip(u,v):
        # Small off-axis application, a curled lower corner, fine cut teeth.
        x=(u-.5)*6.93+.119*v
        z=v*10.935+.075*(1-u)+.0042+(.034 if (round(u*48)%2 and v==0) else 0)
        wx=x+6.05;wz=z+12.3
        a,c=wx,wz
        for _ in range(3):
            p=point(-1,a,c)
            a+=wx-p.x;c+=wz-p.z
        gap=.057+.075*(1-v)+(.134+.14*u+.068*sin(u*8))*(1-v)**5
        gap+=.36*(u**6)*(1-v)**4+.14*(1-u)**6*v**8
        return (x,p.y+8.0435-gap,z)
    grid([[slip(i/48,v) for i in range(49)] for v in [0,.012]+span(.031,1,40)],'Ticket','Thermal slip',
         lambda i,j:(i/48,([0,.012]+span(.031,1,40))[j]))
    o=finish('Ticket',['Ticket'])
    m=o.modifiers.new('Thermal paper','SOLIDIFY');m.thickness=.00009
    return o

def make_cup():
    start()
    N=144;angles=span(0,TAU,N)
    def ring(r,z):return [V((-r*sin(t),r*cos(t),z)) for t in angles]
    profile=[(2.83,0),(2.98,0),(3.04,.008),(3.146,.057),(3.202,.14),(3.22,.21),(3.22,.292),(3.24,.32),(3.22,.38),(3.222,.47),(3.29,.55),(3.36,1.4),(4.29,12.5),(4.44,14.3),(4.48,14.86),(4.50,15.07),(4.532,15.23),(4.527,15.33),(4.54,15.365),(4.674,15.43),(4.729,15.495),(4.75,15.603),(4.747,15.678),(4.726,15.74),(4.69,15.796),(4.63,15.831),(4.57,15.844),(4.53,15.837),(4.49,15.82),(4.425,15.779),(4.4,15.765)]
    grid([ring(r,z) for r,z in profile],['Edge']*7+['Tea']*11+['Edge']*(len(profile)-19),'Formed cup',lambda i,j:(i/N,max(.0,(profile[j][1]-1.66)/14.34)))
    face(add(ring(2.83,0)[:-1],'Foot'),'Edge',flip=True,sm=False)
    for z,r,rad in [(15.21,4.513,.025),(15.29,4.525,.022),(15.377,4.556,.033),(15.475,4.699,.026)]:
        tube(ring(r,z),rad,'Edge','Rim bead',8)
    def film(r,t):
        f=r/4.71
        crimp=(.017*sin(54*t+.73*sin(t*13))+.012*sin(32*t)+.011*sin(24*t-5*r))*f**10
        wave=(.022*sin(4*t+r)+.014*sin(7*t+1.8*r))*f**3
        z=15.85+.067*(1-f*f)+.048*bell((r-4.59)/.085)-.024*bell((r-4.34)/.07)
        z+=wave+crimp+.011*sin(11*r-2*t)*f**4
        r+=.021*(sin(18*t)+.4*sin(35*t))*f**16
        return (-r*sin(t),r*cos(t),z)
    radii=[4.706,4.671,4.63,4.59,4.54,4.45,4.4,4.32,4.275,4.21,4.1,3.94,3.7,3.4,3,2.5,2,1.42,.82,.41]
    rows=[[film(r,t) for t in angles] for r in radii]
    def fmap(p):return (.5+p[0]/9.44,.5+p[1]/9.44)
    grid(rows,'Film','Heat seal',lambda i,j:fmap(rows[j][i]))
    face(add(rows[-1][:-1],'Heat seal'),'Film',[fmap(p) for p in rows[-1][:-1]])
    # Partly flattened ellipsoids, clustered like coalescing cold condensate.
    rng=random.Random(1207);drops=[]
    for i in range(288):
        a=rng.uniform(-2.46,2.72);z=rng.uniform(6.33,15.14)
        if abs(a)<.57 and z<13.2 and rng.random()<.89:continue
        radius=.022+.104*rng.random()**2.4
        elong=rng.uniform(1.05,1.72)
        if rng.random()<.28 and drops:
            aa,zz,rr=drops[-1];a=aa+rng.uniform(-.084,.084);z=min(15.1,zz+rng.uniform(.18,.46));radius*=.61
        if any(hypot((a-aa)*4,(z-zz)/1.45)<radius+rr for aa,zz,rr in drops):continue
        drops.append((a,z,radius))
        n=10 if radius>.052 else 6
        r=3.29+(z-.55)*1.24/14.82
        normal=V((sin(a),-cos(a),-.084)).normalized();tan=V((cos(a),sin(a),0));up=normal.cross(tan)
        center=V((r*sin(a),-r*cos(a),z))-normal*.28*radius
        def dew(q,t):
            return center+radius*(normal*cos(t)+tan*cos(q)*sin(t)*(1-.23*sin(q))+up*elong*sin(t)*sin(q))
        grid([[dew(q,t) for q in span(0,TAU,n)] for t in span(2.1,0,5 if n==10 else 3)],'Dew','Beads',flip=False)
    return finish('Cup',['Tea','Edge','Film','Dew'])

def make_tray():
    start()
    # Two pressed wells share a central bridge. Low skirt between wells,
    # compressible ribs and an undulating flange at the die-cut edge.
    N=128
    rng=random.Random(37)
    for s in [-1,1]:
        angles=span(0,TAU,N)
        def footprint(a,d,m):
            u,v=abs(a),abs(d)
            # Ray against a rounded rectangle, with an interior half-edge.
            r=m/max(u,v);k=m-2.38
            if min(u,v)*r>k and a*s>=0:
                p=k*(u+v);r=p+sqrt(max(0,p*p-2*k*k+2.38**2))
            if a*s<0:
                if u>=v:return 0.,m*d/u
                return s*(6-6*u/v),d*m/v
            return s*6+a*r,d*r
        def rim(t,inset,z,amount):
            a,d=cos(t),sin(t)
            x,y=footprint(a,d,5.96-inset)
            near=bell(x/1.65)
            wavy=.031*sin(x*3.6+y*2.73)+.015*cos(x*6.7-y*5.21)+.026*sin(x*1.62-y*2.81)
            front=smooth(abs(y)/5.94)
            dip=front*(1.18*near+.19*bell((abs(x)-9.7)/1.15))
            y-=d/abs(d)*dip if abs(d)>.0001 else 0
            # Deep pressed finger flutes at the two ends and front of each cup.
            folds=(bell((abs(x)-2.78)/.57)+bell((abs(x)-9.04)/.54))*front
            ends=(bell((abs(y)-2.4)/.78)+.45*bell(y/.56))*smooth((abs(x)-8.8)/1.25)
            war=smooth(z/.6)
            x-=s*ends*(.735*amount+.04)*war
            y-=(1 if y>0 else -1)*folds*(.88*amount+.037)*war
            x+=wavy*.57*war*smooth(abs(x)/1.4)
            y+=wavy*.61*war
            z+=war*((-.96*near*front-.26*(folds+ends))*smooth((z-3)/2.9)+wavy-.053)
            return (x,y,z)
        label='Well '+str(s)
        def wall(t,r,z,c):
            a,d=cos(t),sin(t)
            # Compression nibs above the seat, clear of the tapered cup wall.
            r+=c*(.032*sin(t*13.0+z*.34+s)+.018*cos(7*t+z)+.009*sin(39*t))
            return (6*s+r*a,r*d,z+c*.026*sin(t*5+s))
        rows=[]
        for r,z,c in [(3.34,.55,0),(3.43,.574,0),(3.52,.664,.4),(3.58,.84,1),(3.64,1.23,1),(3.73,2.5,1),(3.9,4.5,1),(4.01,5.48,1),(4.07,5.68,1),(4.2,5.84,1),(4.34,5.91,1),(4.46,5.93,1)]:
            rows.append([wall(t,r,z,c) for t in angles])
        for f in [.28,.6,1]:
            rows.append([V(rows[11][i]).lerp(V(rim(t,.4,5.968,0)),f) for i,t in enumerate(angles)])
        for inset,z,c in [(.29,5.95,0),(.19,5.927,0),(.082,5.879,0),(.008,5.789,0),(0,5.62,0),(.029,5.542,0),(.086,5.501,0),(.257,5.452,0),(.322,5.37,.1),(.365,5.18,.35),(.412,4.92,.71),(.48,4.5,.96),(.546,4.1,1),(.63,3.6,1),(.77,2.51,1),(.916,1.35,.83),(1.047,.67,.62),(1.08,.43,.41),(1.121,.26,.26),(1.193,.132,.105),(1.31,.034,0),(1.442,0,0)]:
            rows.append([rim(t,inset,z,c) for t in angles])
        def skip(i,j):return j>=14 and (s<0 and (i<16 or i>=112) or s>0 and 48<=i<80)
        grid(rows,'Pulp',label,flip=True,omit=skip)
        face(add(rows[0][:-1],label),'Pulp',sm=False)
        perimeter=[v for i,v in enumerate(rows[-1][:-1]) if (16<=i<=112 if s<0 else not 48<i<80)]
        face(add(perimeter,label),'Pulp',flip=True,sm=False)
    return finish('Tray',['Pulp'])
