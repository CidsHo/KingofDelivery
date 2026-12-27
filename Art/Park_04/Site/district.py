"""Blender 4.3 study model. Run blender -b -t 2 --python-exit-code 1 -P district.py -- --render-study"""
import bpy as b, math, random, sys
from mathutils import Vector
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
ROOT=Path(__file__).resolve().parent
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
from math import pi,sin,cos
def skin(rectangle,z,h,c):
 i=len(V);N=len(rectangle)
 V.extend((x,y,z+t) for t in [0,h] for x,y in rectangle)
 for j in range(N):
  k=(j+1)%N;F.append((i+j,i+k,i+k+N,i+j+N));J.append(c)
 F.append(tuple(range(i+N-1,i-1,-1)));F.append(tuple(range(i+N,i+2*N)));J.extend([c,c])
def rounded(x,y,w,d,r,rounding=True):
 p=[];res=7 if rounding else 1
 for j,(a,u) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  for i in range(res+1):
   th=(j+i/res)*pi/2;p.append((x+a*(w/2-r)+r*cos(th),y+u*(d/2-r)+r*sin(th)))
 return p
def tree(x,y,z,size=1.65):
 box(x,y,z,.18,.18,1.45*size,'warm')
 o=b.data.objects.new('Planting',rng.choice(meshes));G.objects.link(o);o.location=x,y,z+size*1.53;o.scale=size,size*.9,size*1.2
def portal(x,y,z,w,h,t,c):
 for sign in [-1,1]:box(x+sign*(w/2-t/2),y,z,t,2.65,h,c)
 box(x,y,z+h-t,w-2*t,2.65,t,c)
def lip(x,y,z,w,d,r,th,c,rounding=True):
 skin(rounded(x,y,w,d,r,rounding),z,th,c)
group('00 | Site')
rng=random.Random(95)
b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
seed=b.context.object
for vert in seed.data.vertices:vert.co*=rng.uniform(.87,1.09)
me=seed.data;b.data.objects.remove(seed,do_unlink=True)
meshes=[]
for st in ['tree','lime','grass']:
 data=me.copy();data.materials.append(M[st]);meshes.append(data)
# Schematic envelopes only. Southwest corner and height use the park's global coordinates.
box(0,0,-1.3,450,350,1.15,'pave')
box(0,0,-.15,450,350,.06,'road')
def land(a,b,u,v,c='stone'):rect(a,b,u,v,-.09,.088,c)
land(-85,-60,69,54)
for a,u in [(-225,-99),(-85,69),(83,225)]:
 for v,r in [(-175,-74),(68,175)]:land(a,v,u,r)
for a,u in [(-225,-99),(83,225)]:land(a,-60,u,54)
for j in [-67,61]:
 for x in range(-222,222,6):
  if abs(x+92)<9 or abs(x-76)<9:continue
  box(x,j,-.09,2.2,.15,.01,'ivory')
 for x in [0,-70,54]:
  for i in range(-6,7):box(x,j+i,-.09,6,.42,.02,'ivory')
for x in [-92,76]:
 for y in range(-172,172,6):
  if abs(y+67)<9 or abs(y-61)<9:continue
  box(x,y,-.09,.15,2,.01,'ivory')
 for y in [5,-44,41]:
  for i in range(-6,7):box(x+i,y,-.09,.42,5,.02,'ivory')
import blocks as grid
grid.verify()
for k,r in enumerate(grid.walks):rect(*r,0,.006+k*.0001,'pave')
for r in grid.lawns:rect(*r,0,.21,'grass')
obj('Public realm / parks and through streets')
for x,y,r in grid.trees():tree(x,y,.1,r)
obj('Trunks')
for i in range(5):
 for a in [-60,41,-142,-135]:
  y={-60:91,41:90,-142:-27,-135:23}[a]
  tree(a+i*6-12,y-11,.01,1.63)
obj('Forecourt trees')
def block(x,y,w,d,h,name,tone='band',shop=False):
 box(x,y,0,w,d,h,tone)
 if shop:
  for sign in (-1,1):
   box(x,y+sign*d/2,.18,w-.55,.2,3.01,'water')
   box(x,y+sign*(d/2+.45),3.14,w-.28,1,.3,rng.choice(('warm','jade','dark','accent')))
   for i in range(int(w/2)):box(x-w/2+.3+i*2,y+sign*(d/2+.13),0,.10,.3,3.27,'dark')
 for j in range(1,int(h/3.5)):
  for side in [-1,1]:
   for i in range(1,int(w/3.5)+1):
    box(x-w/2+w*(i-.5)/int(w/3.5),y+side*d/2,j*3.5+.68,2.1,.13,1.91,'glass')
   box(x+side*w/2,y,j*3.5+.68,.12,d-2,1.91,'steel')
 box(x,y,h,w+.28,d+.28,.24,'stone')
 box(x+w*.15,y,h+.24,w*.34,d*.5,1.3,'steel')
 obj(name)
def retail(key,x,y,w,d,n):
 h=4.5+(n-1)*3.65
 color=['warm','band','stone'][int(key[1:])%3]
 box(x,y,0,w,d,h,color)
 for sign in (-1,1):
  for ix in (0,1):
   wid,dep=(w,d) if not ix else (d,w)
   def bar(a,z,ww,hh,yoff,deep,c):
    if ix:box(x+sign*(dep/2+yoff),y+a,z,deep,ww,hh,c)
    else:box(x+a,y+sign*(dep/2+yoff),z,ww,deep,hh,c)
   bar(0,.1,wid-.52,3.48,.05,.18,'water')
   bar(0,3.48,wid+.95,.23,.48,1.4,'dark')
   for i in range(int(wid/3)):
    bar(-wid/2+.29+i*3,.1,.18,3.4,.13,.29,color)
   for j in range(1,n):
    bar(0,4.45+(j-1)*3.65,wid-.86,2.61,.05,.17,'glass')
    for i in range(int(wid/2)):
     bar(-wid/2+.43+i*2,4.45+(j-1)*3.65,.13,2.61,.14,.22,'dark')
   for j in range(int(wid/7)):
    bar((j+.5)*7-wid/2,3.4,5,.18,.76,1.6,'warm' if j%2 else 'ivory')
 box(x,y,h,w+.31,d+.31,.28,'ivory')
 box(x,y,h+.3,w-1.1,d-1.1,.14,'pave')
 box(x-1,y+.9,h+.44,3.8,3,1.63,'steel')
 obj(key)
def flats(key,x,y,w,d,n):
 h=n*3.1; bays=int(w/5)
 box(x,y,0,w,d,h,'band' if key in ['H01','H04','H07'] else 'ivory')
 for j in range(n):
  z=.46+3.1*j
  for i in range(bays):
   cx=x-w/2+(i+.5)*w/bays
   balcony=(i in (0,bays-1) or i%3==0)
   box(cx,y-d/2,z,w/bays-.8,.16,2.26,'glass')
   box(cx,y-d/2-.09,z,.12,.17,2.26,'dark')
   box(cx,y+d/2,z+.38,w/bays-1.1,.16,1.73,'glass')
   if balcony:
    box(cx,y-d/2-.68,z-.19,w/bays-.14,1.58,.18,'stone')
    box(cx,y-d/2-1.46,z,w/bays-.23,.12,.93,'steel')
    box(cx,y-d/2-1.46,z+.91,w/bays-.13,.15,.075,'dark')
  for side in (-1,1):
   for k in (-1,1):
    box(x+w/2*side,y+k*4,z+.24, .23,3.7,1.88,'glass')
 for i in [0,bays]:
  box(x-w/2+i*w/bays,y-d/2-.33,0,.41,1.5,h,'stone')
 box(x,y,h,w+.73,d+.73,.44,'stone')
 box(x,y,h+.45,w-1,d-1,.1,'pave')
 box(x,y+1,h+.54,9,5,2.6,'band')
 box(x,y-d/2-1.45,3,5.7,3.32,.4,'warm')
 obj(key)
def work(key,x,y,w,d,n):
 h=n*3.9+.8
 box(x,y,0,w,d,h,'glass' if key!='W02' else 'water')
 tint='warm' if key=='W01' else 'band' if key=='W02' else 'ivory'
 for j in range(1,n+1):
  box(x,y,j*3.9,w+.48,d+.48,.72,tint)
 for side in (-1,1):
  for i in range(0,int(w)+1,3):
   box(x-w/2+i,y+side*d/2,0,.36,.88,h,tint)
  for i in range(0,int(d)+1,3):
   box(x+side*w/2,y-d/2+i,0,.88,.36,h,tint)
 box(x,y,h,w+.53,d+.53,.4,tint)
 box(x,y,h+.41,w-1.5,d-1.5,.15,'pave')
 box(x,y+2,h+.56,14,7,2.65,'steel')
 box(x,y-d/2-1.5,4.1,12,3.1,.55,'dark')
 obj(key)
for typ,heading in [('old','01 | S03 and retained street'),('shop','02 | Retail lanes'),('housing','03 | Residential courts'),('office','04 | Secondary offices')]:
 group(heading)
 for key,t,x,y,w,d,n in grid.lots:
  if t!=typ:continue
  if t=='old':block(x,y,w,d,4.2+(n-1)*3.46,key,'warm' if n==2 else 'band',True)
  else:{'shop':retail,'housing':flats,'office':work}[t](key,x,y,w,d,n)
group('05 | Distant context only')
for x in [-201,194]:
 for y in [-122,-30,24,107]:block(x,y,39,20,rng.choice([15,22,31]),'Far edge','stone')
for x in [-139,-59,-11,43,127]:
 for y in [-151,155]:block(x,y,33,18,rng.choice([15,21,29]),'Beyond study area','band')
# Keep street frontage, door and anchor; 2F through 18F use the same face lines.
group('06 | A • ground retail and canopy')
lip(-12,-27,0,48,50,2.75,5.80,'water')
lip(-12,-27,5.58,48.35,50.35,2.92,.32,'warm')
lip(-12,-27,5.9,48.48,50.48,2.99,.1,'band')
for side in [-1,1]:
 for j in range(-20,21,2):
  if side>0 or abs(j-12)>7:box(-12+j,-27+side*25,0,.11,.28,5.58,'shadow')
 for j in range(-22,23,2):box(-12+24*side,-27+j,0,.28,.11,5.58,'shadow')
# Single-storey bronze door frame, with the canopy extending south.
for sign in (-1,1):box(sign*7.82,-52.12,0,.36,.6,5.55,'warm')
box(0,-53.42,5.14,16.24,4.12,.31,'warm')
box(0,-53.46,5.45,16.28,4.15,.055,'band')
for i in range(-7,8,2):box(i,-52.12,0,.09,.13,5.2,'steel')
obj('A • 01F • glass street gallery')
group('07 | A • straight shaft')
for f in range(2,19):
 z=6+4.8*(f-2) if f<6 else 25.2+(f-6)*3.6
 h=4.8 if f<6 else 3.6
 tone='water' if f<6 else 'glass'
 lip(-12,-24,z,36,36,2.55,h-.46,tone)
 lip(-12,-24,z+h-.46,36,36,2.55,.39,'shadow')
 lip(-12,-24,z+h-.07,36,36,2.55,.07,'steel')
 obj('A • %02dF • '%f+('retail' if f<6 else 'office'))
for side in (-1,1):
 for j in range(-15,16):
  # 2m mullions, accent every fourth metre; only the larger ones run past the spandrels.
  if j%2==0:continue
  accent=(j+15)%4==0
  tone='band' if accent else 'dark'
  w=.17 if accent else .085
  for z,h,proj in [(6,19.2,.45),(25.2,46.8,.24)]:
   if z==6 and accent:tone='warm'
   elif z>6 and accent:tone='band'
   box(-12+j,-24+side*18,z,w,proj,h,tone)
   box(-12+side*18,-24+j,z,proj,w,h,tone)
lip(-12,-24,72,36,36,2.55,.46,'band')
box(-12,-23,72.46,14,12,3.6,'steel')
box(-12,-23,76.06,14.35,12.35,.28,'stone')
obj('A • full height mullions and roof')
for k,x,y,w,d,z,n in [('B',29,30,32,30,0,22),('C',-61,29,32,28,0,15)]:
 group('07 | '+k+' • office')
 for i in range(n):
  h=3.6 if z or i else 5.4
  t=z;z+=h
  lip(x,y,t,w,d,2.55,h,'water' if k=='B' else 'glass')
  lip(x,y,z-.69,w+.15,d+.15,2.6,.69,'shadow')
  lip(x,y,z-.42,w+.87,d+.87,2.9,.44,'ivory' if k!='C' else 'band')
  obj(k+' / %02dF'%(i+(6 if k=='A' else 1)))
 bottom=25.2 if k=='A' else 0
 for side in [-1,1]:
  for j in range(int(-w/2)+3,int(w/2)-2,2):
   box(x+j,y+side*(d/2+.11),bottom,.14,.28,z-bottom,'dark')
  for j in range(int(-d/2)+3,int(d/2)-2,2):box(x+side*(w/2+.11),y+j,bottom,.27,.14,z-bottom,'dark')
 if k=='A':box(x-8,y-d/2-.25,bottom,.65,.6,z-bottom,'warm')
 if k!='A':
  portal(x,y-d/2-.9,0,9,5.3,.52,'warm')
  box(x,y-d/2-1,5.19,11,4.8,.33,'stone')
 lip(x,y,z,w+1.7,d+1.7,3.1,.61,'ivory');box(x,y+1,z+.6,14,12,3.6,'steel')
 box(x,y+1,z+4.2,14.35,12.35,.28,'stone')
 obj(k+' • facade + crown')
group('08 | Sun + camera')
sun=b.data.lights.new('Sun','SUN');sun.energy=3.1;sun.angle=.115;sun.color=(1,.925,.815)
o=b.data.objects.new('Sun',sun);G.objects.link(o);o.rotation_euler=Vector((.58,.43,-.93)).to_track_quat('-Z','Y').to_euler()
s.world=b.data.worlds.new('Daylight');s.world.use_nodes=True;sky=s.world.node_tree.nodes.get('Background');sky.inputs[0].default_value=(.75,.89,1.0,1);sky.inputs[1].default_value=.85
d=b.data.cameras.new('P04 • street network');o=b.data.objects.new('P04 • street network',d);G.objects.link(o)
o.location=(85,-350,244);o.rotation_euler=(Vector((-6,4,12))-o.location).to_track_quat('-Z','Y').to_euler();d.type='ORTHO';d.ortho_scale=354;d.clip_end=1400;s.camera=o
s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.samples=5;s.cycles.max_bounces=2
s.render.resolution_x=1590;s.render.resolution_y=1060;s.render.resolution_percentage=100;s.render.image_settings.color_mode='RGB'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.image_settings.file_format='PNG'
closeD=b.data.cameras.new('P04 • A facade')
close=b.data.objects.new('P04 • A facade',closeD);G.objects.link(close)
close.location=(59,-171,91);close.rotation_euler=(Vector((-12,-24,35))-close.location).to_track_quat('-Z','Y').to_euler();closeD.type='ORTHO';closeD.ortho_scale=106;closeD.clip_end=1400
s.render.filepath='//District.png';b.context.preferences.filepaths.save_version=0
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False;area.spaces.active.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(ROOT/'P04_District.blend'),compress=True)
if '--render-study' in sys.argv:
 s.camera=close;s.render.resolution_x=1080;s.render.resolution_y=1180;s.render.filepath='//Shaft.png';b.ops.render.render(write_still=True)
 s.camera=o;s.render.resolution_x=1590;s.render.resolution_y=1060;s.render.filepath='//District.png';b.ops.render.render(write_still=True)
