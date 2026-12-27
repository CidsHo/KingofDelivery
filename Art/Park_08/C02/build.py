"""KingofDelivery / P08 C02. Blender 4.3.2, metres. Rebuild from factory startup."""
import bpy as b,random,math,csv
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector as V,Matrix as M
R=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;db=b.data
s.name='P08 C02';s.unit_settings.system='METRIC';s.render.engine='CYCLES'
s.render.threads_mode='FIXED';s.render.threads=1;s.render.resolution_percentage=100
s.render.resolution_x=752;s.render.resolution_y=470;s.render.image_settings.file_format='PNG'
s.cycles.samples=6;s.cycles.max_bounces=4;s.cycles.glossy_bounces=2;s.cycles.diffuse_bounces=2
s.cycles.use_denoising=False;s.cycles.sample_clamp_indirect=4
s.world=db.worlds.new('C02 inspection');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.77,.83,1.,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.45
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.28
b.context.preferences.filepaths.save_version=0
rng=random.Random(120861)
U=rng.uniform;choice=rng.choice
main=db.collections.new('C02 Bookstore')
s.collection.children.link(main)
def group(n):
 global col
 col=db.collections.new('C02 '+n);main.children.link(col)
def dot(name,data=None):
 o=db.objects.new('C02 '+name,data);col.objects.link(o);o.parent=root
 return o
root=None;group('00 Controls')
root=dot('Anchor');root.name='C02';root.empty_display_size=.08
for key,val,desc in [('Closed',0.,'0 open / 1 fully lowered'),('Interior',1.,'Interior fixtures and display cases'),('Sign',1.,'Exterior logo and lintel')]:
 root[key]=val;root.id_properties_ui(key).update(min=0,max=1,description=desc)
def bind(target,slot,expr,key='Interior',index=-1):
 d=target.driver_add(slot,index).driver;d.type='SCRIPTED'
 v=d.variables.new();v.type='SINGLE_PROP';v.name='f';v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]'
 d.expression=expr
def rgb(h):return tuple((k/255)**2.2 for k in bytes.fromhex(h))+(1,)
def mat(n,h,r=.53,metal=.0,grain=0,scale=(1,1,1),var=.3,emit=0,fac='Interior',alpha=1.):
 m=db.materials.new('C02 '+n);m.use_nodes=True;c=rgb(h)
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
char=mat('Graphite','222322',.44,.32)
pine=mat('Oxidized steel','22443f',.37,.24,58)
bronze=mat('Champagne trim','b59363',.35,.79,184,(1,1,.18))
stone=mat('Deep serpentine','2b413c',.38,.09,5,(1.5,.62,11),.46)
ecru=mat('Travertine','d6c9b6',.49,0,7,(2,1.1,13))
plaster=mat('Limewash','e6dccc',.71,0,35)
walnut=mat('Smoked timber','6d4229',.48,0,49,(.068,1,1),.49)
maple=mat('Maple boards','bf8856',.46,0,63,(.079,1,1),.41)
veneer=mat('Walnut fins','935c37',.4,0,54,(1,1,.053),.48)
clay=mat('Lacquered brick','a63e28',.4,.11,72)
textile=mat('Burnt sienna','a65136',.86,0,192)
glass=mat('Low iron','b8e0e7',.12,.64,alpha=.113)
rub=mat('Heel marks','674737',.82,alpha=.39)
patina=mat('Rubbed edge','cfab82',.6,.29,alpha=.57)
warm=mat('Shelf lip','ffdb9e',.25,emit=3.1)
bulb=mat('Lamp','ffedcf',.3,emit=12)
logo=mat('Opal sign','ffdfac',.3,emit=4.3,fac='Sign')
signal=mat('Opaline sun','f76530',.31,emit=1.87,fac='Sign')
book=[mat('Stock '+str(i),h,.67) for i,h in enumerate('f6eed9 d0b88a a9663f cc4930 732b24 355249 88a78f afc0c8 25364b 4d728b f1a432 e0b99a 373431 804760 9f997e 723a27'.split())]
milk=book[0];kraft=book[1];ink=book[12]
leaf=[mat('Leaf '+str(j),h,.39) for j,h in enumerate(['1f392a','517042','86904e','2e5030'])]
def mesh(n,p,f,mats,ids=None):
 me=db.meshes.new('C02 '+n);me.from_pydata(p,[],f)
 for m in mats:me.materials.append(m)
 if ids is not None:me.polygons.foreach_set('material_index',ids)
 return me
def put(n,me,x,y,z,bv=0,angle=0):
 o=dot(n,me);o.location=x,y,z;o.rotation_euler.z=angle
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
 cu=db.curves.new('C02 '+n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1;cu.resolution_u=5
 p=cu.splines.new('BEZIER');p.bezier_points.add(len(points)-1)
 for t,x in zip(p.bezier_points,points):t.co=x;t.handle_left_type='AUTO';t.handle_right_type='AUTO'
 cu.materials.append(m)
 return dot(n,cu)
def area(n,x,y,z,w,d,p,direction=(0,0,-1),color=(1,.778,.552),dr='Interior'):
 li=db.lights.new('C02 '+n,'AREA');li.color=color;li.shape='RECTANGLE';li.size=w;li.size_y=d
 bind(li,'energy','f*'+str(p),dr)
 o=dot(n,li);o.location=x,y,z;o.rotation_euler=V(direction).to_track_quat('-Z','Y').to_euler()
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
for name in ['Books','Shell','Fitout','Verify']:
 path=R/(name+'.py');exec(compile(path.read_text(),str(path),'exec'),globals())
# Freeze fine tubular decorations to their evaluated mesh. Curve radius bounds are too loose for aisle QA.
b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
for o in list(s.objects):
 if o.type!='CURVE':continue
 data=db.meshes.new_from_object(o.evaluated_get(dg))
 owner=o.users_collection[0]
 old_name=o.name
 db.objects.remove(o,do_unlink=True)
 ob=db.objects.new(old_name,data);ob.parent=root;owner.objects.link(ob)
verify()
b.ops.wm.save_as_mainfile(filepath=str(R/'C02.blend'),compress=True)
