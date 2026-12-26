import bpy as b, math, os, csv, json, random
from math import sin,cos,pi
from mathutils import Vector
random.seed(33)
s=b.context.scene
root=os.getcwd()+'/'
ver='B_SH003_v01'
s.render.engine='CYCLES'
s.view_settings.exposure=-1.48;s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.max_bounces=5
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
s.render.resolution_x=1600;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.film_transparent=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=root+ver+'.blend')
M={}
def mat(k,h,r=.45,m=0,tex='',glow=0):
 a=b.data.materials.new('M_B03_'+k);M[k]=a;a.use_nodes=True
 t=a.node_tree;bs=t.nodes.get('Principled BSDF');i=bs.inputs
 c=[(v/255)**2.2 for v in bytes.fromhex(h)]+[1]
 i['Base Color'].default_value=c;a.diffuse_color=c;i['Roughness'].default_value=r;i['Metallic'].default_value=m
 if glow:i['Emission Color'].default_value=c;i['Emission Strength'].default_value=glow
 for f in tex.split():
  im=t.nodes.new('ShaderNodeTexImage');im.image=b.data.images.load(root+'Textures/'+ver+'_'+f+'.png',check_existing=True);im.location=(-670,250-270*tex.split().index(f))
  if '_' in f:im.image.colorspace_settings.name='Non-Color'
  if f.endswith('_H'):
   q=t.nodes.new('ShaderNodeBump');q.location=(-380,-250);q.inputs['Distance'].default_value=.0006;q.inputs['Strength'].default_value=.35
   t.links.new(im.outputs[0],q.inputs['Height']);t.links.new(q.outputs[0],i['Normal'])
  else:
   t.links.new(im.outputs[0],i['Roughness' if f.endswith('_R') else 'Base Color'])
   if glow:t.links.new(im.outputs[0],i['Emission Color'])
 if k=='Glass':
  q=t.nodes.new('ShaderNodeBsdfTransparent');q.inputs[0].default_value=(.84,.92,.91,1)
  mix=t.nodes.new('ShaderNodeMixShader');mix.inputs[0].default_value=.91
  t.links.new(bs.outputs[0],mix.inputs[1]);t.links.new(q.outputs[0],mix.inputs[2]);t.links.new(mix.outputs[0],t.nodes.get('Material Output').inputs[0])
for k,h in dict(Wall='e3dfd5',Oak='ba8655',Tile='a8a69e',Stone='ded9cf',Jade='37635b',Pine='254942',Paper='d7d6cc',Chalk='f1ede2',Black='202626',Green='80978a',Clay='aa694e',Tan='d0a977',Joint='716f69',Red='b73820',Seal='333532',Fabric='976448').items():
 mat(k,h,.29 if k in ['Jade','Chalk'] else .52,0,dict(Wall='Plaster_H',Oak='Oak',Stone='Stone Edge_R',Tile='Tile Plaster_H',Fabric='Plaster_H').get(k,''))
mat('Steel','c6ccce',.3,.93,'Brush_R');mat('Gold','d5a465',.32,.8);mat('Frame','414b4c',.31,.65);mat('Glass','b2cecd',.14,.68)
mat('Wet','b8b9ae',.09);mat('Touch','aabbb9',.55,.55);mat('LED','ffe7bb',.3,0,'',5);mat('Cool','fff9ef',.3,0,'',6)
for k in ['Pickup','Header','Orders','Water','Dial']:mat(k,'ffffff',.42,0,k,0 if k in ['Pickup','Header'] else 1.25)
cols={}
def col(name):
 if name not in cols:
  c=b.data.collections.new(name);s.collection.children.link(c);cols[name]=c
 return cols[name]
for o in list(s.objects):
 if o.type!='MESH':continue
 k=o.data.name[7:]
 if k.startswith(('Wall','Portal','Post','Ceiling','Leaf','Frame_100','Lever')):
  o.data.materials.clear();o.data.materials.append(M['Oak' if k.startswith('Leaf') else 'Frame' if k.startswith(('Lever','Frame')) else 'Wall'])
  for p in o.data.polygons:p.material_index=0
  o.hide_render=False;o.hide_set(False)
 else:o.hide_render=True;o.hide_set(True)
def cm(v):return Vector(v)*.01
assets={};layout=[]
def start():
 global V,F,K
 V=[];F=[];K=[]
def shape(v,faces,k):
 n=len(V);V.extend(v)
 for face in faces:F.append([j+n for j in face]);K.append(k)
def B(k,x,y,z,w,d,h):
 shape([(x+a*w,y+b*d,z+c*h) for c in (0,1) for a,b in [(0,0),(1,0),(1,1),(0,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],k)
def C(k,x,y,z,r,h,axis='z',n=32,r2=None):
 v=[]
 for t in [0,1]:
  for j in range(n):
   a=2*pi*j/n;u=(r2 if t and r2 else r);i,l=u*cos(a),u*sin(a)
   v.append(Vector((x,y,z))+Vector(dict(z=(i,l,t*h),y=(l,t*h,i),x=(t*h,i,l))[axis]))
 shape(v,[list(reversed(range(n))),list(range(n,n*2))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],k)
def card(k,x,y,z,w,h):
 shape([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],[(0,1,2,3)],k)
def put(k,pos,rot=0):
 ob=assets[k]
 if ob.get('set'):
  copy=ob.copy();ob.users_collection[0].objects.link(copy);ob=copy
 ob['set']=1;ob.location=cm(pos);ob.rotation_euler.z=math.radians(rot)
 layout.append([k,*pos,rot,ob.users_collection[0].name])
 return ob
def end(k,pos,bev=.1,group='03 Equipment',rot=0):
 name='SM_KOD_B03_'+k
 mesh=b.data.meshes.new(name);mesh.from_pydata([cm(v) for v in V],[],F);mesh.update()
 keys=list(dict.fromkeys(K))
 for key in keys:mesh.materials.append(M[key])
 uv=mesh.uv_layers.new(name='UV0')
 for p,key in zip(mesh.polygons,K):
  p.material_index=keys.index(key)
  a=max(range(3),key=lambda j:abs(p.normal[j]));u,v=[(1,2),(0,2),(0,1)][a]
  for j,l in enumerate(p.loop_indices):
   pt=V[mesh.loops[l].vertex_index]
   uv.data[l].uv=[(0,0),(1,0),(1,1),(0,1)][j] if key in ['Header','Pickup','Orders','Dial','Water'] else (pt[u]/100,1-pt[v]/100 if key=='Stone' and a==2 else pt[v]/100)
 ob=b.data.objects.new(name,mesh);col(group).objects.link(ob);assets[k]=ob
 if bev:
  mod=ob.modifiers.new('Edge radius','BEVEL');mod.width=bev*.01;mod.segments=3;mod.harden_normals=True
  ob.modifiers.new('Normals','WEIGHTED_NORMAL')
 put(k,pos,rot);start();return ob
start()
A='01 Envelope';T='02 Counter';D='04 Replace graphics';W='05 Waiting';P='06 Loose';L='07 Lighting'
# floor and glazing
B('Joint',0,0,-10,200,200,9.4)
for x in range(4):
 for y in range(4):B('Tile',50*x+.1,50*y+.1,-.6,49.8,49.8,.6)
end('Floor200',(0,0,0),.055,A)
for x in [0,200]:
 for y in [0,200,400]:
  if x+y:put('Floor200',(x,y,0))
for x in (0,196):B('Frame',x,0,0,4,10,360)
for z,h in [(0,12),(218,5),(354,6)]:B('Frame',4,0,z,192,10,h)
for z,h in [(12,206),(223,131)]:B('Glass',4,4.5,z,192,1,h)
for j in range(25):B('Paper',4,10,228+j*5,192,5,.35)
for x in [24,176]:B('Tan',x,12,228,.25,.25,125)
end('Window',(0,-10,0),.08,A)
for y in [0,200,400]:put('Window',(0,y,0),90)
for x in [0,175]:B('Frame',x,0,0,5,10,220)
B('Frame',5,0,215,170,10,5)
end('EntryFrame',(210,-10,0),.16,A)
for x in [0,80.7]:B('Frame',x,-2,0,4,4,214)
for z in [0,208]:B('Frame',4,-2,z,76.7,4,6)
B('Glass',4,-.5,6,76.7,1,202)
for i in [-1,1]:
 C('Steel',72,7*i,79,1.3,47)
 for z in [84,121]:C('Steel',72,min(0,7*i),z,1,7,'y')
 for z in [22,184]:C('Steel',.7,1.7*i,z,.75,9)
for j in range(4):C('Touch',69+j*.56,-.512,103+sin(j),.36,.012,'y',12)
end('EntryLeaf',(215,-5,1),.08,A);put('EntryLeaf',(385,-5,1),180)
# counter
B('Pine',0,4,10,100,63,84)
for j in range(20):B('Jade',j*5+.09,2,10,4.82,2,80)
for x in [1,51]:
 B('Green',x,67,12,48,1.5,79);B('Frame',x+15,68.5,84,18,.5,1.8)
end('Base100',(100,370,0),.16,T)
B('Stone',0,0,0,100,69,4)
end('Top100',(100,370,94),.18,T)
for x in [200,300]:put('Base100',(x,370,0));put('Top100',(x,370,94))
B('Frame',0,8,0,300,56,10)
end('Kick300',(100,370,0),.12,T)
B('Gold',0,1.7,90,300,2.3,1.5);B('LED',0,2.8,91.5,300,.4,.7)
end('Trim300',(100,370,0),.06,T)
left=assets['Base100']
other=next(o for o in s.objects if o.name.startswith(left.name+'.'))
assets['Base100']=other
left.data=left.data.copy();left.name='SM_KOD_B03_Base100L';assets['Base100L']=left
for row in layout:
 if row[0]=='Base100' and row[1]==100:row[0]='Base100L'
for v in left.data.vertices:
 if v.co.x<.015:v.co.x=.015+v.co.x*.1
B('Oak',0,1,10,1.5,67.5,84)
end('EndL',(100,370,0),.1,T)
# inset left gable to keep outer envelope
B('Paper',0,0,0,180,5,42);B('Frame',1,5,1,178,2,40)
end('HeaderBlank',(210,595,235),.25,T)
card('Header',0,0,0,180,42);end('HeaderTemp',(210,594.96,235),0,D)
B('Paper',-15,0,-6,30,.55,12);B('Frame',-14,.55,-6,28,7,.35);B('Gold',-14,.55,-5.65,28,1,.65)
end('PickupBlank',(195,376,104),.09,'03 Equipment')
card('Pickup',-15,0,-6,30,12);end('PickupTemp',(195,375.97,104),0,D)
# rear storage
for x in (0,97):
 for y in (0,37):B('Frame',x,y,0,3,3,210)
for z in [10,56,105,154,207]:
 B('Oak',3,0,z,94,40,3);B('Frame',3,0,z-2,94,2,2)
 if z>60:B('LED',4,6,z-.3,92,1,.3)
B('Green',3,2,13,94,36,41)
for x in [4,50]:
 B('Pine',x,0,14,45,2,39);B('Gold',x+16,-.6,48,13,.7,1)
end('Shelf100',(200,560,0),.1);put('Shelf100',(300,560,0))
for j,k in enumerate(['Pine','Clay','Tan','Green','Chalk']):
 C(k,0,0,.4,7,20.5);C('Steel',0,0,0,7.05,.55);C('Gold',0,0,20,7.13,2)
 C('Seal',0,0,19.6,7.02,.4)
 B('Paper',-2.15,-7.05,5,4.3,.4,10)
 for i in range(3):B(k,-1.5,-7.1,7+i*.85,3-i*.4,.06,.32)
 B('Gold',-.75,-7.11,12,1.5,.07,1.5)
 end('Tin'+str(j),(213+j*18,574,59),.055,P)
for x in [200,300]:
 for j,z in enumerate([59,108,157]):
  if x==200 and not j:continue
  for a in range(5):
   if (x+j+a)%7==0:continue
   put('Tin'+str((a//3+j+x//100)%5),(x+13+18*a,573+random.randint(-3,4),z),random.randint(-16,16))
# boiler
for x in (4,31):
 for y in (9,31):C('Seal',x,y,0,1.7,2)
B('Steel',0,7,2,35,28,56);B('Black',0,7,57,35,28,2);B('Black',1,6,43,33,1,12)
card('Water',11,5.96,46,13,5)
B('Black',.5,0,2,34,7,2)
for i in range(16):B('Steel',2+2*i,.5,4,1,6,.3)
for x in [9,26]:
 C('Frame',x,1.7,32,2,6,'y');C('Steel',x,2,28,1.2,5)
 C('Black',x,2,33,1.4,5);B('Red' if x==9 else 'Black',x-1.4,.4,37,2.8,4,2)
for j in range(9):B('Black',-.07,16,8+j*1.3,.08,13,.52)
B('Seal',-.25,27,4,.3,5,3)
end('Boiler',(124,384,98),.22)
# film sealer
B('Frame',0,0,1,29,36,3);B('Steel',0,24,4,29,12,39)
for x in (0,26):B('Steel',x,8,4,3,16,30)
B('Chalk',0,3,28,29,33,16);B('Pine',1,2.5,30,27,.55,12)
card('Dial',3,2.45,33,12,5)
for x,k in [(19,'LED'),(24,'Red')]:C(k,x,1.9,35,1.55,.7,'y')
C('Black',14.5,13,25,8,3);C('Steel',14.5,13,24,7.8,1)
B('Steel',3,0,4,23,22,2);C('Black',14.5,11,6,9,1);C('Steel',14.5,11,7,7,1);C('Frame',14.5,11,8,6,.14)
for y in (10,28):
 for x in [4,23]:B('Frame',x,y-1,44,1.4,2,11)
 C('Steel',2,y,54,1.1,25,'x');C('Paper',6,y,54,7.5,16,'x')
 for x in [5.6,22]:C('Frame',x,y,54,8,.4,'x')
 B('Paper',7,y-7.55,44,14,.1,10)
for j in range(6):B('Black',29,27,9+j*1.5,.08,7,.6)
B('Seal',24,36,6,4,.6,3)
for x in [2,27]:
 for y in [4,32]:C('Seal',x,y,0,1,1)
end('Sealer',(176,397,98),.13)
B('Steel',0,0,0,15,31,1)
for y in [8,23]:
 for x in [1,14]:C('Frame',x,y,1,.55,17)
 C('Frame',7.5,y,1,6,3)
end('CupRack',(160,405,98),.08)
for i in range(9):
 C('Paper',0,0,i*1.15,3.4,11,'z',32,4.65);C('Chalk',0,0,10.7+i*1.15,4.85,.48)
C('Joint',0,0,20.38,4.45,.04)
end('CupStack',(167.5,413,102),.035,P);put('CupStack',(167.5,428,102))
# POS
B('Frame',0,0,0,30,20,1.5);B('Black',10,10,1.5,10,6,14)
B('Black',0,6,11,30,3,16);card('Orders',1,5.98,12,28,14)
B('Steel',12,5.87,11.3,6,.15,.26)
for i in range(12):B('Frame',3+i*2,9,22,.55,.15,3)
B('Black',20,15,1.5,6,3,2)
end('Register',(320,400,98),.2)
# wet rings near tray
for x,y,r in [(0,0,4.7),(6,10,3.8)]:
 for j in range(45):
  a=j*.14
  if random.random()>.25:C('Wet',x+r*cos(a),y+r*sin(a),0,random.uniform(.17,.43),.017,'z',9)
for j in range(30):C('Wet',random.uniform(-9,16),random.uniform(-6,12),0,random.uniform(.05,.34),.025,'z',10)
end('Drips',(151,379,98.008),0,P)
# waiting bay
B('Oak',0,2,0,53,156,32);B('Fabric',0,0,32,58,160,13);B('Fabric',0,0,45,12,160,41)
for j in range(10):B('Fabric',10,j*16+.2,46,4,15.6,39)
end('Bench',(0,15,0),1.25,W);put('Bench',(0,186,0))
C('Frame',35,35,0,24,2);C('Frame',35,35,2,4,69)
B('Oak',0,0,71,70,70,3)
end('Table',(74,60,0),.75,W);put('Table',(74,231,0))
for x in [6,32]:
 for y in [6,32]:C('Frame',x,y,0,1.45,42)
B('Frame',6,6,15,26,2,2);B('Frame',6,30,15,26,2,2)
C('Pine',19,19,41,19,6)
end('Stool',(163,75,0),.6,W);put('Stool',(163,246,0))
# wall strips, splash tiles, ceiling and light
B('Green',0,0,10,1,360,96)
B('Oak',-.6,0,106,1.6,360,2.6)
for j in range(12):B('Pine',-.1,30*j,10,.1,.35,96)
end('Dado',(399,0,0),.04,A)
B('Frame',0,0,0,1,600,10);end('Skirt',(399,0,0),.1,A)
B('Joint',0,0,0,198,1,209)
for i in range(11):
 for j in range(19):B('Paper',18*i,-.6,j*11,17.8,.6,10.8)
end('Splash',(201,599,0),.07,A)
B('Frame',0,0,0,120,30,4);B('Cool',1,1,-.15,118,28,.2)
end('Panel',(40,85,356),.1,L);put('Panel',(240,285,356));put('Panel',(40,485,356))
for x in [0,1,2,3,4,5,6,7]:B('Paper',x*50,0,0,.9,600,1)
for j in range(12):B('Paper',0,j*50,0,400,.9,1)
end('Grid',(0,0,359),.03,L)
# linear pendant
# clock and back door protection
C('Frame',0,-4,0,17,4,'y',64);C('Chalk',0,-4.2,0,15.8,.3,'y',64)
for j in range(12):
 a=j*pi/6;C('Frame',14*sin(a),-4.35,14*cos(a),.54,.2,'y',10)
B('Black',-.45,-4.55,-1,.9,.2,10);B('Black',-12,-4.8,-.3,13,.23,.6);C('Clay',0,-5,0,1,.3,'y')
end('Clock',(101,600,252),.045,A)
B('Frame',0,0,0,24,.7,9)
for i in range(3):B('Paper',4+i*6,-.1,3,3,.15,3)
end('Staff',(88,602,157),.05,A)
# receipt printer beside till
B('Frame',0,0,0,15,19,11);B('Black',.2,.2,11,14.6,18.6,1)
B('Seal',1,6,12,13,2,.48);B('Paper',3,7,12.48,9,.06,5)
for i in range(5):B('Joint',4,6.98,13+i*.6,4+(i%3),.02,.12)
for i in range(3):C('LED' if not i else 'Black',2+i,-.06,8,.22,.07,'y',12)
B('Black',1,-.1,3,13,.1,.14)
end('Printer',(359,410,98),.28)
# service rail
B('Frame',0,0,0,100,1,8)
for x in (10,45,80):
 B('Chalk',x,1,.5,7,.55,7)
 for a in [2,5]:B('Black',x+a,1.55,3,.48,.1,1.4)
end('Power',(110,438,78),.04,T)
B('Frame',0,0,0,238,6,5);B('LED',1,.4,-.3,236,5.2,.4)
for x in [15,223]:C('Black',x,3,5,.22,109)
end('Pendant',(127,371,245),.15,L)
def light(name,pos,target,w,h,power,color):
 d=b.data.lights.new(name,'AREA');d.energy=power;d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=color
 o=b.data.objects.new(name,d);col(L).objects.link(o);o.location=cm(pos);o.rotation_euler=(cm(target)-o.location).to_track_quat('-Z','Y').to_euler()
light('Window',(-16,284,222),(310,340,115),5,2.8,520,(.81,.91,1))
light('Street',(220,-45,180),(200,430,100),3,3,320,(1,.93,.8))
light('Task',(245,374,243),(245,410,98),2.3,.1,66,(1,.81,.58))
for x,y in [(100,100),(300,300),(100,500)]:light('Panel',(x,y,354),(x,y,0),1.2,.3,75,(1,.97,.92))
s.world=b.data.worlds.new('Noon');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.89,.94,1,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=1.6
def camera(name,pos,target,lens):
 d=b.data.cameras.new(name);d.lens=lens;o=b.data.objects.new(name,d);col(L).objects.link(o);o.location=cm(pos);o.rotation_euler=(cm(target)-o.location).to_track_quat('-Z','Y').to_euler()
camera('Joint',(337,300,131),(300,380,91),57)
camera('Door',(207,-318,145),(280,0,123),31)
s.camera=b.data.objects['Eye | 1']
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.shading.color_type='MATERIAL'
b.ops.file.make_paths_relative()
b.ops.wm.save_as_mainfile(filepath=root+ver+'.blend')
