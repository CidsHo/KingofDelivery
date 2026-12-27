import bpy as b, math, os, csv, json, random
from math import sin,cos,pi
from mathutils import Vector
random.seed(33)
s=b.context.scene
root=os.getcwd()+'/'
ver='B_SH003_v02'
s.render.engine='CYCLES'
s.view_settings.exposure=-1.48;s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.max_bounces=5
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
s.render.resolution_x=1600;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.film_transparent=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.view_settings.exposure=-1.48;s.cycles.samples=32;s.cycles.use_denoising=False;s.cycles.max_bounces=5
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
s.render.resolution_x=1600;s.render.resolution_y=900;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.film_transparent=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
M={}
def mat(k,h,r=.45,m=0,tex='',glow=0):
 a=b.data.materials.new('M_B03_C01_'+k);M[k]=a;a.use_nodes=True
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
cols={}
def col(name):
 if name not in cols:
  c=b.data.collections.new(name);s.collection.children.link(c);cols[name]=c
 return cols[name]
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
 name='SM_KOD_B03_C01_'+k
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
  mod=ob.modifiers.new('Edge radius','BEVEL');mod.width=bev*.01;mod.segments=2;mod.harden_normals=True
  ob.modifiers.new('Normals','WEIGHTED_NORMAL')
 put(k,pos,rot);start();return ob
start()
def light(name,pos,target,w,h,power,color):
 d=b.data.lights.new(name,'AREA');d.energy=power;d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=color
 o=b.data.objects.new(name,d);col(L).objects.link(o);o.location=cm(pos);o.rotation_euler=(cm(target)-o.location).to_track_quat('-Z','Y').to_euler()
def camera(name,pos,target,lens):
 d=b.data.cameras.new(name);d.lens=lens;o=b.data.objects.new(name,d);col(L).objects.link(o);o.location=cm(pos);o.rotation_euler=(cm(target)-o.location).to_track_quat('-Z','Y').to_euler()
for k,h in dict(Chalk='f0e5cc',Clay='af5b39',Oxide='783d2c',Sand='d7bd95',Oak='9a5d39',Walnut='533127',Black='272828',Glaze='4b7776',Indigo='2c4350',Milk='f3e8cf',Moss='838b64',Terra='c78059',Floor='bcac94',Joint='786654').items():
 mat(k,h,.22 if k in ['Glaze','Indigo','Milk','Moss'] else .58)
mat('Metal','665344',.32,.68);mat('Gold','daac6c',.3,.7);mat('Glass','acccca',.15,.85)
mat('LED','ffe0ad',.3,0,'',4);mat('Sign','ffe0b8',.5,0,'',2.5)
for k in ['Floor','Chalk','Clay','Oak','Glaze','Milk','Indigo','Moss','Terra']:
 t=M[k].node_tree;n=t.nodes;bs=n['Principled BSDF'];l=t.links.new
 noise=n.new('ShaderNodeTexNoise');noise.location=(-660,-180);noise.inputs['Scale'].default_value=120 if k!='Oak' else 5
 co=n.new('ShaderNodeTexCoord');co.location=(-1130,-180)
 mp=n.new('ShaderNodeVectorMath');mp.operation='MULTIPLY';mp.inputs[1].default_value=(.8,12,32) if k=='Oak' else (1,1,1);mp.location=(-900,-180)
 l(co.outputs['Object'],mp.inputs[0]);l(mp.outputs[0],noise.inputs[0])
 bump=n.new('ShaderNodeBump');bump.location=(-210,-200);bump.inputs['Strength'].default_value=.25;bump.inputs['Distance'].default_value=.00065
 l(noise.outputs[0],bump.inputs['Height']);l(bump.outputs[0],bs.inputs['Normal'])
 ramp=n.new('ShaderNodeValToRGB');ramp.location=(-360,130);c=bs.inputs[0].default_value[:]
 for e,f in zip(ramp.color_ramp.elements,[.57 if k=='Oak' else .78,1.15]):e.color=[min(1,x*f) for x in c[:3]]+[1]
 l(noise.outputs[0],ramp.inputs[0]);l(ramp.outputs[0],bs.inputs[0])
A='01 Shell';G='02 Storefront';Furniture='03 Furniture';P='04 Pottery';L='05 Lighting'
B('Joint',0,0,-8,800,780,7.4)
for x in range(10):
 for y in range(10):B('Floor',x*80+.12,y*78+.12,-.6,79.76,77.76,.6)
B('Chalk',0,0,345,800,780,10)
for x in (0,790):B('Chalk',x,0,0,10,780,345)
B('Chalk',10,770,0,780,10,345)
end('Liner',(0,0,0),.07,A)
for x in (0,248):B('Walnut',x,0,0,20,26,278)
B('Oak',20,0,0,228,26,36)
for i in range(2):
 B('Glass',20+i*115,10,36,113,1,242)
B('Metal',133,6,36,2,10,242)
B('Gold',20,0,34,228,1,2)
B('Sand',20,1,258,228,23,20)
end('Window',(0,0,0),.2,G);put('Window',(532,0,0))
B('Clay',0,0,278,800,29,77);B('Walnut',0,-1,278,800,4,3)
for i in range(100):B('Oxide',i*8+1,-1,281,1.25,1,74)
B("Walnut",0,-2,343,800,4,12)
end('Fascia',(0,0,0),.14,G)
# round ceramic shop relief
C('Gold',0,-4,0,30,4,'y',64);C('Oxide',0,-5,0,28,1,'y',64)
def motif(y):
 pts=[(-8,-16),(8,-16),(16,-7),(16,2),(7,11),(7,15),(10,16),(10,18),(-10,18),(-10,16),(-7,15),(-7,11),(-16,2),(-16,-7)]
 shape([(x,y,z) for x,z in pts],[list(range(len(pts)))],'Sign')
motif(-5.15)
end('Seal',(400,-1,311),.06,G)
for x in (0,261.1):B('Metal',x,0,0,2.9,14,276)
B('Metal',0,0,270,264,45,53);B('LED',0,14,269,264,2,1)
end('Tracks',(268,4,0),.06,G)
B('Metal',0,0,0,260,2,9);B('Gold',0,-.15,8.55,260,.2,.35)
end('ShutterSlat',(270,10,0),.07,G)
for j in range(1,30):put('ShutterSlat',(270,10,j*9))
# warm oak bays with suspended light
for x in (0,116):B('Oak',x,0,0,4,40,225)
B('Clay',4,37,0,112,3,225);B('Walnut',4,0,0,112,37,46)
for i in range(2):B('Oak',4.3+i*56,-.5,5,55.4,1,40);C('Gold',54+i*12,-1.5,36,1.3,1,'y')
for z in (46,89,132,175,221):
 B('Oak',4,0,z,112,37,4)
 if z>46:B('LED',5,6,z-.4,110,1.2,.4)
end('Bay120',(40,729,0),.22,Furniture)
for x in [160,280,400,520,640]:put('Bay120',(x,729,0))
for y in [263,383,503,623]:put('Bay120',(51,y-120,0),90);put('Bay120',(749,y,0),-90)
# replaceable oval-section vessels with unglazed feet and hollow lip
profiles=[
[(5,0),(5,1),(7,2),(12,9),(13,14),(12,19),(9,23),(5,25),(5,28),(5.6,29),(5.6,30)],
[(4,0),(4,1),(8,2),(13,6),(16,12),(16,13)],
[(4,0),(4,1),(7,2),(8,16),(7,21),(3,25),(3,33),(4,34),(4,35)],
[(4,0),(4,1),(6,2),(6.4,11),(6.8,12)],
[(6,0),(6,1),(10,2),(14,4),(17,5),(17,6)]]
def vessel(j,k):
 rings=profiles[j];rings=rings+[(r-.85,z if z==rings[-1][1] else z+.4) for r,z in rings[::-1] if z>1]
 n=32;verts=[(r*cos(i*2*pi/n),r*sin(i*2*pi/n),z) for r,z in rings for i in range(n)]
 faces=[]
 for t in range(len(rings)-1):
  for i in range(n):
   a=t*n+i;d=t*n+(i+1)%n;faces.append((a,d,d+n,a+n))
 shape(verts,faces+[list(reversed(range(n))),list(range(len(verts)-n,len(verts)))],k)
 K[:n]=['Terra']*n
 if j in (0,2,3):K[(len(profiles[j])-2)*n:(len(profiles[j])-1)*n]=['Sand']*n
 ob=end('Ware'+str(j)+k,(0,0,0),.09,P);ob['set']=0
 for p in ob.data.polygons:
  if len(p.vertices)==4:p.use_smooth=True
 return 'Ware'+str(j)+k
pots=[vessel(i,k) for i,k in enumerate(['Glaze','Milk','Indigo','Moss','Terra'])]
for side in range(3):
 for idx in range([6,4,4][side]):
  for row,z in enumerate([50,93,136,179]):
   for j in range(3):
    if random.random()<.19:continue
    u=25+j*35+random.uniform(-.35,.35)
    pos=[(40+idx*120+u,747,z),(33,143+idx*120+u,z),(767,263+idx*120-u,z)][side]
    put(pots[random.choice([row%5,(row+idx)%5,j,2])],pos)
B('Walnut',5,5,0,210,96,8);B('Oak',0,0,8,220,106,58)
for j in range(44):B('Walnut',j*5+.6,-.4,8,.75,.5,58)
B('Sand',0,0,66,220,106,4)
end('Island220',(48,115,0),.18,Furniture);put('Island220',(532,115,0))
for x in (48,532):
 for i in range(3):
  C('Clay',0,0,0,22,12+i*10);end('Plinth'+str(i)+str(x),(x+42+i*67,180,70),.6,Furniture) if x==48 else (start(),put('Plinth'+str(i)+'48',(x+42+i*67,180,70)))
  put(pots[(i+(2 if x==48 else 0))%5],(x+42+i*67,180,82+i*10));put(pots[(i+1)%5],(x+60+i*60,137,70))
# freestanding round tables
C('Walnut',0,0,0,45,5);C('Clay',0,0,5,36,75);C('Sand',0,0,80,68,5)
end('Table',(228,397,0),.42,Furniture);put('Table',(573,397,0))
for x in (228,573):
 for j in range(6):put(pots[j%5],(x+43*cos(j*pi/3),397+43*sin(j*pi/3),85))
 put(pots[0],(x,397,85))
B('Walnut',0,0,0,228,70,94);B('Sand',-2,-2,94,232,74,4)
for i in range(38):B('Oak',i*6+.25,-1,7,5.5,1,85)
B('Metal',35,30,98,36,21,3);B('Black',42,40,101,23,6,15)
end('Till',(286,566,0),.23,Furniture)
for i in range(3):put(pots[i],(428+30*i,592,98))
for i in range(22):B('Oak',0,34*i,0,780,3,9)
end('Beams',(10,0,336),.12,L)
C('Black',0,0,36,.55,65);C('Metal',0,0,35,8,4);C('LED',0,0,0,27,35,'z',48,10)
C('Gold',0,0,0,27.3,1.6,'z',48)
end('Pendant',(158,166,235),.1,L)
for x,y in [(642,166),(228,397),(573,397),(350,594),(450,594)]:put('Pendant',(x,y,235))
for x,y in [(158,166),(642,166),(228,397),(573,397),(350,594),(450,594)]:
 light('C01 Interior',(x,y,233),(x,y,70),.55,.55,75,(1,.81,.61))
for x in [120,400,680]:
 light('C01 Back',(x,676,286),(x,745,130),2,.25,104,(1,.84,.68))
light('Mall_Public',(400,-150,306),(400,300,80),7,2,670,(1,.96,.89))
light('C01 Sign',(400,-87,319),(400,0,310),4,.2,28,(1,.72,.52))
s.world=b.data.worlds.new('Mall');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.85,.84,.77,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=1.2
s.view_settings.exposure=-.95
camera('Front',(400,-470,153),(400,0,165),19)
camera('Inside',(384,39,153),(419,490,128),18)
s.camera=b.data.objects['Front']
B('Floor',0,0,-5,1500,800,5);end('PublicStudy',(-350,-800,0),.1,'06 Preview only')
r=b.data.objects.new('C01 | Controls',None);s.collection.objects.link(r)
for key,v in [('Closed',0.),('Interior',1.),('Sign',1.),('Public',1.)]:
 r[key]=v;r.id_properties_ui(key).update(min=0,max=1)
def driver(o,prop,key,expr,idx=-1):
 d=o.driver_add(prop,idx).driver;v=d.variables.new();v.name='v';v.type='SINGLE_PROP';v.targets[0].id=r;v.targets[0].data_path='["'+key+'"]';d.expression=expr
for o in list(s.objects):
 if o==r:continue
 o.parent=r
 if 'ShutterSlat' in o.name:
  z=round(o.location.z,3)
  driver(o,'location','Closed',f'min(2.72,{z}+2.72*(1-v))',2)
  driver(o,'location','Closed',f'.1+max(0,{z}-2.72*v)*.105',1)
 if o.type=='LIGHT':
  key='Public' if 'Public' in o.name else 'Sign' if 'Sign' in o.name else 'Interior'
  driver(o.data,'energy',key,str(o.data.energy)+'*v')
for key in ['LED','Sign']:
 i=M[key].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];driver(i,'default_value','Interior' if key=='LED' else 'Sign',str(i.default_value)+'*v')
r.location=(-5,-36,0)
s.render.filepath='//Preview/C01_'
b.context.view_layer.objects.active=r;r.select_set(True);b.context.view_layer.update()
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.shading.color_type='MATERIAL'
with open('C01_Layout.csv','w') as f:
 w=csv.writer(f);w.writerow(['Module','X_cm','Y_cm','Z_cm','Rz','Collection']);w.writerows(layout)
b.ops.wm.save_as_mainfile(filepath=root+'B_SH003_v02_C01.blend',compress=True)
