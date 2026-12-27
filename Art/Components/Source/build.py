"""KOD shop library. One editable metric object per catalog item. Blender 4.3."""
from mathutils import Matrix
import bpy as b, csv,random,math
import numpy as np
from math import sin,cos,pi,sqrt,radians,atan2
from mathutils import Vector as V
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
sc=b.context.scene;sc.unit_settings.system='METRIC'
rng=random.Random(1671);U=rng.uniform;choose=rng.choice;T=2*pi
materials={};record=[];zero=V((0,0,0));up=V((0,0,1))
def color(c):return tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def paint(name,hex,rough=.48,metal=0,micro=0,surface=None,petal=False,glow=0):
 m=materials[name]=b.data.materials.new('KM_'+name);m.use_nodes=True;m.diffuse_color=color(hex)
 n=m.node_tree.nodes;link=m.node_tree.links.new;p=n.get('Principled BSDF');P=p.inputs
 P['Base Color'].default_value=color(hex);P['Roughness'].default_value=rough;P['Metallic'].default_value=metal
 def node(k,x,y):o=n.new('ShaderNode'+k);o.location=x,y;return o
 if glow:P['Emission Color'].default_value=color(hex);P['Emission Strength'].default_value=glow
 if petal:
  vc=node('VertexColor',-770,440);vc.layer_name='Pigment';link(vc.outputs[0],P['Base Color'])
  trans=node('BsdfTranslucent',10,530);link(vc.outputs[0],trans.inputs['Color']);mix=node('MixShader',360,300)
  mix.inputs[0].default_value=.23;link(trans.outputs[0],mix.inputs[2]);link(p.outputs[0],mix.inputs[1])
  out=n.get('Material Output');out.location=(610,270);link(mix.outputs[0],out.inputs[0])
  P['Sheen Weight'].default_value=.16
 if surface:
  for i,(suffix,channel) in enumerate([('Diffuse','Base Color'),('Rough','Roughness'),('nor_gl','Normal')]):
   img=node('TexImage',-800,350-i*300)
   img.image=b.data.images.load(str(ROOT/'Surfaces'/(surface+'_'+suffix+'.jpg')),check_existing=True)
   if i:img.image.colorspace_settings.name='Non-Color'
   out=img.outputs[0]
   if i==2:
    a=node('NormalMap',-350,-320);a.inputs[0].default_value=.53;link(out,a.inputs[1]);out=a.outputs[0]
   link(out,P[channel])
 elif micro:
  tex=node('TexCoord',-1070,-300);noise=node('TexNoise',-795,-280);noise.inputs['Scale'].default_value=micro;noise.inputs['Detail'].default_value=3.2
  link(tex.outputs['Object'],noise.inputs[0]);a=node('Bump',-270,-330);a.inputs['Strength'].default_value=.24;a.inputs['Distance'].default_value=min(.002,.075/micro)
  link(noise.outputs[0],a.inputs['Height']);link(a.outputs[0],P['Normal'])
  ramp=node('ValToRGB',-492,-41)
  for i,v in enumerate([-.22,.18]):
   x=min(1,max(.03,rough+v));ramp.color_ramp.elements[i].color=(x,x,x,1)
  link(noise.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],P['Roughness'])
 return m
paint('Oak','ad8662',surface='white_oak_veneer');paint('Lime','ebdfc8',surface='white_plaster_02')
for k,c,r,m,f in [('Brass','c8a16b',.31,.87,240),('Tin','99a6a6',.38,.81,164),('Enamel','274740',.25,.12,85),('Clay','af7556',.58,0,73),('Ash','e7ddc8',.34,.08,250),('Nickel','d4d5cc',.25,.97,86),('Wine','64302e',.33,.05,93),('Soot','292a2d',.36,.44,101),('Rubber','222227',.67,0,150),('Grout','8c857a',.69,0,91),('Kraft','b38a5d',.7,0,493),('Ivory','f4e5cb',.74,0,670),('Tooth','e5d2aa',.64,0,750),('Water','23352e',.11,.51,31),('Slate','565f65',.39,.05,53),('Body','d7d2c6',.49,0,0),('Coat','476270',.72,0,331),('Denim','303643',.7,0,301),('Cuff','253947',.71,0,0)]:
 paint(k,c,r,m,f)
paint('Milk','ffdda5',glow=5);paint('Leaf','31633c',.53,0,488,petal=True);paint('Petal','ff9977',.49,0,705,petal=True)
for k,c in enumerate('193f4b 819596 c18c3d 9e3624 383940 a1523f 213551 a2a68d eddfc5 773834 47736e d27237 2c3028 b9c6cb 3b5263 e6b757'.split()):paint('Cloth%02d'%k,c,.57,0,520)
class Geometry:
 def __init__(self):
  self.v=[];self.f=[];self.index=[];self.slots=[];self.shade=[];self.colors=[]
 def points(self,pts,colors=None):
  i=len(self.v);self.v.extend(pts);self.colors.extend(colors or [(1,1,1,1)]*len(pts));return i
 def face(self,m,f,smooth=False):
  if m not in self.slots:self.slots.append(m)
  self.f.append(f);self.index.append(self.slots.index(m));self.shade.append(smooth)
 def box(self,m,x,y,z,w,d,h,rz=0):
  i=self.points([(x+a*cos(rz)-v*sin(rz),y+v*cos(rz)+a*sin(rz),z+c*h*.5) for c in [-1,1] for a,v in [(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)]])
  for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:self.face(m,tuple(i+a for a in f))
 def grid(self,m,grid,loop=False,caps=False,colors=None):
  n=len(grid[0]);i=self.points([p for row in grid for p in row],colors)
  for j in range(len(grid)-1):
   a=i+j*n
   for t in range(n if loop else n-1):
    u=(t+1)%n;self.face(m,(a+t,a+u,a+u+n,a+t+n),True)
  if loop and caps:
   self.face(m,tuple(i+t for t in reversed(range(n))))
   self.face(m,tuple(i+(len(grid)-1)*n+t for t in range(n)))
 def round(self,m,x,y,z,profile,n=32,cap=True):
  self.grid(m,[[(x+r*cos(i*T/n),y+r*sin(i*T/n),z+h) for i in range(n)] for r,h in profile],True,cap)
 def pipe(self,m,path,r,n=12):
  path=list(map(V,path));rings=[];a=None
  for j,c in enumerate(path):
   axis=(path[min(j+1,len(path)-1)]-path[max(0,j-1)]).normalized()
   if a is None:a=axis.orthogonal()
   side=axis.cross(a).normalized();a=side.cross(axis)
   rr=r[j] if isinstance(r,list) else r
   rings.append([c+rr*(a*cos(i*T/n)+side*sin(i*T/n)) for i in range(n)])
  self.grid(m,rings,True,True)
 def ball(self,m,c,r,n=16,h=10):
  x,y,z=c;a,b0,d=r if type(r)==tuple else (r,r,r)
  self.grid(m,[[(x+a*cos(u*T/n)*cos(v),y+b0*sin(u*T/n)*cos(v),z+d*sin(v)) for u in range(n)] for v in np.linspace(-1.544,1.544,h)],True,True)
 def save(self,name,bv=0,ver='v01',src='KOD',pitch=1.2):
  mesh=b.data.meshes.new(name);mesh.from_pydata(self.v,[],self.f)
  for m in self.slots:mesh.materials.append(materials[m])
  mesh.polygons.foreach_set('material_index',np.array(self.index,dtype=np.int32))
  mesh.polygons.foreach_set('use_smooth',np.array(self.shade,dtype=bool))
  if 'Petal' in self.slots or 'Leaf' in self.slots:
   attr=mesh.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='POINT')
   attr.data.foreach_set('color',np.asarray(self.colors,dtype='f').ravel())
  mesh.update()
  if not ('Petal' in self.slots or 'Leaf' in self.slots):
   uv=mesh.uv_layers.new(name='Metric');p=np.array(self.v);co=[]
   for f in mesh.polygons:
    axis=int(np.argmax(np.abs(f.normal)))
    axes=[[1,2],[0,2],[0,1]][axis]
    if name.startswith('Bay') and axis==1 and f.area>.19:axes=[2,0]
    for i in f.vertices:co.extend([p[i,axes[0]]/pitch,p[i,axes[1]]/pitch])
   uv.data.foreach_set('uv',np.array(co,dtype='f'))
  obj=b.data.objects.new(name,mesh);sc.collection.objects.link(obj)
  if bv:
   b.context.view_layer.objects.active=obj
   be=obj.modifiers.new('Manufactured radii','BEVEL');be.width=bv;be.segments=3;be.limit_method='ANGLE';be.angle_limit=.59;be.harden_normals=True;be.use_clamp_overlap=False
   b.ops.object.modifier_apply(modifier=be.name)
   be=obj.modifiers.new('Broad faces','WEIGHTED_NORMAL');be.keep_sharp=True;b.ops.object.modifier_apply(modifier=be.name)
  register(obj,name,ver,src)
def register(o,name,ver,src):
 o.asset_mark();o['version']=ver;o['source']=src;o.data['version']=ver
 o.asset_data.description=name+' / '+ver+' / '+src;o.asset_data.author='KingofDelivery'
 count=len(record);o.location=((count%9)*2,(count//9)*3,0)
 o.data.name=name
 xyz=[v.co[:] for v in o.data.vertices];size=np.ptp(np.array(xyz),axis=0)
 record.append([name,ver,'Components/ShopKit.blend',name,src,*['%.5f'%v for v in size],sum(len(f.vertices)-2 for f in o.data.polygons),len(o.data.materials)])
def vendor():
 for supplier,vv,keys in [('B_SH003','v03',['AmberPair','SeaBowl','RibbedCarafe']),('C_Delivery','v02',['Cup_Lite','Bag_Lite'])]:
  for part in keys:
   src=next((ROOT.parent/'AI_Tasks'/supplier/(supplier+'_'+vv)/'FBX').glob('*_'+part+'_'+vv+'.fbx'))
   b.ops.object.select_all(action='DESELECT');b.ops.import_scene.fbx(filepath=str(src),use_anim=False)
   meshes=[o for o in b.context.selected_objects if o.type=='MESH']
   assert len(meshes)==1,(part,meshes)
   o=meshes[0];me=o.data;me.transform(o.matrix_world);o.parent=None;o.matrix_world=Matrix.Identity(4)
   xyz=np.array([v.co[:] for v in me.vertices]);base=(xyz.min(axis=0)+xyz.max(axis=0))/2;base[2]=xyz[:,2].min()
   for v in me.vertices:v.co-=V(base)
   o.name=src.stem;register(o,src.stem,vv,str(src.relative_to(ROOT.parent)));print('FBX',record[-1],[(a.name,tuple(round(c,2) for c in a.diffuse_color)) for a in me.materials],flush=True)
vendor()
for script in ['people','books','botany','joinery']:
 f=ROOT/'Source'/(script+'.py')
 exec(compile(f.read_text(),str(f),'exec'))
with (ROOT/'Registry.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('id version library mesh source width_m depth_m height_m triangles slots'.split());w.writerows(record)
for i in b.data.images:
 if i.source=='FILE':i.pack();i.filepath='//Surfaces/'+Path(i.filepath).name
b.ops.wm.save_as_mainfile(filepath=str(ROOT/'ShopKit.blend'),compress=True,relative_remap=False)
