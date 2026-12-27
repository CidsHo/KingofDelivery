"""KOD architectural kit. Coordinates in metres, +X east, +Y north, Z up."""
import bpy as b,math,sys,csv,random,json
from pathlib import Path
from math import pi,cos,sin,sqrt,atan2
from mathutils import Vector as V,Matrix as Matrix3
s=b.context.scene
b.context.preferences.filepaths.save_version=0
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene
s.name='P15 '+TAG;s.unit_settings.system='METRIC'
s.render.engine='CYCLES';s.render.resolution_x=1440;s.render.resolution_y=864;s.render.resolution_percentage=65
s.render.image_settings.file_format='PNG'
s.cycles.samples=12;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new(TAG+' sky');s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.54,.75,1,1)
s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.58
s.frame_start=0;s.frame_end=1440;s.frame_set(660)
root=b.data.collections.new('KOD '+TAG);s.collection.children.link(root)
pref='P15 '+TAG+' '
def group(n):
 global col
 col=b.data.collections.new(pref+n);root.children.link(col);return col
def obj(n,data,loc=(0,0,0),c=None):
 o=b.data.objects.new(pref+n,data);(col if c is None else c).objects.link(o);o.location=loc;return o
group('00 Controls')
ctrl=obj('Switches',None);ctrl.empty_display_size=.04
ctrl['Text']=1.;ctrl.id_properties_ui('Text').update(min=0,max=1)
for key,stops in [('Night',[(0,1),(335,1),(435,0),(1005,0),(1107,1),(1440,1)]),('Service',[(0,.72),(60,.4),(305,.4),(324,1),(1428,1),(1440,.72)])]:
 for t,vv in stops:
  ctrl[key]=float(vv);ctrl.keyframe_insert(data_path='["'+key+'"]',frame=t)
for fc in ctrl.animation_data.action.fcurves:
 for key in fc.keyframe_points:key.interpolation='LINEAR'
def bind(thing,prop,key,expr):
 drv=thing.driver_add(prop).driver
 v=drv.variables.new();v.name='u';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["'+key+'"]'
 drv.expression=expr
def rgb(h):return tuple((u/255)**2.2 for u in bytes.fromhex(h))+(1,)
def mat(n,h,rough=.5,metal=0,grain=0,em=0,glass=0,tile=None):
 m=b.data.materials.new(pref+n);m.use_nodes=True;m.diffuse_color=rgb(h)
 ns=m.node_tree.nodes;link=m.node_tree.links.new;p=ns['Principled BSDF'];inp=p.inputs
 inp['Base Color'].default_value=rgb(h);inp['Metallic'].default_value=metal;inp['Roughness'].default_value=rough
 if grain or tile:
  tx=ns.new('ShaderNodeTexCoord');noise=ns.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=abs(grain) or 26;noise.inputs['Detail'].default_value=4.7
  xyz=tx.outputs['Object']
  if grain<0:
   v=ns.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(.15,5,11);link(xyz,v.inputs[0]);xyz=v.outputs[0]
  link(xyz,noise.inputs[0])
  ramp=ns.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.22;ramp.color_ramp.elements[1].position=.76
  for e,k in zip(ramp.color_ramp.elements,[.64,1.17]):e.color=tuple(x*k for x in rgb(h)[:3])+(1,)
  link(noise.outputs['Fac'],ramp.inputs[0]);base=ramp.outputs[0]
  bump=ns.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.0008 if metal else .0018;bump.inputs['Strength'].default_value=.28;link(noise.outputs['Fac'],bump.inputs['Height'])
  if tile:
   size=tile;brick=ns.new('ShaderNodeTexBrick');brick.offset=0;link(tx.outputs['Object'],brick.inputs[0])
   brick.inputs['Scale'].default_value=1;brick.inputs['Brick Width'].default_value=size;brick.inputs['Row Height'].default_value=size*.6666667;brick.inputs['Mortar Size'].default_value=.0026
   brick.inputs['Mortar Smooth'].default_value=.001;brick.inputs['Color1'].default_value=(.91,.91,.9,1);brick.inputs['Color2'].default_value=(1,1,1,1);brick.inputs['Mortar'].default_value=(.3,.29,.27,1)
   mix=ns.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1;link(base,mix.inputs[1]);link(brick.outputs[0],mix.inputs[2]);base=mix.outputs[0]
   bump2=ns.new('ShaderNodeBump');bump2.inputs['Distance'].default_value=.0011;bump2.inputs['Strength'].default_value=.37;link(brick.outputs[0],bump2.inputs['Height']);link(bump.outputs[0],bump2.inputs['Normal']);bump=bump2
  link(base,inp['Base Color']);link(bump.outputs[0],inp['Normal'])
 if em:
  inp['Emission Color'].default_value=rgb(h)
  if isinstance(em,tuple):bind(inp['Emission Strength'],'default_value',*em)
  else:inp['Emission Strength'].default_value=em
 if glass:
  t=ns.new('ShaderNodeBsdfTransparent');mix=ns.new('ShaderNodeMixShader');mix.inputs[0].default_value=glass;link(p.outputs[0],mix.inputs[1]);link(t.outputs[0],mix.inputs[2]);link(mix.outputs[0],ns['Material Output'].inputs[0])
 return m
zinc=mat('Brushed stainless','a4aaac',.29,.75,-35)
steel=mat('Satin graphite','3d4a4f',.34,.59,-25)
black=mat('Rubber','191e22',.6,0,21)
ink=mat('Dark enamel','16282f',.31,.22,6)
green=mat('Jade','08796f',.34,.24,14)
teal=mat('Celadon','66b0a1',.33,.22)
pearl=mat('Warm enamel','e1e2da',.34,.16,17)
cream=mat('Ivory slab','cec7b7',.53,0,5)
pave=mat('Granite grout','a7a8a4',.33,.16,53,tile=.9)
deep=mat('Flamed basalt','515656',.53,.18,46,tile=.72)
oak=mat('Ash batten','a5754b',.51,0,-5)
brass=mat('Champagne','be9c69',.31,.61,-17)
safety=mat('Tactile yellow','e2aa40',.45,.11,38)
glass=mat('Laminated','749b9e',.13,.66,glass=.82)
glo=mat('Diffuser','fff5db',.3,0,0,('Service','6.7*u'))
warm=mat('Warm edge','ffd696',.34,0,0,('Night','.45+5.8*u'))
lit=mat('Letter','fbfff7',.43,0,0,1.05)
gold=mat('Highlight','ffce63',.38,0,0,1.1)
pin=mat('Go','54ffc6',.24,0,0,2.8)
red=mat('Stop','de543c',.35,0,0,.38)
verts=[];faces=[];mats=[];pal={}
def geom(v,f,m):
 ix=pal.setdefault(m,len(pal));t=len(verts);verts.extend(v);faces.extend([tuple(i+t for i in q) for q in f]);mats.extend([ix]*len(f))
cube=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(x,y,z,w,d,h,m,ang=0):
 a=cos(ang)*w*.5;b1=sin(ang)*w*.5;c=-sin(ang)*d*.5;d1=cos(ang)*d*.5
 geom([(x+i*a+j*c,y+i*b1+j*d1,z+k*h*.5) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],cube,m)
def tube(a,c,r,m,n=10,r2=None):
 a=V(a);c=V(c);v=(c-a).normalized();u=v.orthogonal().normalized();w=v.cross(u)
 geom([p+k*(u*cos(i*2*pi/n)+w*sin(i*2*pi/n)) for p,k in [(a,r),(c,r if r2==None else r2)] for i in range(n)],[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,n+i) for i in range(n)],m)
def post(x,y,z,h,r,m,n=12):tube((x,y,z),(x,y,z+h),r,m,n)
def beam(x1,y1,z1,x2,y2,z2,w,h,m):
 v=V((x2-x1,y2-y1,0));u=v.normalized();r=V((-u.y,u.x,0))*w*.5
 geom([V((x,y,z+t*h*.5))+r*i for t in [-1,1] for x,y,z,i in [(x1,y1,z1,-1),(x2,y2,z2,-1),(x2,y2,z2,1),(x1,y1,z1,1)]],cube,m)
def make(n):
 me=b.data.meshes.new(pref+n);me.from_pydata(verts,[],faces)
 for m in pal:me.materials.append(m)
 me.polygons.foreach_set('material_index',mats);me.update()
 verts.clear();faces.clear();mats.clear();pal.clear();return me
def flush(n,bev=0):
 if not verts:return
 o=obj(n,make(n))
 if bev:
  mod=o.modifiers.new('Softened edge','BEVEL');mod.width=bev;mod.segments=2;mod.harden_normals=True
 return o
def light(x,y,z,w,d,e,colr=(1,.909,.79),mode='Service'):
 d0=b.data.lights.new(pref+'Area','AREA');d0.shape='RECTANGLE';d0.size=w;d0.size_y=d;d0.energy=e;d0.color=colr
 if mode:bind(d0,'energy',mode,str(e)+'*u')
 return obj('Practical',d0,(x,y,z))
codes=list(csv.DictReader((R/'Type/Copy.csv').open(encoding='utf-8-sig')))
copy={r['Key']:r for r in codes}
font=b.data.fonts.load(str(R/'Type/Transit.otf'));font.pack();font.filepath='//Transit.otf'
def textface(key,lang,x,y,z,face,size,m=lit):
 # face points toward the reader. The text's local X is screen right.
 nx,ny=face
 t=b.data.curves.new(pref+key+' '+lang,'FONT');t.body=copy[key][lang];t.font=font;t.align_x='CENTER';t.align_y='CENTER';t.size=size;t.resolution_u=4;t.materials.append(m)
 o=obj(key+' '+lang,t,(x,y,z));o.rotation_euler=Matrix3(((-ny,0,nx),(nx,0,ny),(0,1,0))).to_euler()
 o['Key']=key;o['Lang']=lang
 bind(o,'hide_render','Text','u<0.5');return o
def pair(key,x,y,z,face,size,m=lit):
 textface(key,'zh',x,y,z+size*.16,face,size,m);textface(key,'en',x,y,z-size*.35,face,size*.54,m)
def board(key,x,y,z,face,w,h,sz,accent=green):
 nx,ny=face
 def slab(a,c,z,l,d,hh,ma):box(x-ny*a+nx*c,y+nx*a+ny*c,z,l,d,hh,ma,atan2(nx,-ny))
 slab(0,0,z,w,.097,h,ink);slab(0,.052,z-h*.464,w,.009,.042,accent)
 for i in [-1,1]:slab(i*w*.371,0,(z+h*.5+ceil)*.5,.022,.022,abs(ceil-z-h*.5),steel)
 pair(key,x+nx*.056,y+ny*.056,z,face,sz)
def cameras(data,c=None):
 if c is None:c=group('90 Cameras')
 for k,p,q,lens,shift in data:
  d=b.data.cameras.new(k);d.lens=lens;d.clip_start=.025;d.clip_end=1200;d.shift_y=shift
  o=obj(k,d,p,c);o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
  if s.camera is None:s.camera=o
def save():
 assert not verts
 s.frame_set(660);b.context.view_layer.update();b.data.orphans_purge(do_recursive=True)
 b.ops.wm.save_as_mainfile(filepath=str(R/'Blocks'/(TAG+'.blend')),compress=True)
 print('BUILT',TAG,len(s.objects),flush=True)
