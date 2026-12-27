"""Blender 4.3 study model. Run blender -b -t 2 --python-exit-code 1 -P build.py"""
import bpy as b, math, random, sys
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from campus_data import *
emit()
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=1
M={}
def color(st):
 return tuple((int(st[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
for k,v in dict(stone='ECE8DE',band='D8D2C3',ivory='FAF6ED',road='7B8586',warm='C2946C',pave='C9C9BD',glass='74939C',dark='364B55',mark='F4ECC8',accent='DF7245',jade='2D988D',tree='719685',lime='9FAB80',grass='ADBE9C',gold='DC9D44',shadow='495F65',steel='9CADB2',water='456A79').items():
 m=b.data.materials.new(k);m.diffuse_color=color(v);m.use_nodes=True
 nd=m.node_tree.nodes.get('Principled BSDF');nd.inputs['Base Color'].default_value=color(v);nd.inputs['Roughness'].default_value=.71
 M[k]=m
def group(name):
 global G
 G=b.data.collections.new(name);s.collection.children.link(G)
def init():
 global V,F,J
 V=[];F=[];J=[]
init()
def obj(name):
 global V,F,J
 if not V:return
 mesh=b.data.meshes.new(name);mesh.from_pydata(V,[],F);mesh.update()
 mats=list(dict.fromkeys(J))
 for st in mats:mesh.materials.append(M[st])
 for p,k in zip(mesh.polygons,J):p.material_index=mats.index(k)
 ob=b.data.objects.new(name,mesh);G.objects.link(ob);init()
 return ob
def box(x,y,z,w,d,h,c):
 i=len(V)
 V.extend((x+u*w/2,y+v*d/2,z+t*h) for t in (0,1) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)])
 for face in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:
  F.append(tuple(i+a for a in face));J.append(c)
def rect(x,y,u,v,z,h,c):box((x+u)/2,(y+v)/2,z,u-x,v-y,h,c)
def slab(left,bottom,right,top,z,h,holes,c):
 xs=sorted({left,right,*[a for a,y,u,v in holes],*[u for a,y,u,v in holes]})
 for x,u in zip(xs,xs[1:]):
  low=bottom
  for a,y,i,v in sorted(holes,key=lambda r:r[1]):
   if a<=x and i>=u:
    if y>low:rect(x,low,u,y,z,h,c)
    low=v
  if top>low:rect(x,low,u,top,z,h,c)
def frame(x,y,w,d,z,h,t,c):
 for side in [-1,1]:
  box(x+side*(w-t)/2,y,z,t,d,h,c)
  box(x,y+side*(d-t)/2,z,w-2*t,t,h,c)
group('00 · P01 / 320 × 240')
box(0,0,-1.7,320,240,1.48,'band')
box(0,0,-.22,320,240,.17,'pave')
box(0,0,-.05,212,120,.048,'stone')
obj('District · central square')
for o in [-1,1]:
 box(0,o*67,-.05,320,14,.041,'road')
 for y in [-97,0,97]:
  box(o*113,y,-.05,14,46 if y else 120,.041,'road')
 for i in range(-159,160,7):
  if 105<abs(i)<121 or abs(i)<5:continue
  box(i,o*67,-.009,3,.13,.008,'mark')
 for i in range(-119,120,7):
  if 58<abs(i)<78 or abs(i)<5:continue
  box(o*113,i,-.009,.13,3,.008,'mark')
 for j in range(-6,7):
  box(0,o*67+j,-.009,6,.43,.011,'ivory')
  box(o*113+j,0,-.009,.43,6,.011,'ivory')
obj('Road grid · four through streets')
# Group each bay for later exchange with a full room. South sites face north and east sites face west.
group('01 · S + E / 12 shops')
for j,(k,x,y,w,d,yaw) in enumerate(SHOPS):
 east=k[0]=='E';H=[5.8,8.6,4.2,5.4,8.1,4.5][j%6];col=['jade','warm','accent','shadow','gold','dark'][j%6]
 box(x,y,0,w,d,H,'stone' if k!='S03' else 'warm');box(x,y,H,w+.16,d+.16,.25,'band')
 frame(x,y,w,d,H+.25,.35,.17,'ivory');box(x+1,y-1,H+.25,w*.36,d*.25,.8,'steel')
 def facade(xLocal,z,width,h,t,st):
  if east:box(x-w*.5-t/2,y+xLocal,z,t,width,h,st)
  else:box(x+xLocal,y+d*.5+t/2,z,width,t,h,st)
 L=d if east else w
 facade(0,.12,L-.55,3,.16,'water');facade(0,3.12,L-.22,.66,.3,col);facade(0,2.94,L-.25,.18,1.45,col)
 for i in range(1,int(L/1.75)+1):facade(-L/2+i*1.75,.12,.09,2.82,.2,'ivory')
 if H>7:facade(0,5,L-1,2,.12,'glass')
 obj('Proxy · '+k+(' | SH_003' if k=='S03' else ''))
group('02 · Streetscape')
rng=random.Random(5)
for x,y,w,d in [(0,91,202,23),(-139,0,26,190),(0,-105,195,16),(148,0,15,190)]:
 box(x,y,-.05,w,d,.19,'grass')
for o in [-1,1]:
 for x in [-82,-50,-20,20,50,82]:
  box(x,o*56,.01,17,3,.32,'grass')
 for y in [-42,-20,20,42]:box(o*100,y,.01,3,13,.32,'grass')
obj('Planted margins and islands')
# Low-detail linked trees for scale.
b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
seed=b.context.object
for vert in seed.data.vertices:vert.co*=rng.uniform(.87,1.09)
me=seed.data;b.data.objects.remove(seed,do_unlink=True)
meshes=[]
for st in ['tree','lime','grass']:
 data=me.copy();data.materials.append(M[st]);meshes.append(data)
treepos=[]
for side in [-1,1]:
 treepos+=[(x,side*56) for x in [-88,-81,-75,-55,-48,-26,-19,19,26,48,55,75,81,88]]
 treepos+=[(side*100,y) for y in (-46,-40,-25,-19,19,25,40,46)]
 treepos+=[(x,side*77) for x in range(-101,104,10) if abs(x)>6 and abs(x+21)>3]
 treepos+=[(side*124,y) for y in range(-55,58,9) if abs(y)>6]
for j in range(115):
 treepos.append((rng.uniform(-91,91),rng.choice([-1,1])*rng.uniform(97,111)) if j%2 else (rng.choice([-143,-137,147])+rng.uniform(-3,3),rng.uniform(-55,55)))
for x,y in treepos:
 r=rng.uniform(1.6,2.65);z=rng.uniform(3.7,5.1)
 box(x,y,-.01,.32,.32,z,'warm')
 ob=b.data.objects.new('Tree',rng.choice(meshes));G.objects.link(ob);ob.location=x,y,z;ob.scale=r,r*.88,1.25*r
obj('Trunks')
# Public podium. South entry opening and full-height atrium.
for n in range(1,6):
 group('ML · %02dF / podium'%n);z=LEVEL[n];zt=LEVEL[n+1]
 if n==1:box(0,0,-.32,192,104,.32,'pave')
 else:slab(-96,-52,96,52,z-.35,.35,[ATRIUM,*CORES],'band')
 obj('ML_%02d · slab'%n)
 if n>1:frame(0,2,40.5,20.5,z,1.15,.21,'glass')
 for x in range(-88,89,8):
  for y in range(-44,45,8):
   if (abs(x)<=20 and -9<y<13) or (abs(x)<=8 and y<=-34) or (abs(x)<.5 and y<-24) or (abs(y+28)<.5) or any(a-.5<x<u+.5 and b-.5<y<v+.5 for a,b,u,v in CORES):continue
   box(x,y,z,.63,.63,zt-z-.35,'stone')
 obj('ML_%02d · structure'%n)
 for side in [-1,1]:
  X=side*95.84;Y=side*51.84
  box(X,0,z,.32,103.36,zt-z-.35,'glass')
  if n==1 and side<0:
   for h in [-1,1]:box(h*52,Y,z,88,.32,zt-z-.35,'water')
  else:box(0,Y,z,192,.32,zt-z-.35,'glass' if n<3 else 'stone')
  for x in range(-96,97,4):
   if n==1 and side<0 and abs(x)<8:continue
   box(x,side*52,z,.34,.56,zt-z-.35,'ivory')
  for y in range(-48,49,4):box(side*96,y,z,.5,.34,zt-z-.35,'ivory')
  if n>=3:
   for x in (-68,-32,0,32,68):
    box(x,side*52.15,z,21,.24,zt-z-.4,'band')
    for h in range(-10,11,2):box(x+h,side*52.37,z,.2,.5,zt-z-.4,'ivory')
 frame(0,0,193,105,zt-.69,.53,.85,'ivory')
 obj('ML_%02d · facade'%n)
 if n==1:
  box(0,-54,5.05,21,5,.49,'accent')
  for side in [-1,1]:box(side*8, -43,0,.16,18,5.4,'glass')
  obj('ML_001 · replaceable entry guide')
  for k,x,y,u,v in PODS:
   box((x+u)/2,v-.075,0,u-x,.15,4,'band')
   for a in [x+.075,u-.075]:box(a,(y+v)/2,0,.15,v-y,4,'stone')
   box((x+u)/2,y,3.6,u-x,.35,.4,'jade' if k=='M1-07' else 'warm')
   obj(k+' · bay')
group('ML · roof')
slab(-96,-52,96,52,24.85,.35,[ATRIUM,*CORES],'stone')
frame(0,0,192,104,25.2,1.1,.22,'ivory');box(0,2,25.2,40,20,.65,'glass')
for x in range(-20,21,4):box(x,2,25.85,.22,20,.28,'ivory')
for y in range(-8,13,4):box(0,y,25.85,40,.2,.28,'ivory')
for x in (-76,-42,42,76):
 box(x,-28,25.2,22,15,.38,'grass')
 for y in (-45,-42,-39):box(x,y,25.2,9,2,1.4,'steel')
obj('Skylight · roof gardens · plant')
for k,x,y,w,d,n in TOWERS:
 group(k+' · 06–%02dF / tower'%n)
 z=25.2;top=LEVEL[n+1];h=top-z
 # Outer facades remain separate from the floor plates.
 for side in [-1,1]:
  box(x+side*(w-.22)/2,y,z,.22,d-.44,h,'water' if k=='B' else 'glass')
  box(x,y+side*(d-.22)/2,z,w,.22,h,'water' if k=='B' else 'glass')
  for i in range(0,w+1,2):box(x-w*.5+i,y+side*(d/2+.14),z,.19 if i%6 else .4,.69,h+1.25,'ivory' if k!='C' else 'band')
  for i in range(0,d+1,2):box(x+side*(w/2+.14),y-d*.5+i,z,.65,.21 if i%6 else .35,h+1.25,'ivory')
  for i in [-1,1]:
   box(x+i*(w*.5-1.1),y+side*(d/2+.3),z,1.5,.8,h+1.3,'stone')
  if k=='A':box(x-6,y+side*(d/2+.4),z,.8,1,h+1.3,'accent')
 for j in range(6,n+1):frame(x,y,w+.2,d+.2,LEVEL[j]+2.92,.64,.37,'shadow' if k=='B' else 'band')
 obj(k+' · curtain wall')
 for j in range(7,n+1):
  slab(x-w*.5+.22,y-d*.5+.22,x+w*.5-.22,y+d*.5-.22,LEVEL[j]-.32,.32,[(x-3,y+4,x+3,y+8)],'stone')
  obj('%s_%02d · slab'%(k,j))
 box(x,y,top-.35,w,d,.35,'stone');frame(x,y,w+1,d+1,top,1.4,1,'ivory')
 box(x,y+4,top,15,12,3.8,'band');box(x,y+4,top+3.8,15.6,12.6,.32,'stone')
 for xx in [-8,-3,2,7]:box(x+xx,y-8,top,4,4,1.5,'steel')
 obj(k+' · plant')
group('A · 12F / interior guides')
for r in ROOMS[2:]:
 x,y,u,v=bounds(r);st='jade' if r[0] in ('Pantry','1207') else 'warm'
 rect(x,y,u,v,UP,.018,st)
 obj(r[1]+' · footprint')
group('Datums · room transforms')
for r in ROOMS:
 o=b.data.objects.new(r[0]+' · '+r[1],None);G.objects.link(o);o.location=(*world(r,0,0),r[7]);o.rotation_euler.z=math.radians(r[4]);o.empty_display_type='ARROWS';o.empty_display_size=.75
for key,parts in ROUTES.items():
 group('Line '+key+' · toggle reference')
 for z,p in zip([.035,UP+.04],parts):
  for (x,y),(u,v) in zip(p,p[1:]):box((x+u)/2,(y+v)/2,z,abs(u-x)+.52,abs(v-y)+.52,.02,'accent' if key=='036' else 'jade')
 obj('Route '+key);G.hide_render=True;G.hide_viewport=True
group('Camera and daylight')
def camera(name,pos,target,scale):
 d=b.data.cameras.new(name);o=b.data.objects.new(name,d);G.objects.link(o);o.location=pos;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();d.type='ORTHO';d.ortho_scale=scale;d.clip_end=1300;return o
s.camera=camera('P01 · massing',(128,-347,229),(0,0,18),370)
camera('Roof plan',(0,0,395),(0,0,0),370)
sun=b.data.lights.new('Afternoon','SUN');sun.energy=3.65;sun.angle=.11;sun.color=(1,.925,.815)
o=b.data.objects.new('Afternoon',sun);G.objects.link(o);o.rotation_euler=Vector((.52,.38,-.85)).to_track_quat('-Z','Y').to_euler()
s.world=b.data.worlds.new('Sky');s.world.use_nodes=True;sky=s.world.node_tree.nodes.get('Background');sky.inputs[0].default_value=(.74,.85,1.0,1);sky.inputs[1].default_value=.79
s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=12;s.cycles.max_bounces=3;s.render.resolution_x=1800;s.render.resolution_y=1260;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='PNG'
s.render.filepath='//Massing.png';s.render.image_settings.color_mode='RGB';b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(ROOT/'P01_Campus.blend'),compress=True)
if '--render-study' in sys.argv:b.ops.render.render(write_still=True)
