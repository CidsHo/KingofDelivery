import bpy as b,os,math,csv,sys
from mathutils import Vector
from math import sin,cos,pi
from pathlib import Path
R=Path(__file__).resolve().parents[1]
S=b.context.scene
S.unit_settings.system='METRIC'; S.unit_settings.scale_length=1
for c in b.data.collections:
 if 'OF_012' in c.name:c.hide_render=True;c.hide_viewport=True
def collection(n):
 c=b.data.collections.new(n);S.collection.children.link(c);return c
C=collection('01 | Shell')
M={};uvsize={};maps=[]
def mat(k,c=.5,r=.5,m=0,tex=None,size=100,emit=0):
 ma=b.data.materials.new('M_A12_'+k);M[k]=ma;ma.use_nodes=True
 tree=ma.node_tree;nodes=tree.nodes;p=nodes.get('Principled BSDF');L=tree.links.new
 color=(*(c if type(c)==tuple else (c,c,c)),1)
 ma.diffuse_color=color;p.inputs['Base Color'].default_value=color;p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
 uvsize[k]=size
 if emit:p.inputs['Emission Color'].default_value=color;p.inputs['Emission Strength'].default_value=emit
 if tex:
  for ix,tag in enumerate(['BC','R','N'] if size else ['Sign']):
   name=tex if not size else ('Wear' if k=='Traffic' and tag=='R' else tex)+'_'+tag
   path='T_KOD_A12_'+name+'_v01.png';t=nodes.new('ShaderNodeTexImage');t.location=(-820,350-ix*345)
   t.image=b.data.images.load(str(R/'Textures'/path),check_existing=True)
   if ix:t.image.colorspace_settings.name='Non-Color'
   maps.append([ma.name,tag,path,t.image.colorspace_settings.name])
   out=t.outputs[0]
   if tag=='N':
    a=nodes.new('ShaderNodeNormalMap');a.location=(-420,-335);L(out,a.inputs[1]);L(a.outputs[0],p.inputs['Normal'])
   else:
    L(out,p.inputs['Roughness' if ix else 'Base Color'])
    if emit:L(out,p.inputs['Emission Color'])
 return ma
for k,t,size in [('Plaster','Paint',110),('Tile','Stone',100),('Traffic','Stone',100),('Wood','Oak',90),('Cloth','Weave',34),('Ceil','Acoustic',60),('Brush','Steel',50),('Cross','Steel',50)]:mat(k,tex=t,size=size,m=.91 if t=='Steel' else 0)
for k in ['Level','Route','Room1203','Room1204','Room1205','Room1206','Directory','LED']:mat(k,tex=k,size=0,emit=2 if k=='LED' else 0)
mat('Joint',.11);mat('Black',.015,.36);mat('Trim',(.055,.073,.08),.35,.55);mat('Chrome',.6,.2,.94);mat('Key',.43,.27,.83);mat('White',.76);mat('Grey',.29);mat('Light',(.96,.97,1),emit=6);mat('Amber',(1,.39,.06),emit=2);mat('Glass',(.04,.055,.067),.21,.24);mat('Linear',.32,.39,.76)
A={};instances=[]
def start():
 global V,F,K,U
 V=[];F=[];K=[];U=[]
def face(idx,k):
 F.append(idx);K.append(k)
def geo(v,f,k):
 i=len(V);V.extend(v)
 for q in f:face([i+j for j in q],k)
def box(x,y,z,w,d,h,k):
 geo([(x+a*w,y+e*d,z+j*h) for j in (0,1) for a,e in [(0,0),(1,0),(1,1),(0,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],k)
def disk(x,y,z,r,d,k,n=64,ang=0):
 geo([(x+r*cos(i*2*pi/n+ang),y+a*d,z+r*sin(i*2*pi/n+ang)) for a in range(2) for i in range(n)],[list(range(n)),list(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],k)
def end(name,be=.07,segments=2):
 nm='SM_KOD_A12_'+name+'_v01';me=b.data.meshes.new(nm);me.from_pydata([Vector(v)*.01 for v in V],[],F);me.update()
 ks=list(dict.fromkeys(K))
 for k in ks:me.materials.append(M[k])
 uv=me.uv_layers.new(name='UV0')
 for p,k in zip(me.polygons,K):
  p.material_index=ks.index(k);axis=max(range(3),key=lambda j:abs(p.normal[j]))
  pts=[(V[i][1 if axis==0 else 0],V[i][1 if axis==2 else 2]) for i in p.vertices]
  xs,ys=zip(*pts);s=uvsize[k]
  for li,(x,y) in zip(p.loop_indices,pts):
   if s:u,v=x/s,y/s
   else:u,v=(x-min(xs))/(max(xs)-min(xs) or 1),(y-min(ys))/(max(ys)-min(ys) or 1)
   uv.data[li].uv=(v,-u) if k=='Cross' else (u,v)
 o=b.data.objects.new(nm,me);C.objects.link(o);A[name]=o
 if be:
  md=o.modifiers.new('Edge radius','BEVEL');md.width=be*.01;md.segments=segments;md.harden_normals=True
  o.modifiers.new('Face normals','WEIGHTED_NORMAL')
 start()
def put(k,x,y,z=0,deg=0):
 o=A[k]
 if o.get('placed'):
  o=o.copy();C.objects.link(o)
 o['placed']=True;o.location=Vector((x,y,z))*.01;o.rotation_euler.z=math.radians(deg)
 instances.append([o.name,A[k].name,x,y,z,deg]);return o
def unit(k,w,d,h,m,be=.06):
 box(0,0,0,w,d,h,m);end(k,be)
start()
unit('Wall',200,10,300,'Plaster')
for w in (100,180):
 a=(200-w)/2
 for x in (0,200-a):box(x,0,0,a,10,220,'Plaster')
 box(0,0,220,200,10,80,'Plaster');end('Portal'+str(w))
for x in (0,200,400):put('Wall',x,800);put('Portal180' if x==200 else 'Wall',x,-10)
for x in (0,610):
 for y in range(0,800,200):put('Portal100' if y in (0,600) else 'Wall',x,y,0,90)
unit('Post',10,10,300,'Plaster')
for x in (-10,600):
 for y in (-10,800):put('Post',x,y)
unit('Slab',200,200,9,'Joint',0)
for x in range(0,600,200):
 for y in range(0,800,200):put('Slab',x,y,-10);put('Slab',x,y,300.9)
for m in ['Tile','Traffic']:
 box(.21,.21,-.92,99.58,99.58,.92,m);box(0,0,-1,100,100,.08,'Joint');end(m,.055)
for x in range(6):
 for y in range(8):
  rot=(x*5+y*3+x*y)%4;put('Traffic' if (x,y) in [(1,7),(4,7),(2,6),(1,5),(4,6)] else 'Tile',100*(x+(rot in [1,2])),100*(y+(rot in [2,3])),0,rot*90)
# suspended ceiling grid with fixture cutouts
lights=[(40,85),(440,85),(240,285),(40,485),(440,485),(240,685)]
for x in range(0,600,200):
 for y in range(0,800,200):
  spec=(x+40,y+85) in lights;k='CeilingLightBay' if spec else 'Ceiling'
  if k not in A:
   for i in range(4):
    for j in range(4):
     a=i*50+.2;u=j*50+.2
     if spec and j in (1,2):
      box(a, u if j==1 else 115,0,49.6,34.8,.9,'Ceil')
      if i in (0,3):box(a if not i else 160,85 if j==1 else 100,0,39.8,15,.9,'Ceil')
     else:box(a,u,0,49.6,49.6,.9,'Ceil')
   for a in (0,50,100,150):
    box(a,0,.015,.42,200,.1,'Linear');box(0,a,.015,200,.42,.1,'Linear')
   end(k,.04)
  put(k,x,y,300)
box(0,0,3.5,120,30,.5,'White');box(1,1,3.38,118,28,.12,'Trim');box(1.6,1.6,3.3,116.8,26.8,.08,'Light')
for i in range(1,12):box(1.6+i*9.73,1.6,3.05,.26,26.8,.27,'White')
for i in (0,28.8):box(0,i,0,120,1.2,3.5,'White')
for i in (0,118.8):box(i,1.2,0,1.2,27.6,3.5,'White')
end('Luminaire',.03)
for x,y in lights:put('Luminaire',x,y,296)
C=collection('02 | Vertical transport')
for x in (0,166):
 box(x,-4,0,14,8,224,'Brush');box(x+(12.8 if x==0 else .1),-4.12,0,1.1,.13,224,'Trim');box(x+.6,-4.08,0,.35,.08,224,'Chrome')
box(0,-4,224,180,8,16,'Cross');box(13,-4.12,224,154,.13,.95,'Trim')
box(14,3.55,0,152,.45,224,'Black')
box(75,-4.25,226.6,30,.25,10.8,'Trim');box(76,-4.31,227.9,28,.06,7.88,'LED')
V[:]=[(x,min(y,3.69),z) for x,y,z in V];end('LiftFrame',.06)
box(0,0,0,75.55,3,223.1,'Brush');box(75.24,-.03,0,.31,.05,223.1,'Trim');box(0,-.03,0,.31,.05,223.1,'Trim');end('LiftLeaf',.13,3)
box(0,0,0,152,12,.18,'Black')
for i in range(9):box(0,i*1.33,.17,152,1.02,.23,'Cross')
end('Sill',.055)
for x in [64,356]:
 put('LiftFrame',x,796)
 for j in [14.25,90.2]:put('LiftLeaf',x+j,796,.54)
 put('Sill',x+14,787)
for w,h in [(64,240),(112,240),(100,60)]:
 box(.28,0,.28,w-.56,1.8,h-.56,'Grey');box(0,.04,0,.28,.08,h,'Joint');box(w-.28,.04,0,.28,.08,h,'Joint');box(.28,.04,0,w-.56,.08,.28,'Joint');box(.28,.04,h-.28,w-.56,.08,.28,'Joint');end('Panel%d_%d'%(w,h),.09)
for x,w in [(0,64),(244,112),(536,64)]:put('Panel%d_240'%w,x,798.2)
for x in range(0,600,100):put('Panel100_60',x,798.2,240)
box(0,-.45,0,15,3.10,38,'Trim');box(.16,-1,.16,14.68,.55,37.68,'Brush')
for x in (1.45,13.55):
 for z in (1.45,36.55):
  disk(x,-1.07,z,.34,.09,'Key',32);box(x-.2,-1.09,z-.035,.4,.02,.07,'Black')
for j in range(9):disk(4.3+j*.8,-1.02,33,.13,.03,'Black',16)
for z in (11,25):
 disk(7.5,-1.17,z,3.34,.18,'Black');disk(7.5,-1.31,z,3.16,.16,'Chrome');disk(7.5,-1.35,z,2.86,.08,'Black')
end('CallPanel',.04,3);put('CallPanel',292,797,103)
for t in (1,-1):
 disk(0,-.12,0,2.7,.38,'Amber' if t==-1 else 'Grey',96);disk(0,-.24,0,2.42,.14,'Chrome',96);disk(0,-.29,0,2.26,.08,'Key',96)
 disk(0,-.303,-.14*t,1.39,.02,'Black',3,t*pi/2)
 for i in range(2):
  for j in range(3):
   if (i,j) in ([(0,0),(1,1)] if t>0 else [(0,2),(1,1)]):continue
   disk(-.31+i*.62,-.05,4+j*.58,.125,.32,'Chrome',16)
 k='Up' if t==1 else 'Down';end(k,.027,3);put(k,299.5,795.6,122+7*t)
C=collection('03 | Fitout')
for w in [48,64,100,112]:
 box(0,0,0,w,2,9.6,'Cross');box(0,.2,9.6,w,1.8,.4,'Trim');end('Skirt'+str(w))
for x in (2,600):
 for y in [0,152,600,752]:put('Skirt48',x,y,0,90)
 for y in range(200,600,100):put('Skirt100',x,y,0,90)
for x in [0,100,390,490]:put('Skirt100',x,0)
unit('Skirt10',10,2,10,'Cross')
for x in (200,590):put('Skirt10',x,0)
for x,w in [(0,64),(244,112),(536,64)]:put('Skirt'+str(w),x,796.2)
for x in (0,95):box(x,0,0,5,10,215,'Trim')
box(0,0,215,100,10,5,'Trim')
for x in (-2,95):box(x,-1.3,0,7,1.3,215,'Trim')
box(-2,-1.3,215,104,1.3,7,'Trim');end('DoorFrame')
box(0,0,0,90,4,214,'Wood')
box(12,-.45,95,18,.5,92,'Trim');box(13,-.55,96,16,.15,90,'Glass')
box(1,-.17,1,88,.2,17,'Cross');end('DoorLeaf')
disk(0,-1,0,3.3,1,'Chrome');disk(0,-5,0,1.1,4,'Key');box(-12,-6,-.95,13,2,1.9,'Key');disk(0,-1,-8,2.45,1,'Chrome');disk(0,-1.1,-8,.6,.1,'Black');end('Lever',.15,3)
for x,y,r,sg in [(0,50,90,1),(0,650,90,1),(600,750,-90,-1),(600,150,-90,-1)]:
 put('DoorFrame',x,y,0,r);put('DoorLeaf',x-3*sg,y+5*sg,1,r);put('Lever',x-3*sg,y+86*sg,98,r)
# waiting bench
for x in (10,145):
 for y in (5,47):box(x,y,1,5,5,34,'Trim');box(x-.25,y-.25,0,5.5,5.5,1,'Black')
 box(x,3,33,5,52,4,'Trim');box(x,51,33,5,4,48,'Trim')
box(0,0,36,160,50,4,'Wood')
for i in range(3):
 box(1+i*53,1,40,52,47,6,'Cloth');box(1+i*53,48,47,52,10,39,'Cloth')
end('Bench',1.3,4)
put('Bench',2,580,0,-90);put('Bench',600,420,0,90)
box(0,0,2,42,42,71,'Brush');box(1,1,0,40,40,2,'Black');box(0,0,73,42,42,5,'Trim')
for x in (0,35):box(x,0,78,7,42,1,'Cross')
for y in (0,9,33):box(7,y,78,28,9 if y!=9 else 24,1 if y!=9 else .1,'Black' if y==9 else 'Cross')
end('Bin',.23);put('Bin',4,366)
# ventilation registers
box(0,0,0,55,55,.5,'Trim')
for j in range(5):
 a=j*5;w=55-2*a
 for i in (a,55-a-3):box(i,a,-.5,3,w,.5,'White');box(a+3,i,-.5,w-6,3,.5,'White')
box(25,25,-.5,5,5,.5,'White');end('Vent')
for x,y in [(72,302),(472,302),(272,510)]:put('Vent',x,y,299.5)
C=collection('04 | Replaceable signage')
for k,w,h,d,x,y,z,r in [('Directory',120,145,6,5,238,92,90),('Room1206',33,15,1,600,191,145,-90),('Room1205',33,15,1,0,157,145,90),('Room1204',33,15,1,600,791,145,-90),('Room1203',33,15,1,0,609,145,90),('Level',43,50,1.2,278.5,798.2,166,0),('Route',155,27.55,1.5,430,0,235,180)]:
 a=-1 if k=='Directory' else -d
 box(0,a+.1,0,w,d-.1,h,'Trim');box(0,a,0,w,.1,h,k);end(k,.035);put(k,x,y,z,r)
# daylight spill at adjoining passage, no office set
C=collection('05 | Lighting')
def area(x,y,z,w,d,power,col=(1,.95,.87),target=None):
 l=b.data.lights.new('Softbox','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=d;l.energy=power;l.color=col
 o=b.data.objects.new('Bounce',l);C.objects.link(o);o.location=(x,y,z)
 if target:o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
for x,y in lights:area(x*.01+.6,y*.01+.15,2.945,1.17,.28,46)
area(3,-.21,1.55,1.8,2.4,125,(.77,.87,1),(3,4,1))
area(3,6.65,2.88,3,.55,40,(1,.96,.88),(3,8,1.4))
S.world=b.data.worlds.new('Day');S.world.color=(.65,.77,.92)
cam=b.data.cameras.new('Detail');cam.lens=46
o=b.data.objects.new('Eye | 3',cam);C.objects.link(o);o.location=(3.212,7.401,1.256);o.rotation_euler=(Vector((2.995,7.956,1.22))-o.location).to_track_quat('-Z','Y').to_euler()
four=b.data.objects['Eye | 2'].copy();four.name='Eye | 4';C.objects.link(four);four.rotation_euler=(Vector((4.95,1.38,1.42))-four.location).to_track_quat('-Z','Y').to_euler()
# photographic return beyond open south portal, preview only
box(70,-225,-10,460,225,10,'Tile');box(70,-235,0,460,10,300,'Plaster');box(70,-225,0,460,2,10,'Trim')
for xx in (135,255,375):
 box(xx,-224,92,86,3,125,'Trim');box(xx+3,-220,95,80,1,119,'Light')
 for j in range(13):box(xx+3,-219,99+j*9,80,6,1.5,'White')
end('Backdrop',.05);put('Backdrop',0,0);A.pop('Backdrop');instances.pop()
S.render.engine='CYCLES' ;S.cycles.samples=14;S.cycles.max_bounces=4;S.cycles.use_denoising=False;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.05
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.63;S.cycles.sample_clamp_indirect=3;S.cycles.sample_clamp_direct=10
S.render.resolution_x=1440;S.render.resolution_y=810;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
S.camera=b.data.objects['Eye | 1'];S.render.filepath='//../Previews/A_OF012_v01_Eye1.png'
b.context.preferences.filepaths.save_version=0
b.ops.file.make_paths_relative()
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF012_v01.blend'))
