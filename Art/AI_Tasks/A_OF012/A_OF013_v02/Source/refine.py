"""OF_013 close-range edition. Run against the v01 master. Modelling units cm."""
import bpy as b, math,random,os
from math import sin,cos,pi,sqrt,exp
from mathutils import Vector as V, Matrix as Mat
from pathlib import Path
R=Path(__file__).resolve().parents[1]
O=b.data.objects; S=b.context.scene; M=b.data.materials
b.context.preferences.filepaths.save_version=0
rng=random.Random(8821);rnd=rng.uniform
tau=2*pi
def group(name):
 c=b.data.collections.new('A13.2 | '+name);S.collection.children.link(c);return c
def delete(o):O.remove(o,do_unlink=True)
def material(n,col,metal=0,rough=.43,emit=0,coat=0):
 m=M.new('A13.2 '+n);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 m.diffuse_color=(*col,1);p.inputs[0].default_value=m.diffuse_color
 for k,v in [('Metallic',metal),('Roughness',rough),('Coat Weight',coat),('Coat Roughness',.11),('Emission Strength',emit),('Emission Color',m.diffuse_color)]:p.inputs[k].default_value=v
 return m.name
def grain(n,scale,lo,hi,bump=0,detail=3):
 m=M[n];t=m.node_tree;nodes=t.nodes;p=nodes['Principled BSDF'];link=t.links.new
 def node(k,x,y):
  a=nodes.new('ShaderNode'+k);a.location=x,y;return a
 tc=node('TexCoord',-1100,40);v=node('VectorMath',-900,40);v.operation='MULTIPLY';v.inputs[1].default_value=scale
 h=node('TexNoise',-670,40);h.inputs['Scale'].default_value=1;h.inputs['Detail'].default_value=detail;h.inputs['Roughness'].default_value=.64
 ramp=node('ValToRGB',-390,40)
 for i,val in enumerate([lo,hi]):
  e=ramp.color_ramp.elements[i];e.position=[.25,.76][i];e.color=(*(c*val for c in m.diffuse_color[:3]),1)
 for x,y in [(tc.outputs['Object'],v.inputs[0]),(v.outputs[0],h.inputs[0]),(h.outputs[0],ramp.inputs[0]),(ramp.outputs[0],p.inputs[0])]:link(x,y)
 if bump:
  u=node('Bump',-325,-250);u.inputs['Strength'].default_value=.34;u.inputs['Distance'].default_value=bump*.001;link(h.outputs[0],u.inputs['Height']);link(u.outputs[0],p.inputs['Normal'])
def blank():return [[],[],[],[]]
def make(n,vs,fs,m,src=None,smooth=True,flat=()):
 global batch
 if batch!=None:
  verts,faces,mats,flags=batch;off=len(verts);verts.extend(vs);faces.extend(tuple(off+i for i in f) for f in fs);mats.extend([m]*len(fs));flags.extend(smooth and i not in flat for i in range(len(fs)));return
 ob=src
 me=b.data.meshes.new(n);me.from_pydata([V(co)*.01 for co in vs],[],fs);me.update()
 if not ob:ob=O.new(n,me);C.objects.link(ob);ob.parent=parent
 else:ob.modifiers.clear();ob.data=me
 ob.location=V(origin)*.01;ob.rotation_euler=(0,0,0);ob.scale=(1,1,1)
 if tag:ob['kit']=tag
 if m:
  me.materials.append(M[m])
  for i,p in enumerate(me.polygons):p.use_smooth=smooth and i not in flat
 return ob
def start(): 
 global batch
 batch=blank()
def end(name):
 global batch
 vs,fs,ms,flags=batch;batch=None
 ob=make(name,vs,fs,None);me=ob.data
 slots=list(dict.fromkeys(ms))
 for m in slots:me.materials.append(M[m])
 for p,m,k in zip(me.polygons,ms,flags):p.material_index=slots.index(m);p.use_smooth=k
 return ob
batch=None;parent=None;origin=(0,0,0);tag=''
def rot(t):return (cos(t),sin(t))
def ring(w,d,r,q=8):
 r=min(w*.4999,d*.4999,r)
 return [(a*(w/2-r)+r*cos(t),c*(d/2-r)+r*sin(t)) for k,(a,c) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]) for t in [(k+j/q)*pi/2 for j in range(q+1)]]
def skin(n,rows,m,cap=True,loop=False,src=None,flip=False):
 N=len(rows[0]);h=len(rows);f=[]
 for j in range(h if loop else h-1):
  for i in range(N):
   u=j*N;v=((j+1)%h)*N;l=(i+1)%N
   f.append((u+i,u+l,v+l,v+i))
 if cap:f.extend([tuple(reversed(range(N))),tuple(range((h-1)*N,h*N))])
 if flip:f=[p[::-1] for p in f]
 return make(n,[t for row in rows for t in row],f,m,src,True,(len(f)-2,len(f)-1) if cap else ())
def axes(p,u,v,z,axis):
 x,y,h=p
 return (x+u,y+v,h+z) if axis==2 else ((x+u,y-z,h+v) if axis==1 else (x+z,y+u,h+v))
def loft(n,p,sections,m,ax=2,q=8,src=None):
 return skin(n,[[axes(p,u+(a[0] if a else 0),v+(a[1] if len(a)>1 else 0),z,ax) for u,v in ring(w,d,r,q)] for z,w,d,r,*a in sections],m,src=src)
def block(n,p,dim,r,m,be=.055,ax=2,q=5,src=None):
 w,d,h=dim;be=min(be,h*.45,r*.86)
 rows=[(s*(h/2-be+be*sin(t)),w-2*be*(1-cos(t)),d-2*be*(1-cos(t)),r-be*(1-cos(t))) for s in (-1,1) for t in ([pi/2,pi/4,0] if s<0 else [0,pi/4,pi/2])]
 return loft(n,p,rows,m,ax,q,src)
def disk(n,p,r,h,m,ax=2,N=32):
 return skin(n,[[axes(p,r*cos(t*tau/N),r*sin(t*tau/N),s*h/2,ax) for t in range(N)] for s in [-1,1]],m)
def tube(pts,r,m,sides=7,loop=False,n='Trim'):
 pts=list(map(V,pts));rows=[];up=None
 for i,p in enumerate(pts):
  d=(pts[(i+1)%len(pts) if loop else min(i+1,len(pts)-1)]-pts[i-1 if loop else max(0,i-1)]).normalized()
  if up==None:up=V((0,0,1)) if abs(d.z)<.91 else V((0,1,0))
  a=d.cross(up).normalized();up=a.cross(d).normalized()
  rows.append([p+r*(cos(t*tau/sides)*up+sin(t*tau/sides)*a) for t in range(sides)])
 return skin(n,rows,m,not loop,loop)
def circle(p,r,wire,m,ax=2,N=36,sides=7):
 return tube([axes(p,r*cos(i*tau/N),r*sin(i*tau/N),0,ax) for i in range(N)],wire,m,sides,True)
def trim(p,w,d,r,wire,m,ax=2,q=9):
 return tube([axes(p,x,y,0,ax) for x,y in ring(w,d,r,q)],wire,m,6,True)
def arc(p,r,a,z,m,wire,ax=2):
 tube([axes(p,r*cos(a+(z-a)*i/18),r*sin(a+(z-a)*i/18),0,ax) for i in range(19)],wire,m,6)
def digits(txt,p,size,m,ax=1):
 for j,k in enumerate(txt):
  for seg in ['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg'][int(k)]:
   x,y,u,v=dict(a=(-.27,.5,.27,.5),b=(.3,.47,.3,.03),c=(.3,-.03,.3,-.47),d=(-.27,-.5,.27,-.5),e=(-.3,-.03,-.3,-.47),f=(-.3,.03,-.3,.47),g=(-.27,0,.27,0))[seg]
   tube([axes(p,(a+.91*(j-(len(txt)-1)/2))*size,c*size,0,ax) for a,c in [(x,y),(u,v)]],size*.045,m,5)
gold=material('Honey PVD',(.56,.325,.128),.88,.25)
alloy=material('Pearl titanium',(.41,.37,.29),.78,.32)
ink=material('Ceramic black',(.009,.017,.022),.36,.23,0,.48)
teal=material('Spruce enamel',(.018,.067,.064),.52,.25,0,.25)
rubber='Soft rubber';st='Satin alloy';glint=material('Cold glint',(.58,.9,1),.12,.1,1.35)
optic=material('Sapphire glass',(.007,.039,.097),.68,.11,0,.85)
milk=material('Silk print',(.76,.68,.48),.22,.34,.12)
for name in (alloy,gold,st,'Brushed champagne bronze'):grain(name,(7,7,690),.73,1.24,.042,2)
for name in ('Caramel oak','white_oak_veneer'):grain(name,(89,64,2.55),.40,1.26,.26,4)
walnut=material('Oiled elm',(.225,.084,.032),.04,.38,0,.12);grain(walnut,(5,65,107),.42,1.45,.16)
# Retain original gate marks, replace the massing by swept and rolled shells.
C=group('01 Torch readers and brushed chassis')
for i,x in enumerate((468,614.5,785.5,932)):
 signal='A13 | State '+str(i)
 def old(k,j=0,num=1):
  idx=i*num+j
  return O[k+('.%03d'%idx if idx else '')]
 origin=(x,780,0);tag='Pedestal'+str(i)
 for j,(z,w,d,h,r,m) in enumerate([(6.7,23.4,122.3,13.4,6,rubber),(48.1,21.4,121.1,73,5.6,alloy),(85.7,23.6,125,3.5,6.35,gold),(90.5,23.1,123.5,6.4,6,teal),(95.42,21.4,125,4.26,5.7,ink)]):
  block('Turnstile',(0,0,z),(w,d,h),r,m,min(1.45,h*.24),2,10,old('Turnstile',j,5))
 for j in range(2):
  o=old('Swing pivot',j,2)
  disk('Spindle',((j*2-1)*10.4,0,46.6),3.3,72,gold,2,56).name='Sleeve replacement'
  u=O['Sleeve replacement'];u.name=o.name+' temp';n=o.name;delete(o);u.name=n
  y=63.2*(j*2-1)
  block('Indicator',(0,y,77.8),(13.3,11.4,1.3),2.3,ink,.27,1,8,old('Indicator',j,2))
 start()
 for z,w,d in [(3.7,23.4,122.3),(12.7,23.3,122.1),(83,21.43,121.12),(87.6,22.9,123.3),(92.86,22.9,123.3)]:
  trim((0,0,z),w,d,5.94,.115,gold if z!=83 else rubber,q=6)
 for s in (-1,1):
  for j in range(11):
   dy=20+j*2.9
   tube([(s*10.7,dy,20),(s*10.7,dy+.8,39)],.128,rubber,5)
  for dy in [-49,49]:
   for z in [18.5,79.5]:disk('lock',(s*10.73,dy,z),.6,.07,rubber,0,12);disk('lock',(s*10.78,dy,z),.37,.06,st,0,8)
  for dy in [-17,17]:tube([(s*10.7,dy,13),(s*10.7,dy,83)],.105,rubber,5)
  for z in [19,37,63,81]:circle((s*10.4,0,z),3.21,.085,rubber,2,28,5)
  block('fascia',(0,s*60.43,43),(9.8,54,1.1),2.8,teal,.28,1,5)
  for dx in range(-3,4):tube([(dx,s*61.0,20),(dx,s*61.0,48.2-abs(dx)*.8)],.14,alloy,6)
  trim((0,s*63.83,77.8),12.65,10.74,2.1,.105,gold,1,5)
  for side in (-1,1):
   tube([(side*10.54,6*s,96.85),(side*10.54,56*s,96.85)],.125,signal,6)
  for j in range(4):tube([(-2.1,s*60.99,52+j*.91),(2.1,s*60.99,52+j*.91)],.17,rubber,5)
 end('Ribbed side doors and sensors')
 tag='Reader'+str(i)
 for n in ['Sensor','Lens','Scan line','Reader bezel','Reader led']:delete(old(n))
 loft('Drawn stem',(0,0,0),[(97.35,12.7,10,3.8),(98.1,12.7,10,3.8),(98.6,11.9,9.5,3.6),(99.2,10.4,8.9,3.2),(101,8.1,7.6,3.4),(105,6.85,6.34,2.96,0,.51),(118,6.35,5.5,2.6,0,1.72),(123,6.5,5.95,2.6,0,1.84),(126,8.8,6.9,3.2,0,1.37),(128.8,11,7.8,3.4,0,1.25)],alloy,q=10)
 loft('Face reader',(0,0,138.6),[(-4.7,9.5,17,3.3),(-4.4,11.8,19.8,3.8),(-3.53,13.3,21,4),(-2.1,14.5,22.75,4.2),(-.8,14.9,23.4,4.4),(2.62,14.9,23.4,4.4),(3.36,14.75,23.25,4.28),(4.3,14.3,22.95,4.2),(4.6,13.92,22.62,4.05)],teal,1,12,old('Face reader'))
 block('Black mask',(0,-4.62,138.6),(13.3,21.85,.95),3.94,ink,.32,1,12,old('Black mask'))
 block('Visor',(0,-4.2,149.43),(15.2,6.4,1.22),2.87,alloy,.45,2,12,old('Visor'))
 start()
 trim((0,-4.59,138.6),13.87,22.57,4,.145,gold,1)
 trim((0,.63,138.6),14.93,23.4,4.44,.091,rubber,1)
 trim((0,0,98.25),12.38,9.75,3.66,.18,gold)
 for dx in [-1,1]:
  disk('Pivot cap',(dx*7.41,-1,132.6),1,.23,gold,0)
  disk('Security',(dx*7.54,-1,132.6),.54,.08,rubber,0,6)
  for j in range(6):tube([(7.45*dx,-2,136+j*.86),(7.45*dx,-.02,136+j*.86)],.16,rubber,6)
 for j in [-1,0,1]:
  tube([(j*.93,-4.59,100.9),(j*.93,-3.05,105.2),(j*.93,-1.04,121),(j*.93,-1.3,124.6)],.102,gold,8)
 for j in range(6):tube([(-2.72,4.68,134.7+j*.8),(2.72,4.68,134.7+j*.8)],.137,rubber,6)
 end('Thermal slots and shoulder')
 start()
 for j,(r,y,ma) in enumerate([(2.38,-5.16,rubber),(2.17,-5.3,alloy),(1.99,-5.44,ink),(1.60,-5.58,optic),(1.07,-5.72,ink),(.66,-5.86,optic)]):
  disk('Lens',(0,y,143.37),r,.175,ma,1,48)
 for r,y,ma in [(2.2,-5.41,gold),(1.63,-5.65,teal),(.94,-5.82,optic)]:circle((0,y,143.37),r,.069,ma,1)
 arc((0,-5.77,143.37),1.32,1.6,2.75,glint,.058,1)
 disk('reflection',(-.29,-5.968,143.64),.145,.04,glint,1,18)
 for dx in (-4.17,4.17):
  disk('IR',(dx,-5.11,143.37),.53,.22,alloy,1)
  disk('IR',(dx,-5.24,143.37),.42,.09,optic,1)
  disk('IR',(dx-.1,-5.32,143.46),.105,.07,signal,1,12)
 for dx in range(-4,5):disk('Speaker',(dx*.52,-5.13,147.49),.134,.1,rubber,1,12)
 # registration brackets around contactless portrait icon
 for dx in (-1,1):
  for dz in (-1,1):
   tube([(dx*1.74,-5.14,136.69+dz*2.05),(dx*3.05,-5.14,136.69+dz*2.05),(dx*3.05,-5.14,136.69+dz*1.13)],.07,signal,6)
 circle((0,-5.16,137.29),.72,.072,milk,1,24)
 arc((0,-5.16,134.91),1.55,.34,pi-.34,milk,.072,1)
 for dx in [-1,1]:
  tube([(dx*1.58,-5.15,132.3),(dx*4.74,-5.15,132.3)],.125,signal,7)
 for d in [-1,0,1]:disk('Light',(d*.61,-5.15,132.3),.115,.085,signal,1,12)
 digits('0'+str(i+1),(0,-5.16,130.19),1.31,milk)
 end('Registration optics')
 for j,y in enumerate((-33.8,33.8)):
  tag='Pad'+str(i)
  block('NFC inset',(0,y,97.83),(13.4,23.5,1.46),4.9,ink,.53,2,8,old('NFC inset',j,2))
  delete(old('Reader',j,2))
  for t in [0,1]:delete(old('Pad border',2*j+t,4))
  start();trim((0,y,98.54),12.27,22.39,4.45,.094,gold)
  disk('Well',(0,y,98.57),5,.12,teal,2,56)
  circle((0,y,98.67),4.68,.195,signal,2,64)
  for t in [1.3,2.17,3.04,3.91]:arc((-2.51,y,98.67),t,-.7,.7,milk,.125)
  for s in (-1,1):
   for t in [-1,0,1]:tube([(t*1.3,y+6*s,98.62),(t*1.3,y+(8.8-abs(t))*s,98.62)],.107,alloy,6)
  end('Reader')

C=group('02 Folded panes')
# screen-printed contour waves and machined clamping shoes
for parent in [o for o in S.objects if o.name.startswith('Hinge ')]:
 suffix=parent.name[6:];s=parent['side'];L=74.1 if 'Centre' in suffix else 61.85
 origin=(0,0,0);tag='Arm'+('Wide' if L>65 else 'Std')
 for o in list(parent.children):
  if o.name.startswith(('Etch','Decal','Clamp')):delete(o)
 start()
 for z in (28,72):
  block('Clamp',(s*4.4,-2.55,z),(5.8,9.2,1.31),1.65,alloy,.25,1,6)
  for dz in (-2.54,2.54):
   disk('Cap',(s*4.4,-3.234,z+dz),1.02,.038,gold,1,24)
   disk('Hex',(s*4.4,-3.259,z+dz),.43,.012,ink,1,6)
 end('Clamp '+suffix)
 start()
 for j in range(5):
  pts=[]
  for k in range(42):
   t=k/41;u=8+(L-10)*t
   pts.append((s*u,-3.105,69.9+j*1.69+1.74*sin(6.8*t+j*.26+.77*s)+.54*sin(t*11+j*.39)))
  rows=[]
  for k,(x,y,z) in enumerate(pts):
   a=(.76 if j==2 else .34)*(.84+.156*cos(j+5*k/41))
   rows.append([(x,y+dy,z+dz) for dy,dz in [(-.026,-a),(.026,-a),(.026,a),(-.026,a)]])
  skin('Silk',rows,[gold,teal,teal,gold,teal][j],flip=s<0)
 for j in range(19):
  t=j/18;u=9+(L-13)*t
  disk('Etch',(s*u,-3.08,65.2+.93*sin(7*t)),.21+.63*(sin(pi*t)**2),.049,teal,1,10)
 end('Etch '+suffix)
parent=None
# Cushions follow a rounded box surface sampled in warped superelliptic coordinates.
C=group('03 Upholstery')
leather=material('Saddle hide',(.285,.088,.037),.03,.50,0,.11)
linen=material('Natural flax',(.54,.454,.321),0,.78)
pipe=material('Russet welt',(.142,.037,.013),0,.48)
olive=material('Juniper basketweave',(.036,.124,.102),0,.84)
clay=material('Burnt saffron',(.527,.196,.052),0,.8)
for m in [linen,leather,olive,clay]:
 grain(m,(226,187,207) if m==leather else (315,271,304),.6 if m!=leather else .75,1.28,.94 if m!=leather else .45,2)
 M[m].node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.09 if m==leather else .25
def sp(u,p):return math.copysign(abs(u)**p,u)
def pillow(n,pos,W,D,H,m,angle=0,tilt=0,yaw=0,soft=False,seed=0,back=False):
 a,bx,c=W/2,D/2,H/2
 rotm=Mat.Rotation(yaw,3,'Z')@Mat.Rotation(tilt,3,'Y')@Mat.Rotation(angle,3,'X')
 def pt(t,v,offset=0):
  f=sp(cos(v),.49 if soft else .285)
  x,y=sp(cos(t),.33 if soft else .24)*f,sp(sin(t),.33 if soft else .24)*f
  z=sp(sin(v),.81 if soft else .57)
  edge=max(abs(x),abs(y))
  if soft:
   z*=1+.064*sin(5*x+seed)*sin(4*y+.9)+.104*cos(14*x+3*y+seed)*edge**4+.091*sin(17*y-4*x)*edge**6
   x*=1-.12*(1-y*y)**2;y*=1-.115*(1-x*x)**2
   z+=.05*sin(7*y+x)+.092*sin(6*x-.6)*y
  else:
   z*=1+.025*cos(4*x+seed)*sin(y*6+1)-.053*exp(-4*(x*x+y*y))
   z+=.039*edge**5*sin(x*23+y*18+seed)*cos(3*x-7*y)*max(0,z)
   if z>0:
    if back:
     for k in (-.53,0,.53):
      dx=x-k+.009*sin(5*y+seed)
      z-=.16*exp(-((dx/.059)**2+(y/.65)**4))+.048*exp(-((dx/.16)**2+(y/.79)**4))
    else:z-=.10*exp(-((x*.94)**2+(y+.13)**2)*4.4)
  return V(pos)+rotm@V(((a+offset)*x,(bx+offset)*y,(c+offset)*z))
 # Densify flat sides and the centre to model leather pinch lines.
 k=.33 if soft else .24
 N=64 if not back else 96
 def ang(t):return math.atan2(sp(sin(t),1/k),sp(cos(t),1/k))
 ts=[ang(t*tau/N) for t in range(N)]
 lat=[-1.57,-1.52,-1.37,-1.16,-.88,-.59,-.29,-.09,0,.089,.23,.41,.57,.74,.91,1.07,1.21,1.35,1.45,1.52,1.555,1.568,1.5706,1.57079]
 if back:lat+=[1.5707962,1.570796325]
 ob=skin(n,[[pt(t,v) for t in ts] for v in lat],m)
 start()
 for h in ([0] if soft else [-.37,.46]):
  tube([pt(t,h,.057) for t in ts],.287 if soft else .205,linen if soft else (pipe if m==leather else walnut),6,True)
 if not soft:
  tube([pt(t,.54,.045) for t in ts],.062,milk if m==leather else gold,5,True)
 end('Hand welt')
 return ob
for i,(key,x,y,w,d) in enumerate([(1033,1032.7,576.1,163.5,87.8),(1218,1218,576.1,163.5,87.8),(200,200,1161.8,201.3,87),(1200,1200,1161.8,201.3,87)]):
 origin=(x,y,0);tag='Bench'+str(key)
 oldparts=[o for o in S.objects if o.get('kit')==tag]
 for o in oldparts:delete(o)
 block('Bench base',(0,0,5),(w-23,d-22,8.7),8,rubber,.51)
 block('Bent ply',(0,0,16.4),(w-10,d-9,18.8),7.7,walnut,1.25,q=9)
 block('Rolled rail',(0,0,27.55),(w-1.95,d-5.4,4.5),8.7,alloy,1.5,q=9)
 start()
 for z in [9,22.9]:trim((0,0,z),w-10,d-9,7.7,.17,gold)
 for dx in [-1,1]:
  for off in (12,14.2,16.4,18.6,20.8):tube([(dx*(w/2-off),-d/2+4.52,10.5),(dx*(w/2-off),-d/2+4.52,21.5)],.245,gold,6)
 end('Joinery')
 m=linen if i<2 else leather;cnt=2 if i<2 else 3
 for j in range(cnt):
  dx=(j+.5-cnt/2)*w/cnt
  pillow('Cushion',(dx,0,38.79),w/cnt-.58,d-.46,19.2,m,seed=3*j)
  pillow('Backrest',(dx,25.6,66.7),w/cnt-.7,45.4,18.65,m,angle=1.385,seed=j+2,back=True)
 tag=''
 # Loose items remain separate from the repeatable furniture.
 if i in [0,2,3]:
  s=[-1,1,-1,1][i]
  pillow('Loose cushion',(s*(w/2-27),1.4,63),45,42,19,olive if i!=2 else clay,1.21,s*.20,-s*.24,True,i+.3)
 if i==3:
  pillow('Lumbar', (34,-2.8,57.45),43,25,16,linen,1.18,-.089,-.18,True,4)
 if i in [1,3]:
  for j in range(2):
   start()
   block('Page',(0,0,0),(24,29,.82),.48,'Paper',.12,q=3)
   ma=[teal,clay][j]
   for s in (-1,1):block('Binding',(0,0,s*.447),(24.6,29.4,.09),.32,ma,.02,q=3)
   for t in range(8):arc((0,-3,.55),2.45+t*1.04,.4+t*.19,3.7+t*.19,linen,.106)
   for t in range(3):tube([(-9,11-t,.57),(-1-1.45*t,11-t,.57)],.15,milk,6)
   ob=end('Architecture quarterly');ob.location+=V((-w/2+27+2*j,-12+j*3,48.29+1*j))*.01;ob.rotation_euler=(.038,-.024,[-.26,.10][j])

C=group('04 Lift interior')
origin=(554,1738,0);tag='Cab'
for o in list(S.objects):
 if o.get('kit')=='Cab' and o.name.split('.')[0] in ['Rear rail','Car rail','Key','Handrail lug','Rail reveal','Cab mirror','Mirror edge','Panel','Diffuser']:delete(o)
# Split rear panel with champagne reveals and opal grazers.
for s in [-1,1]:
 block('Stile',(s*83,107.95,118),(46,230,1.75),1.6,walnut,.31,1)
 start()
 for j in range(12):
  dx=s*(63+3.71*j)
  tube([(dx,106.97,17),(dx,106.97,230)],.42,gold,7)
 for dx in [58.3,60.3]:
  tube([(s*dx,107,16),(s*dx,107,230)],.7,'A13 | Cab opal' if dx<60 else gold,8)
 end('Warm reveals')
 for j in range(3):
  block('Side panel',(s*108.53,-57+j*63,117),(62.38,216,.83),.95,alloy,.19,0)
  tube([(s*107.9,-26+j*63,14),(s*107.9,-26+j*63,228)],.182,gold,6)
block('Inset mirror',(0,108,165),(113,123,1.2),9,'M_A12_Chrome',.41,1,q=9)
trim((0,107.33,165),114,124,9.55,.68,gold,1)
block('Lower plate',(0,108,54),(114,82,1.83),2.8,teal,.37,1)
for j in [-1,1]:tube([(j*54,106.93,18),(j*54,106.93,92)],.26,gold)
for j in range(5):tube([(-48,107,23+j*1.55),(48,107,23+j*1.55)],.345,rubber)
for s in [-1,1]:
 path=[(s*108,-65,95),(s*104,-65,95)]+[(s*(104-4*cos(t)), -61-4*sin(t),95) for t in [pi/2-i*pi/16 for i in range(1,9)]]+[(s*100,87,95)]
 tube(path,1.85,gold,18)
 for y in [-54,50]:
  disk('Mount',(s*104.1,y,95),1.25,8,st,0);disk('Escutcheon',(s*107.9,y,95),2.85,.7,ink,0)
path=[(-100+10*(1-cos(t)),87+10*sin(t),95) for t in [j*pi/24 for j in range(13)]]+[(90+10*sin(t),87+10*cos(t),95) for t in [j*pi/24 for j in range(13)]]
tube(path,1.85,gold,18)
for dx in [-76,76]:
 disk('Lug',(dx,102.25,95),1.3,9.5,st,1);disk('Anchor',(dx,106.1,95),2.65,.9,ink,1)
block('Plate',(-105,-88,127),(22.5,103,2.3),3.4,ink,.37,0)
trim((-103.78,-88,127),21.1,101.6,3,.26,gold,0)
start()
for j in range(10):
 y=-93+10*(j%2);z=93+j//2*10
 disk('Switch',(-103.52,y,z),2.72,1.2,gold,0,28)
 disk('Inset',(-102.86,y,z),2.31,.3,teal,0,28)
 digits(str(j+1),(-102.69,y,z),1.95,glint if j==0 else milk,0)
 if not j:circle((-102.68,y,z),2.28,.16,glint,0,28)
for j in range(5):tube([(-103.8,-94,141+1.35*j),(-103.8,-82,141+1.35*j)],.28,alloy,6)
digits('01',(-103.78,-88,162),8,glint,0)
end('Button matrix')
block('Light coffer',(0,0,234.9),(206,207,2.05),13.5,teal,.6,q=9)
for w,m in [(188,'A13 | Cab opal'),(179,gold),(134,gold),(127,'A13 | Cab opal')]:
 trim((0,0,233.78),w,w,13,1.28 if m!=gold else .56,m,2,12)
for j in range(13):
 block('Inlay',(-54+j*9,0,233.7),(4,111,1.1),1.99,walnut,.34,q=4)
for j in (-1,1):
 trim((0,1,.34),192+3*j,194+3*j,5,.093,gold)
grain('A13 | Cab deck',(8,8,8),.67,1.27,.21)
for ob in list(O):
 if ob.get('kit','')=='LiftLeaf':
  # Preserve the original guide spacing and door gap.
  ob.modifiers[0].segments=6;ob.modifiers[0].width=.0034
 if ob.get('kit','').startswith('Liner'):
  ob.modifiers[0].segments=6;ob.modifiers[0].width=.004
tag='';C=group('05 Lobby accents')
origin=(700,1595,0)

for dx in [-280,280,-257,257,-74,74]:
 tube([(dx,.85,16),(dx,.85,226)],.26,gold,8)
for dx in [-282,282,-255,255]:
 tube([(dx,.85,16),(dx,.85,226)],.12,gold,6)
for dx in [-146,146]:
 for t in [-1,1]:
  tube([(dx+t*84,0,10),(dx+t*84,0,227)],.36,alloy,8)
 
# route-preserving independent panels
for s,x in [(-1,408.6),(1,991.4)]:
 origin=(x,1145,0);start()
 for j in range(14):
  y=-143+21.8*j
  tube([(-s*.056,y,26),(-s*.056,y,482)],.234,walnut,6)
 for j in [1,2]:tube([(-s*.1,-152,158*j),(-s*.1,152,158*j)],.182,gold,6)
 end('Oak panel inlays')
for ob in list(S.objects):
 if ob.name.startswith(('Oak grille','Acoustic batten','Oak slat','Fluted timber')):
  if not ob.get('kit') and rng.random()<.44:
   ob.data=ob.data.copy();ob.data.materials[0]=M[walnut] if rng.random()<.33 else M['Caramel oak']
# stone grain and object-specific natural shade
for m in ['Polished cream limestone','Silver beige travertine','Mottled green serpentine']:
 t=M[m].node_tree;p=t.nodes['Principled BSDF'];p.inputs['Roughness'].default_value=.31 if m!='Mottled green serpentine' else .26
 base=p.inputs[0].links[0].from_socket if p.inputs[0].links else None
 if base:
  v=t.nodes.new('ShaderNodeObjectInfo');v.location=(-730,-750)
  a=t.nodes.new('ShaderNodeMapRange');a.location=(-550,-750);a.inputs[3].default_value=.77;a.inputs[4].default_value=1.05
  u=t.nodes.new('ShaderNodeMixRGB');u.blend_type='MULTIPLY';u.inputs[0].default_value=.87;u.location=(-295,-610)
  for src,dst in [(v.outputs['Random'],a.inputs[0]),(a.outputs[0],u.inputs[2]),(base,u.inputs[1]),(u.outputs[0],p.inputs[0])]:t.links.new(src,dst)
# East and west gardens. Spawn unequal stems, curling margins and a folded centre vein.
C=group('06 Indoor garden')
leaves=[material('Lance '+str(i),c,0,.38,0,.11) for i,c in enumerate([(.014,.079,.035),(.035,.128,.046),(.097,.205,.062),(.19,.296,.077),(.044,.14,.086)])]
rib=material('Leaf rib',(.201,.294,.092),0,.53)
for l in leaves:grain(l,(19,19,24),.52,1.39,.3,3)
for o in list(S.objects):
 if o.name.split('.')[0]=='Leaf':delete(o)
def fern(startpt,az,height,reach,width,dip,k,small=False):
 p=V(startpt);up=V((0,0,1));a=V((cos(az),sin(az),0));d=up.cross(a)
 roll=rnd(-1.3,1.4);twist=rnd(-.66,.66);freq=rnd(1.2,3.1)
 def stem(t):return p+a*reach*t**1.47+d*(.12*reach*sin(t*pi)*roll)+up*(height*t-dip*t**3)
 N=10 if small else 19
 t0=.12 if small else rnd(.15,.48)
 tube([stem(t0*i/5) for i in range(6)],.16 if small else .37,leaves[1],5)
 vs=[];fs=[];vein=[]
 for j in range(N+1):
  u=j/N;t=t0+(1-t0)*u;v=stem(t)
  f=sin(.004+u*(pi-.008))**.70*(1.16-.39*u);ww=width*f
  til=twist+roll*u;tan=(stem(t+.001)-stem(t-.001)).normalized()
  right=d*cos(til)+tan.cross(d)*sin(til);normal=tan.cross(right).normalized()
  vein.append(v+normal*.035)
  for jx,x in enumerate((-1,-.55,0,.55,1)):
   edge=x*x*sin(u*freq*6.28+2*x)*.105
   vs.append(v+right*ww*x*(1+edge)+normal*ww*(.29*abs(x)+edge+.17*x*sin(u*5))-tan*x*x*ww*.24)
   l=len(vs)-1
   if j and jx:fs.append((l-6,l-1,l,l-5))
 make('Leaf',vs,fs,leaves[k])
 if not small:tube(vein[:-2],.087,rib,5)
for i,pot in enumerate([o for o in O if o.name.split('.')[0] in ['Soil','Potting mix']]):
 big=pot.name.startswith('Potting')
 origin=pot.location*100;start()
 for j in range([25,31,17,24,29,25,20,23][i] if not big else 39):
  az=j*2.4+rnd(-.25,.25);r=rnd(12,49) if big else rnd(1,12);scale=rnd(.57,1.21) if not big else .38
  h=rnd(75,136)*scale;reach=(rnd(17,62) if j%3 else rnd(8,28))*scale
  if not big and 880<origin.y<970 and sin(az)>.4:reach=min(reach,27)
  fern((cos(az)*r,sin(az)*r,-.02),az,h,reach,rnd(5.3,10.9)*scale,rnd(.4,.93)*reach,rng.randrange(5),big)
 end('Garden rosette '+str(i))
 start()
 for j in range(29 if big else 14):
  t=j*2.4;r=rnd(.1,.92)*pot.dimensions.x*50
  disk('Stone',(cos(t)*r,sin(t)*r,.05),rnd(.7,1.7),rnd(.46,1.12),rng.choice([alloy,'Earth','Slate']),2,9)
 end('Pebbles')
# Loosen faceted canopy silhouettes, retaining their extant branching.
for o in list(S.objects):
 if o.name.split('.')[0]!='Leaf cloud':continue
 origin=(0,0,0);start()
 for v in o.data.vertices:
  root=o.matrix_world@v.co*100
  a=rnd(0,tau);d=V((cos(a),sin(a),rnd(-.59,.72)));normal=V((-sin(a),cos(a),rnd(-.68,.68)))
  w=rnd(1.55,3.8);h=rnd(7,17);pts=[root,root+d*h*.53-normal*w,root+d*h*.46+V((0,0,1.19)),root+d*h*.53+normal*w,root+d*h+V((0,0,-2))]
  make('Tip',pts,[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],rng.choice(leaves[:4]))
 end('Leaf tips')
 sub=o.modifiers.new('Foliage silhouette','SUBSURF');sub.levels=1;sub.render_levels=1
 for poly in o.data.polygons:poly.use_smooth=True
# Reception. A wheel-thrown asymmetric vase, asymmetric stems and desk objects.
C=group('07 Front desk')
origin=(427,392.3,101.6)
for o in list(S.objects):
 if o.name.split('.')[0]=='Ceramic':delete(o)
ceramic=material('Celadon glaze',(.31,.475,.365),.061,.24,0,.57);grain(ceramic,(54,54,14),.66,1.29,.34)
sections=[(0,6.85),(.39,7.14),(1.6,7.95),(5,9.36),(9,10.25),(13,10.45),(16,10.25),(19,9.52),(22,8.31),(24,6.7),(25,5.6),(26.5,5.01),(29,4.89),(30.6,5.11),(31,5.28),(31.35,5.28),(31.55,5.01),(31.43,4.69),(30.8,4.5),(26,4.42),(23,5.55),(14,8.86),(2,6.19)]
N=120
skin('Thrown vase',[[(cos(t)*r*(1+.016*cos(30*t+z*.11))+.30*sin(z*.18),sin(t)*r*(1+.016*cos(30*t+z*.11)),z) for t in [j*tau/N for j in range(N)]] for z,r in sections],ceramic)
circle((-.2,0,31.31),5.29,.115,gold,2,68)
berry=material('Winter berries',(.42,.034,.009),.04,.28,0,.33)
start()
for j in range(5):
 t=.9+j*2.39;dr=V((cos(t),sin(t),0));side=V((-sin(t),cos(t),0));l=rnd(21,46);h=rnd(21,54)
 def branch(u):return V((0,0,28))+dr*(1.8+l*(u**1.5))+side*(4*sin(5*u)*u)+V((0,0,h*(u-.4*u**3)))
 tube([branch(i/15) for i in range(16)],.285,'Tree bark',7)
 for k in range(7):
  u=.39+.092*k;q=branch(u);tip=q+side*(1-2*(k%2))*rnd(4,12)+V((0,0,rnd(4,15)))
  tube([q,tip],.158,'Tree bark',5)
  for m in range(3):
   p=tip+(m-1)*side*.83+dr*rnd(-1,1)+V((0,0,rnd(-.57,.58)))
   skin('Berry',[[axes(p,.77*cos(a)*cos(t),.77*sin(a)*cos(t),.93*sin(t),2) for a in [k*tau/9 for k in range(9)]] for t in [-1.55,-.75,0,.75,1.55]],berry)
end('Berry spray')
origin=(457,368,101.62);start()
block('Reception tray',(0,0,.56),(32,17,1.12),3.9,teal,.39)
trim((0,0,1.12),30.9,15.9,3.69,.16,gold)
for j in range(4):
 block('Pass',(-6+j*.55,-.21+j*.31,1.26+.25*j),(9.28,5.92,.259),.55,linen,.078)
tube([(5,-5,1.79),(10,5.5,1.79)],.61,ink,10)
tube([(5,-5,1.79),(5.78,-3.34,1.79)],.63,gold,10)
ob=end('Visitor tray');ob.rotation_euler.z=-.17
# Contrast and outside light are separate from the independent house lights.
S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=-.15
S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=12;S.cycles.sample_clamp_indirect=5
c=O['Seat.002'];c.location=(11.18,9.23,1.53);c.rotation_euler=(V((12,11.63,.6))-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=26
exec((R/'Source/reverse.py').read_text())
b.data.orphans_purge(do_recursive=True)
S.camera=O['Entry'];S.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF013_v02.blend'),compress=True)

