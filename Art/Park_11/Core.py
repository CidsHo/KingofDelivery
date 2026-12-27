"""KingofDelivery / P11 Offices. Blender 4.3.2, metres. Rebuild from factory startup."""
import sys,json,bpy as b,random,math,csv
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector as V,Matrix as M
R=Path(__file__).resolve().parent
isB=sku=='B'
cx,depth,floors,level=(29,30,22,12) if isB else (-61,28,15,9)
cy=15+depth/2
top=5.4+3.6*(floors-1)
def elev(k):return 0. if k==1 else round(5.4+(k-2)*3.6,2)
def address(k,side):return sku+f'{k:02d}'+('01' if side<0 else '02')

b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;db=b.data
s.name='P11 '+sku;s.unit_settings.system='METRIC';s.render.engine='CYCLES'
s.render.threads_mode='FIXED';s.render.threads=1;s.render.resolution_percentage=100
s.render.resolution_x=552;s.render.resolution_y=345;s.render.image_settings.file_format='PNG'
s.cycles.samples=2;s.cycles.max_bounces=4;s.cycles.glossy_bounces=2;s.cycles.diffuse_bounces=2
s.cycles.use_denoising=False;s.cycles.sample_clamp_indirect=4
s.world=db.worlds.new(sku+' inspection');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.77,.83,1.,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.7
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.45
b.context.preferences.filepaths.save_version=0
rng=random.Random(120861)
U=rng.uniform;choice=rng.choice
main=db.collections.new('P11 '+sku+' Tower')
s.collection.children.link(main)
def group(n):
 global col
 col=db.collections.new(sku+' '+n);main.children.link(col)
def dot(name,data=None):
 o=db.objects.new(sku+' '+name,data);col.objects.link(o);o.parent=base
 return o
root=base=None;group('00 Controls')
root=dot('Anchor');root.name='CTRL '+sku;root.empty_display_size=.08
base=root
for key,val,lo,hi,desc in [('Night',0.,0,1,'Day 0 / night 1'),('Interior',1.,0,1,'Lobby and tenant circuits'),('Sign',1.,0,1,'Signage'),('Floor',level,2,floors,'Streamed tenant floor')]:
 root[key]=val;root.id_properties_ui(key).update(min=lo,max=hi,description=desc)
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
char=mat('Graphite','222322',.44,.32)
pine=mat('Accent metal','244960' if isB else '6c3829',.37,.24,58)
bronze=mat('Brushed trim','a9bcc2' if isB else 'b59363',.35,.79,184,(1,1,.18))
stone=mat('Fascia','203b54' if isB else '674235',.38,.09,5,(1.5,.62,11),.46)
ecru=mat('Travertine','d6c9b6',.49,0,7,(2,1.1,13))
plaster=mat('Wall','c4cfd1' if isB else 'e9d4bf',.71,0,35)
walnut=mat('Smoked timber','6d4229',.48,0,49,(.068,1,1),.49)
maple=mat('Maple boards','bf8856',.46,0,63,(.079,1,1),.41)
veneer=mat('Walnut fins','935c37',.4,0,54,(1,1,.053),.48)
clay=mat('Lacquered brick','a63e28',.4,.11,72)
textile=mat('Burnt sienna','a65136',.86,0,192)
glass=mat('Low iron','b8e0e7',.12,.64,alpha=.113)
rub=mat('Heel marks','674737',.82,alpha=.39)
patina=mat('Rubbed edge','cfab82',.6,.29,alpha=.57)
warm=mat('Shelf lip','ceebff' if isB else 'ffdb9e',.25,emit=3.1)
bulb=mat('Lamp','e1f7ff' if isB else 'ffedcf',.3,emit=12)
logo=mat('Opal sign','dcfcff' if isB else 'ffdfac',.3,emit=4.3,fac='Sign')
signal=mat('Signal','14c6d5' if isB else 'f5895e',.31,emit=1.87,fac='Sign')
book=[mat('Stock '+str(i),h,.67) for i,h in enumerate('f6eed9 d0b88a a9663f cc4930 732b24 355249 88a78f afc0c8 25364b 4d728b f1a432 e0b99a 373431 804760 9f997e 723a27'.split())]
milk=book[0];kraft=book[1];ink=book[12]
leaf=[mat('Leaf '+str(j),h,.39) for j,h in enumerate(['1f392a','517042','86904e','2e5030'])]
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
 li=db.lights.new(sku+' '+n,'AREA');li.color=(.86,.938,1.) if isB else color;li.shape='RECTANGLE';li.size=w;li.size_y=d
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
def indoor_tree(x,y,z,r=.225,height=1.28):
 tube('Glazed planter',x,y,z+.853*r,r*.788,1.706*r,ecru,r,.003,32)
 tube('Soil',x,y,z+1.707*r,.948*r,.006,ink,k=26)
 p=Batch()
 for j in range(24):
  a=j*2.4;L=U(.35,1.08)*height;w=U(.18,.42)*r
  d=U(.54,1.54)*r
  def arr(t,i):
   b=.27*d+d*t*t;u=w*i*sin(pi*t)**.73
   return (b*cos(a)-u*sin(a),b*sin(a)+u*cos(a),L*(1.65*t-.84*t*t)+abs(u)*.4)
  f=[]
  for t in range(7):
   for i in [0,1]:
    h=t*3+i;f.append((h,h+1,h+4,h+3))
  p.add([arr(t/7,i) for t in range(8) for i in [-1,0,1]],f,choice(leaf))
 put('Indoor foliage',p.end('Indoor foliage'),x,y,z+1.704*r)

def built(n):
 p=R/(n+'.py')
 exec(compile(p.read_text(),str(p),'exec'),globals())
# Hybrid daylight facade. Active windows are transparent. Only non-selected floors use proxy infill.
copy=json.loads((R/'Copy.json').read_text())[sku]
font=db.fonts.load(str(R/'Towers.otf'));font.pack()
textgroups={}
def text(name,body,x,y,z,h,m=logo,theta=0):
 if base.name not in textgroups:
  c=db.collections.new('P11 '+sku+' | Type '+('Ground' if base==root else 'Floor'))
  main.children.link(c);textgroups[base.name]=c
 t=db.curves.new(sku+' '+name,'FONT')
 t.font=font;t.body=body;t.size=h;t.align_x='CENTER';t.align_y='CENTER';t.extrude=.0015;t.resolution_u=3
 t.materials.append(m)
 o=db.objects.new(sku+' '+name,t);textgroups[base.name].objects.link(o);o.parent=base
 o.rotation_euler=(pi/2,0,theta);o.location=(cx+x,y,z)
 return o
def sign(key,x,y,z,h,m=logo,facing=0):
 for i,body in enumerate(copy[key]):
  o=text(key+(' EN' if i else ' ZH'),body,x,y,z+h*(-.354 if i else .23),h*(.52 if i else 1.),m,facing)
  o['Key']=sku+'.'+key+('.en' if i else '.zh')
def visible(o,k,active):
 expr=('f!=' if active else 'f==')+str(k)
 for prop in ['hide_render','hide_viewport']:bind(o,prop,expr,'Floor')
 return o
nickel=mat('Steel','b1b6b8',.26,.79,53,(1,1,.07))
ash=mat('Oak','bc8557',.44,0,54,(.08,1,1))
terra=mat('Lounge wool','336673' if isB else 'a7513c',.81,0,163)
shade=mat('Anthracite','20262c',.51,.07)
cream=mat('Worktops','e3dfd6',.36)
steel=mat('Chassis','53616a',.32,.61)
seat=mat('Black synthetic','353a3d',.56,0,87)
dust=mat('Tracked floor','674b34',.62,alpha=.32)
carpet=mat('Low pile','777f81' if isB else '938578',.85,0,91)
vellum=mat('Paper','fffbdf',.74)
band=mat('Rounded horizontal bands','f2efe6' if isB else 'd5c9b8',.29,.29,14)
pane=mat('Inside vision glazing','7699b0' if isB else '9eb4b1',.1,.78,alpha=.21)
frame=mat('Mullion','394b54' if isB else '645448',.29,.79)
blueprint=mat('Desk screen','356185',.28,.31,emit=.531)
leaves=[mat('Night zone '+str(i),v,.203,.315,emit=p,fac='Night') for i,(v,p) in enumerate([('ffcc92',1.9),('ffdfa3',.8),('b7d4df',1.23),('f4deb9',.475)])]
def rectangle(n,x,y,z,w,d,h,m,bv=0):
 return box(n,x,y,z+h/2,w,d,h,m,bv)
for fn in ('Skin','Desk','CorePlan','Level','Shots'):built(fn)
# Freeze curve silhouettes for reliable extents when appended in a larger world.
b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
frozen=[]
for o in list(s.objects):
 if o.type=='CURVE':frozen.append((o,db.meshes.new_from_object(o.evaluated_get(dg))))
for o,data in frozen:
 owner=o.users_collection[0];old=o.name;parent=o.parent;matrix=o.matrix_basis.copy()
 db.objects.remove(o,do_unlink=True)
 ob=db.objects.new(old,data);ob.parent=parent;owner.objects.link(ob);ob.matrix_basis=matrix
built('check')
verify()
b.ops.wm.save_as_mainfile(filepath=str(R/(sku+'.blend')),compress=True)
