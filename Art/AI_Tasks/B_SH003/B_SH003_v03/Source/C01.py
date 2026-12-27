import bpy as b,math,os,csv,json,bmesh
from math import sin,cos,pi
from mathutils import Vector
s=b.context.scene
r=s.objects['C01 | Controls']
r['GlassSet']=1.;r.id_properties_ui('GlassSet').update(min=0,max=1)
r['Shell']=1.;r.id_properties_ui('Shell').update(min=0,max=1)
b.context.preferences.filepaths.save_version=0
M={m.name.split('C01_')[-1]:m for m in b.data.materials if 'C01_' in m.name}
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
def visible(o,flag,reverse=False):
 for key in ['hide_render','hide_viewport']:
  d=o.driver_add(key).driver;v=d.variables.new();v.name='v';v.type='SINGLE_PROP';v.targets[0].id=r;v.targets[0].data_path='["'+flag+'"]';d.expression='v>=0.5' if reverse else 'v<0.5'
def move(o,group):
 for c in list(o.users_collection):c.objects.unlink(o)
 col(group).objects.link(o)
# Separate shell elements by connected components. Leave the geometry in its original reference frame.
src=s.objects['SM_KOD_B03_C01_Liner']
for kind in ['Floor','Ceiling','West','East','Back']:
 ob=src.copy();ob.data=src.data.copy();ob.name='SM_KOD_B03_C01_Shell'+kind;col('06 Optional shell').objects.link(ob)
 bm=bmesh.new();bm.from_mesh(ob.data);todo=set(bm.verts);drop=[]
 while todo:
  v=todo.pop();poly=[v]
  for v in poly:
   for edge in v.link_edges:
    n=edge.other_vert(v)
    if n in todo:todo.remove(n);poly.append(n)
  mid=sum([v.co for v in poly],Vector())/len(poly)
  tag='Floor' if mid.z<=.001 else 'Ceiling' if mid.z>3.4 else 'West' if mid.x<.2 else 'East' if mid.x>7.8 else 'Back'
  if tag!=kind:drop.extend(poly)
 bmesh.ops.delete(bm,geom=drop,context='VERTS');bm.to_mesh(ob.data);bm.free();visible(ob,'Shell')
b.data.objects.remove(src,do_unlink=True)
street=s.objects['SM_KOD_B03_C01_PublicStudy'];move(street,'07 Optional ground');visible(street,'Shell')
# Preserve shared light inputs and let Closed cut only the shop circuits.
for datablock in [o.data for o in s.objects if o.type=='LIGHT' and 'Public' not in o.name]+[M[k].node_tree for k in ('LED','Sign')]:
 if not datablock.animation_data:continue
 for curve in datablock.animation_data.drivers:
  d=curve.driver;v=d.variables.new();v.name='shut';v.type='SINGLE_PROP';v.targets[0].id=r;v.targets[0].data_path='["Closed"]'
  d.expression='('+d.expression+')*(1-shut)'
def material(k,h,trans=0,rough=.38):
 m=b.data.materials.new('M_B03_C01_'+k);m.use_nodes=True;M[k]=m
 c=[(v/255)**2.2 for v in bytes.fromhex(h)]+[1];m.diffuse_color=c
 t=m.node_tree;bs=t.nodes['Principled BSDF'];i=bs.inputs;i['Base Color'].default_value=c;i['Roughness'].default_value=rough
 if trans:
  i['Transmission Weight'].default_value=.62;i['IOR'].default_value=1.46;i['Coat Weight'].default_value=.3
  mix=t.nodes.new('ShaderNodeMixShader');mix.location=(340,30);mix.inputs[0].default_value=trans
  tr=t.nodes.new('ShaderNodeBsdfTransparent');tr.location=(40,-560);tr.inputs[0].default_value=tuple(.6+.4*z for z in c)
  t.links.new(bs.outputs[0],mix.inputs[1]);t.links.new(tr.outputs[0],mix.inputs[2]);t.links.new(mix.outputs[0],t.nodes['Material Output'].inputs[0])
material('Lagoon','69b3b2',.63,.105);material('Honey','e8a356',.67,.12);material('Smoke','abc9d4',.68,.12)
material('Linen','e5d4ad');material('Petrol','15424a');material('Pearl','f9edcf')
group='09 Glass and packaging'
def lathe(k,x,y,z,profile,n=32,rib=0):
 verts=[]
 for rad,h in profile:
  for i in range(n):
   a=2*pi*i/n;u=rad*(1+rib*cos(12*a))
   verts.append((x+u*cos(a),y+u*sin(a),z+h))
 faces=[]
 for j in range(len(profile)-1):
  for i in range(n):
   t=j*n+i;u=j*n+(i+1)%n;faces.append((t,u,u+n,t+n))
 shape(verts,faces+[list(reversed(range(n))),list(range(len(verts)-n,len(verts)))],k)
def module(name,bevel=0):
 ob=end(name,(0,0,0),bevel,group);ob['set']=0
 for p in ob.data.polygons:
  if ob.data.materials[p.material_index] in (M['Lagoon'],M['Honey'],M['Smoke']) and len(p.vertices)==4:p.use_smooth=True
def hollow(k,x,y,shape,z=0,n=36,rib=0):
 lathe(k,x,y,z,shape+[(rad-.26,h if h==shape[-1][1] else h+.15) for rad,h in shape[::-1] if h>.5],n,rib)
hollow('Lagoon',0,0,[(7,0),(7.6,.5),(8.4,1),(8.6,15),(8.2,18),(6.4,20),(3.3,22),(3.15,26),(3.8,27),(4,28)],n=48,rib=.026)
C('Oak',0,0,26.5,2.6,2);C('Sand',0,0,28.5,4,2);C('Gold',0,0,28.3,3.6,.25)
module('RibbedCarafe')
for x in [-6,6]:
 hollow('Honey',x,0,[(4,0),(4.6,.4),(4.8,1),(5.3,11),(5.4,11.4)],n=48,rib=.024)
 C('Gold',x,0,10.7,5.48,.13)
module('AmberPair')
for x in [-6.4,6.4]:
 lathe('Smoke',x,0,0,[(5.3,0),(5.35,.35),(4,.55),(.55,1),(.46,8),(1.4,8.6),(4.6,10),(5.7,13),(5.5,16),(4.8,19),(4.57,19),(5.25,16),(5.45,13),(4.4,10.3),(1,9.1)])
 C('Gold',x,0,18.88,4.85,.12)
module('StemPair')
# Open and closed optical glass serving bowls
hollow('Lagoon',0,0,[(5.4,0),(5.8,.6),(8,1.5),(12,4.5),(13.3,8),(13.4,9)],n=48,rib=.018)
module('SeaBowl')
for k,accent,name in [('Petrol','Linen','GiftDeep'),('Linen','Petrol','GiftLight')]:
 B(k,-11,-8,0,22,16,24);B(accent,-11.2,-8.2,23.9,22.4,16.4,2.1)
 B(accent,-2.5,-8.11,.1,5,.16,23.8);B('Gold',-11,-8.16,3,22,.14,.28)
 B('Pearl',-4.1,-8.32,10,8.2,.28,8.2)
 C('Gold',0,-8.45,14.1,3,.16,'y',32)
 C('Petrol',0,-8.54,14.35,1.48,.12,'y',24)
 B('Petrol',-.17,-8.54,12.4,.34,.12,1.4);B('Petrol',-1.15,-8.54,12,2.3,.12,.44)
 module(name,.075)
# Mounts share the Bay120 datum, independently removable with the merchandise.
B('Petrol',4.2,36.1,50,111.6,.85,39)
for z in (93,136,179):B('Petrol',4.2,36.1,z,111.6,.85,39 if z<179 else 42)
for z in (50,93,136,179):
 B('Gold',4.25,-.23,z-1.8,111.5,.32,.8)
 B('Linen',7,1,z,106,33,.65)
module('BayInsert120',.075)
layout.clear()  # Exclude template origins before recording installed parts
original=[o for o in s.objects if o.name.startswith('SM_KOD_B03_C01_Ware')]
for o in original:move(o,'08 Original ceramics');visible(o,'GlassSet',True)
def install(name,pos,rot=0):
 o=put(name,pos,rot);o.parent=r
 return o
bays=sorted([o for o in s.objects if o.name.startswith('SM_KOD_B03_C01_Bay120')],key=lambda o:o.name)
designs=[['GiftLight','GiftDeep','GiftLight'],['AmberPair','RibbedCarafe','StemPair'],['RibbedCarafe','SeaBowl','GiftLight'],['StemPair','GiftDeep','RibbedCarafe']]
for j,bay in enumerate(bays):
 x,y,z=bay.location*100;a=bay.rotation_euler.z;rot=round(math.degrees(a))
 def place(name,u,v,z):install(name,(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z),rot)
 place('BayInsert120',0,0,0)
 for i,z in enumerate([50,93,136,179]):
  names=designs[(i+j%3)%4]
  for m,u in enumerate([25,60,95]):
   if (i+j)%5==1 and m==2:continue
   place(names[2-m if j%2 else m],u,18,z+.65)
for j,o in enumerate(original):
 x,y,z=o.location*100
 if x<60 or x>740 or y>700:continue
 name=['RibbedCarafe','AmberPair','GiftLight','StemPair','GiftDeep'][j%5]
 if y<160:name='AmberPair'
 if y>550:name='RibbedCarafe'
 install(name,(x,y,z))
for o in col(group).objects:visible(o,'GlassSet')
cam=b.data.cameras.new('Bay detail');cam.lens=38
o=b.data.objects.new('Bay detail',cam);s.collection.objects.link(o);o.parent=r;o.location=(1.79,5.23,1.49)
o.rotation_euler=(Vector((2.20,7.46,1.34))-o.location).to_track_quat('-Z','Y').to_euler()
s.camera=s.objects['Front'];s.render.filepath='//Preview/B_SH003_v03_C01'
s.cycles.transparent_max_bounces=12
b.context.view_layer.update()
with open('C01_Swap.csv','w') as f:
 w=csv.writer(f);w.writerow(['Set','Part','X_cm','Y_cm','Z_cm','Rz_deg','Collection'])
 for o in original+bays:w.writerow(['Both' if o in bays else 'Original',o.name.split('.')[0],*[round(v*100,3) for v in o.location],round(math.degrees(o.rotation_euler.z)),o.users_collection[0].name])
 for name,x,y,z,a,c in layout:w.writerow(['Glass','SM_KOD_B03_C01_'+name,round(x,3),round(y,3),round(z,3),a,c])
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('B_SH003_v03_C01.blend'),compress=True)
