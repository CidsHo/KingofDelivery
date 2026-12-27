def cm(v):return Vector(v)*.01
def init():
 global vs,fs,ms,uvs,smooth
 vs=[];fs=[];ms=[];uvs=[];smooth=[]
def face(f,m,uv=None,sm=False):
 fs.append(f);ms.append(m);smooth.append(sm)
 if uv==None:
  a,c,d=[Vector(vs[i]) for i in f[:3]];n=(c-a).cross(d-a);k=max(range(3),key=lambda i:abs(n[i]))
  uv=[tuple(vs[i][j]/18+.5 for j in range(3) if j!=k) for i in f]
 uvs.append(uv)
def grid(rows,m,uv=None,sm=False,flip=False):
 start=len(vs);w=len(rows[0])
 for row in rows:vs.extend(row)
 for j in range(len(rows)-1):
  for i in range(w-1):
   if m=='Pulp' and j>=7 and ((s<0 and (i<4 or i>=28)) or (s>0 and 12<=i<20)):continue
   a=start+j*w+i;f=[a,a+1,a+w+1,a+w]
   u=[uv(x,y) for x,y in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]] if uv else None
   if flip:f.reverse();u=u[::-1] if u else None
   face(f,m if isinstance(m,str) else m[j],u,sm)
def finish(name,c=masters):
 me=b.data.meshes.new(name);me.from_pydata([cm(v) for v in vs],[],fs);me.update()
 keys=list(dict.fromkeys(ms))
 for k in keys:me.materials.append(M[k])
 u=me.uv_layers.new(name='UV0')
 for p,k,coords,s in zip(me.polygons,ms,uvs,smooth):
  p.material_index=keys.index(k);p.use_smooth=s
  for i,x in zip(p.loop_indices,coords):u.data[i].uv=x
 o=b.data.objects.new(name,me);c.objects.link(o)
 import bmesh
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.000001);bm.to_mesh(me);bm.free();me.update()
 return o
def tube(path,r,m,N=6,twist=0):
 rows=[];v=Vector((0,1,0))
 for i,a in enumerate(path):
  t=(Vector(path[min(i+1,len(path)-1)])-Vector(path[max(i-1,0)])).normalized()
  if abs(v.dot(t))>.99:v=Vector((1,0,0))
  w=t.cross(v).normalized();v=w.cross(t)
  def point(j):
   q=j*2*pi/N
   return Vector(a)+r*(1+twist*sin(3*q-i*1.65))*(cos(q)*v+sin(q)*w)
  rows.append([point(j) for j in range(N+1)])
 grid(rows,m,lambda i,j:(i/N,j/25),True)
def ring(x,y,z,r,th,m):
 tube([(x+r*cos(i*pi/16),y+r*sin(i*pi/16),z) for i in range(33)],th,m,6)
def disk(x,y,z,r,m,up=True,N=32):
 a=len(vs);vs.extend([(x+r*cos(i*2*pi/N),y+r*sin(i*2*pi/N),z) for i in range(N)])
 f=list(range(a,a+N));face(f if up else f[::-1],m,[(.5+(vs[i][0]-x)/(2*r),.5+(vs[i][1]-y)/(2*r)) for i in (f if up else f[::-1])])
prefix='SM_KOD_CDL_'
init()
# gussets and front panels share the corner lines
zs=[0,.35,1.4,3,5,7,11,16,20,23,25,26.5,27.8,28]
def width(z):return 13.5-.22*max(0,1-z/3)
def depth(z):return 8-.24*max(0,1-z/3)-1.85*(z/28)**4
def panel(s,u,z):
 return ((2*u-1)*width(z),s*(depth(z)+sin(pi*u)*(.06*sin(18*u+z*.43)+.09*sin(z*.32)+.07*s)*sin(pi*z/28)),z)
for s in [-1,1]:
 grid([[panel(s,i/16,z) for i in range(17)] for z in zs],'Bag',lambda i,j:(i/16 if s<0 else 1-i/16,zs[j]/28),True,s>0)
 grid([[(x,y-.035*s,z) for x,y,z in [panel(s,i/16,z) for i in range(17)]] for z in zs],'Kraft',lambda i,j:(i/16,zs[j]/28),True,s<0)
 grid([[(s*(width(z)-d*(1-abs(u))),depth(z)*u,z) for u in [-1,-.96,-.53,-.05,0,.05,.53,.96,1]] for z,d in [(z,.05+min(z/6,1)*(.45+3.35*(z/28)**3)) for z in zs]],'Kraft',flip=s<0)
 for h in [-1,1]:
  grid([[(s*(width(z)-.01+.05*u),h*depth(z)*u,z) for u in [0,1]] for z in [0,.4]],'Kraft',flip=s*h<0)
  tube([(s*(width(6*t)-(.05+t*.45)*(t)+.025),h*depth(6*t)*(1-t),.05+6*t) for t in [i/4 for i in range(5)]],.045,'Kraft',6)
 tube([panel(s,i/8,27.98) for i in range(9)],.075,'Kraft')
 tube([(s*(13.5-3.85*(1-abs(i/4))),6.15*i/4,27.98) for i in range(-4,5)],.07,'Kraft')
 grid([[(x,s*depth(z)-s*.085,z) for x in [-13.45,13.45]] for z in [25.4,26.5,27.8,27.99]],'Kraft',flip=s<0)
 tube([panel(s,i/8,1.4) for i in range(9)],.035,'Kraft',6)
 for x in [-5.8,5.8]:
  y=panel(s,(x/13.5+1)/2,25)[1]+s*.06
  tube([(x+.415*cos(i*pi/6),y,25+.415*sin(i*pi/6)) for i in range(13)],.065,'Cord',4)
  a=len(vs);vs.extend([(x+.42*cos(i*pi/16),y,25+.42*sin(i*pi/16)) for i in range(32)])
  face(list(range(a,a+32))[::(-s)],'Hole')
 path=[(-5.8,s*6.74,25),(-5.8,s*7.63,25.08),(-5.8,s*7.83,25.46)]
 path+=[(-5.8*cos(t),s*(7.83-4.6*sin(t)**2),25.46+13.265*sin(t)) for t in [pi*i/24 for i in range(1,25)]]
 path.extend([(5.8,s*7.6,25.08),(5.8,s*6.74,25)])
 tube(path,.235,'Cord',7,.045)
grid([[(x,y,0) for x in [-13.28,13.28]] for y in [-7.76,7.76]],'Kraft',flip=True)
bag=finish(prefix+'Bag_Lite_v02')
init()
def surface(i,z):
 u=(6.05-3.5+i*7/16)/27+.5
 t=z+12.3
 for l,h in zip(zs,zs[1:]):
  if l<=t<=h:return (panel(-1,u,l)[1]*(h-t)+panel(-1,u,h)[1]*(t-l))/(h-l)
offset=surface(8,0)-.23
grid([[(-3.5+i*7/16,surface(i,z)-offset-.055-.175*(1-z/11)**3,z) for i in range(0,17,4)] for z in (0,2,4,6,8,10,11)],'Ticket',lambda i,j:(i/4,min(2*j,11)/11),True)
ticket=finish(prefix+'Ticket_Lite_v02')
mod=ticket.modifiers.new('Thermal paper','SOLIDIFY');mod.thickness=.00009
init()
profile=[(3,0),(3.17,.07),(3.22,.24),(3.22,.46),(3.29,.55),(4.53,15.37),(4.72,15.48),(4.75,15.72),(4.68,15.84),(4.61,15.89)]
def lathe(prof,m):
 grid([[(-r*sin(i*pi/16),r*cos(i*pi/16),z) for i in range(33)] for r,z in prof],m,lambda i,j:(i/32,prof[j][1]/16),True,False)
lathe(profile,['Tea']*4+['Dew']+['Tea']*4);disk(0,0,0,3,'Edge',False)
ring(0,0,.32,3.2,.045,'Edge');ring(0,0,15.53,4.66,.086,'Edge')
ring(0,0,15.89,4.61,.105,'Edge');disk(0,0,15.93,4.62,'Film')
cup=finish(prefix+'Cup_Lite_v02')
init()
for s in [-1,1]:
 rows=[]
 for rad,z in [(3.34,.55),(3.51,.63),(3.6,.83),(3.99,5.47),(4.09,5.77),(4.29,5.93),(4.49,6),(-.36,6),(-.13,5.95),(0,5.8),(-.24,5.45),(-1,.2),(-1.28,0)]:
  row=[]
  for i in range(33):
   t=pi*i/16;a=cos(t);d=sin(t)
   if rad>0:r=rad
   else:
    m=6+rad
    r=m/max(abs(a),abs(d))
    k=m-1.52
    if min(abs(a),abs(d))*r>k and a*s>=0:
     h=k*(abs(a)+abs(d));r=h+sqrt(max(0,h*h-2*k*k+1.52**2))
    if a*s<0 and z>=5.45:r=min(6/abs(a),m/max(abs(d),.0001))
   if rad<=0 and a*s<0:
    row.append((s*(6-6*abs(a)/max(abs(a),abs(d))),m*d/max(abs(a),abs(d)),z))
   else:row.append((s*6+r*a,r*d,z))
  rows.append(row)
 grid(rows,'Pulp',sm=True,flip=True)
 disk(s*6,0,.55,3.34,'Pulp')
 a=len(vs);vs.extend(rows[-1][:-1]);face(list(range(a,a+32))[::-1],'Pulp')
tray=finish(prefix+'Tray_Lite_v02')
