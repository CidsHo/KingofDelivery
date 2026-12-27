"""P12 Ground. World metres. Rebuild Ground.blend with Blender 4.3.2."""
from pathlib import Path
import json,csv,bpy as b,math,random
from math import sin,cos,pi
from mathutils import Vector as V,Matrix as M
R=Path(__file__).resolve().parent
def built(n):
 p=R/(n+'.py');exec(compile(p.read_text(),str(p),'exec'),globals())
def read(n):return json.loads((R/(n+'.json')).read_text())
plan=read('Plan');copy=read('Copy')
rng=random.Random(12129);U=rng.uniform;choice=rng.choice
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;db=b.data;sku='Ground';cx=0
s.name='P12 Ground';s.unit_settings.system='METRIC';s.render.engine='CYCLES'
s.render.threads_mode='FIXED';s.render.threads=1;s.render.resolution_percentage=100
s.render.resolution_x=572;s.render.resolution_y=357;s.render.image_settings.file_format='PNG'
s.cycles.samples=2;s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1;s.cycles.use_denoising=False
s.world=db.worlds.new('Ground inspection');s.world.use_nodes=True
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
main=db.collections.new('P12 Ground');s.collection.children.link(main)
def group(n):
 global col
 col=db.collections.new('P12 '+n);main.children.link(col)
def dot(n,me=None):
 o=db.objects.new('P12 '+n,me);col.objects.link(o);o.parent=root
 return o
root=None;group('00 Control')
root=dot('Control');root.name='CTRL Ground';root.empty_display_size=.169
for key,val in [('Night',0.),('Interior',1.),('Sign',1.)]:
 root[key]=val;root.id_properties_ui(key).update(min=0,max=1)
def bind(target,slot,expr,key='Interior',index=-1):
 d=target.driver_add(slot,index).driver;d.type='SCRIPTED'
 v=d.variables.new();v.type='SINGLE_PROP';v.name='f';v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]'
 d.expression=expr
def rgb(h):return tuple((k/255)**2.2 for k in bytes.fromhex(h))+(1,)
def mat(n,h,r=.53,metal=.0,grain=0,scale=(1,1,1),var=.3,emit=0,fac='Interior',alpha=1.):
 m=db.materials.new(sku+' '+n);m.use_nodes=True;c=rgb(h)
 N=m.node_tree.nodes;L=m.node_tree.links.new;sh=N.get('Principled BSDF')
 m.diffuse_color=(*c[:3],alpha)
 for key,v in [('Base Color',c),('Roughness',r),('Metallic',metal),('Alpha',alpha)]:sh.inputs[key].default_value=v
 if grain:
  a=N.new('ShaderNodeTexCoord');a.location=-1180,120
  v=N.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.location=-980,120;v.inputs[1].default_value=scale
  tx=N.new('ShaderNodeTexNoise');tx.location=-777,120;tx.inputs['Scale'].default_value=grain
  tx.inputs['Detail'].default_value=3.1;tx.inputs['Distortion'].default_value=.18
  ramp=N.new('ShaderNodeValToRGB');ramp.location=-490,218
  for e,val,u in zip(ramp.color_ramp.elements,[1-var,1+var],[.26,.74]):
   e.color=(*(v*val for v in c[:3]),1);e.position=u
  bm=N.new('ShaderNodeBump');bm.location=-349,-154;bm.inputs['Strength'].default_value=.2;bm.inputs['Distance'].default_value=.0013
  for p,t in [(a.outputs['Object'],v.inputs[0]),(v.outputs[0],tx.inputs[0]),(tx.outputs[0],ramp.inputs[0]),(ramp.outputs[0],sh.inputs[0]),(tx.outputs[0],bm.inputs['Height']),(bm.outputs[0],sh.inputs['Normal'])]:L(p,t)
 if emit:
  sh.inputs['Emission Color'].default_value=c;m.cycles.emission_sampling='NONE'
  bind(sh.inputs['Emission Strength'],'default_value',f'f*{emit}',fac)
 return m
def mesh(n,p,f,mats,ids=None):
 me=db.meshes.new(sku+' '+n);me.from_pydata(p,[],f)
 for m in mats:me.materials.append(m)
 if ids is not None:me.polygons.foreach_set('material_index',ids)
 return me
def put(n,me,x,y,z,bv=0,angle=0):
 o=dot(n,me);o.location=x+cx,y,z;o.rotation_euler.z=angle
 if bv:
  md=o.modifiers.new('Edge radius','BEVEL');md.width=bv;md.segments=2;md.harden_normals=True
 return o
cache={}
def geom(n,x,y,z,m,k,p,f,bv=0,a=0):
 if k not in cache:cache[k]=mesh(n,p,f,[m])
 return put(n,cache[k],x,y,z,bv,a)
bf=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def pts(w,d,h):return [(x*w/2,y*d/2,z*h/2) for z in [-1,1] for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def box(n,x,y,z,w,d,h,m,bv=0,a=0):
 return geom(n,x,y,z,m,(w,d,h,m),pts(w,d,h),bf,bv,a)
def tube(n,x,y,z,r,h,m,r2=None,bv=0,k=20):
 r2=r2 if r2 is not None else r
 p=[(u*cos(2*pi*i/k),u*sin(2*pi*i/k),v) for u,v in [(r,-h/2),(r2,h/2)] for i in range(k)]
 faces=[tuple(reversed(range(k))),tuple(range(k,2*k))]
 faces.extend((i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k))
 return geom(n,x,y,z,m,('lathe',r,r2,h,k,m),p,faces,bv)
def rod(n,p,q,r,m,k=10):
 a=V(p);d=V(q)-a
 o=tube(n,*(a+.5*d),r,d.length,m,k=k)
 o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
 return o
def arc(n,points,r,m):
 cu=db.curves.new(sku+' '+n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1;cu.resolution_u=5
 p=cu.splines.new('BEZIER');p.bezier_points.add(len(points)-1)
 for t,x in zip(p.bezier_points,points):t.co=x;t.handle_left_type='AUTO';t.handle_right_type='AUTO'
 cu.materials.append(m)
 o=dot(n,cu);o.location.x=cx;return o
def area(n,x,y,z,w,d,p,direction=(0,0,-1),color=(1,.778,.552),dr='Interior'):
 li=db.lights.new(sku+' '+n,'AREA');li.color=color;li.shape='RECTANGLE';li.size=w;li.size_y=d
 bind(li,'energy','f*'+str(p),dr)
 o=dot(n,li);o.location=x+cx,y,z;o.rotation_euler=V(direction).to_track_quat('-Z','Y').to_euler()
 return o
# A book run or artwork is one edit mesh. Keep the four-variable bounding geometry in local coordinates.
class Batch:
 def __init__(self):
  self.v=[];self.f=[];self.i=[];self.m=[]
 def add(self,p,f,mat):
  idx=len(self.v);self.v.extend(p)
  self.f.extend(tuple(i+idx for i in q) for q in f)
  if mat not in self.m:self.m.append(mat)
  self.i.extend([self.m.index(mat)]*len(f))
 def cub(self,x,y,z,w,d,h,m,a=0):
  self.add([(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z+t) for u,v,t in pts(w,d,h)],bf,m)
 def flat(self,y,xz,m):
  self.add([(x,y,z) for x,z in xz],[tuple(range(len(xz)))],m)
 def decal(self,x,y,z,w,h,m):
  self.flat(y,[(x+i*w/2,z+j*h/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],m)
 def disc(self,x,y,z,r,m):
  self.flat(y,[(x+r*cos(2*pi*j/32),z+r*sin(2*pi*j/32)) for j in range(32)],m)
 def end(self,n):return mesh(n,self.v,self.f,self.m,self.i)
def flat(g,x1,y1,x2,y2,z,m):
 if x2-x1>.001 and y2-y1>.001:g.add([(x1,y1,z),(x2,y1,z),(x2,y2,z),(x1,y2,z)],[(0,1,2,3)],m)
def cyl(g,u,v,r,m,r2=None,k=10):
 q=V(u);d=V(v)-q
 a=d.to_track_quat('Z','Y').to_matrix()
 p=[q+d*t+a@V((w*cos(i*pi*2/k),w*sin(i*pi*2/k),0)) for t,w in [(0,r),(1,r if r2 is None else r2)] for i in range(k)]
 f=[tuple(reversed(range(k))),tuple(range(k,2*k))]
 f.extend((i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k))
 g.add([tuple(t) for t in p],f,m)
def paving(n,c1,c2,mortar,w,d,rough):
 m=mat(n,c1,rough,0,53,(1,1,.6),.149)
 nd=m.node_tree.nodes;link=m.node_tree.links.new;bs=nd['Principled BSDF']
 tex=nd.new('ShaderNodeTexBrick');tex.location=-454,642;tex.offset=.5;tex.offset_frequency=2
 for k,v in [('Scale',1),('Color1',rgb(c1)),('Color2',rgb(c2)),('Mortar',rgb(mortar)),('Brick Width',w),('Row Height',d),('Mortar Size',.004),('Mortar Smooth',.045)]:tex.inputs[k].default_value=v
 mix=nd.new('ShaderNodeMixRGB');mix.location=-181,484;mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.343
 link(next(x for x in nd if x.type=='TEX_COORD').outputs['Object'],tex.inputs[0])
 link(tex.outputs['Color'],mix.inputs[1]);link(next(x for x in nd if x.type=='VALTORGB').outputs['Color'],mix.inputs[2]);link(mix.outputs[0],bs.inputs['Base Color'])
 return m
tarmac=mat('Aggregate asphalt','53555a',.827,0,74,(1,1,1),.521)
seal=mat('Bitumen seal','373936',.62,0,43)
white=mat('Worn markings','d6d4c9',.757,0,83,(1,.65,1),.25)
yellow=mat('Road yellow','d5a045',.656,0,62)
granite=mat('Granite curb','b8b6ae',.72,0,58)
iron=mat('Oxide iron','333735',.764,.347,72)
steel=mat('Galvanized steel','787f81',.434,.64,87)
dark=mat('Municipal paint','284043',.44,.29,68)
red=mat('Hydrant','a73327',.49,.138,83)
ochre=mat('Tactile','ccb06f',.71,0,64)
navy=mat('Sign panel','204a54',.46,.16)
chalk=mat('Sign type','f1f1e3',.64,emit=.173,fac='Sign')
lamp=mat('Night lantern','ffe8ba',.34,emit=12.71,fac='Night')
green=mat('Walk','35eba7',.41,emit=2.765,fac='Sign')
stop=mat('Stop','ff4226',.33,emit=2.662,fac='Sign')
amber=mat('Signal dark','774818',.31)
soil=mat('Soil','59452f',.97,0,33,(1,1,1),.491)
wood=mat('Bark','6f5743',.82,0,55,(1,1,.21),.582)
grass=mat('Meadow','617140',.89,0,44,(1,.67,1),.61)
leaves=[mat('Foliage '+str(i),c,.724,0,17,(1,1,1),.247) for i,c in enumerate('29452e 556a32 839039 597841 3c572e 74924a'.split())]
pave=paving('Pedestrian slabs','b8b3a8','c6c0b5','736e64',1,.998,.671)
brick=paving('Park paths','979083','b89472','706657',.628,.269,.729)
edging=paving('Edge courses','87878a','92928e','575751',.637,.33,.714)
cache={}
for name in ('Streets','Civic','Plants','Views'):built(name)
built('check')
verify()
b.ops.wm.save_as_mainfile(filepath=str(R/'Ground.blend'),compress=True)
