from pathlib import Path
import bpy as b,math,random,csv,json,sys
from math import sin,cos,pi,sqrt
from mathutils import Vector
R=Path(__file__).resolve().parents[1];D=b.data
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
S=b.context.scene;S.unit_settings.system='METRIC'
def collection(name):
 c=D.collections.new(name);S.collection.children.link(c);return c
near=collection('01 | Near');masters=collection('02 | Lite')
with D.libraries.load(str(R.parent/'C_Delivery_v01/CDL_v01_Assets.blend')) as (src,dst):dst.objects=list(src.objects)
srcmat={}
for o in dst.objects:
 near.objects.link(o);o.name=o.name.replace('_v01','_Near_v02');o.data.name=o.name
 for m in o.data.materials:srcmat[m.name.split('_')[2]]=m
def img(n):
 name=n+'.png';i=D.images.get(name)
 if not i:
  i=D.images.load(str(R/'Layers'/name));i.pack();i.filepath='//Layers/'+name
  if n.startswith('Dew'):i.colorspace_settings.name='Non-Color'
 return i
def surface(k,lite):
 origin='Tea' if lite and k=='Dew' else k
 m=srcmat[origin].copy();m.name='M_CDL_'+k+('_Lite' if lite else '_Near')+'_v02'
 n=m.node_tree.nodes;link=m.node_tree.links.new;sh=n['Principled BSDF']
 if k in ['Pulp','Kraft']:
  if lite:next(t for t in n if t.type=='TEX_IMAGE').image=img(k+'_Lite')
  return m
 if origin not in ['Bag','Film','Ticket','Tea']:return m
 for t in list(n):
  if t.type=='TEX_IMAGE':n.remove(t)
 suffix='_Lite' if lite and origin!='Ticket' else ''
 def tex(name,j,tag):
  t=n.new('ShaderNodeTexImage');t.location=(-1550,710-345*j);t.name=tag;t.label=name;t.image=img(name);return t
 base=tex(origin+'_N01'+suffix,0,'N01_Icon');out=base.outputs[0]
 def layer(name,j,tag):
  nonlocal out
  t=tex(name,j,tag);q=n.new('ShaderNodeMath');q.operation='MULTIPLY';q.name=tag+'_Gate';q.inputs[1].default_value=1 if j<3 else 0;q.location=(-1210,680-345*j)
  link(t.outputs[1],q.inputs[0]);mix=n.new('ShaderNodeMixRGB');mix.location=(-1180+j*207,665-j*160);link(q.outputs[0],mix.inputs[0]);link(out,mix.inputs[1]);link(t.outputs[0],mix.inputs[2]);out=mix.outputs[0]
 layer(origin+'_Text'+suffix,1,'B01_Text')
 if k=='Ticket':
  for j,key in enumerate(json.loads((R/'Bindings.json').read_text()),2):layer('Ticket_'+key+'_Data',j,'B01_Data' if j==2 else key)
 link(out,sh.inputs[0])
 if k=='Dew':
  norm=n.new('ShaderNodeNormalMap');norm.location=(-450,-280);link(tex('Dew_GL_N',3,'Dew N').outputs[0],norm.inputs[1]);link(norm.outputs[0],sh.inputs['Normal']);link(tex('Dew_R',2,'Dew R').outputs[0],sh.inputs['Roughness'])
 return m
N={k:surface(k,False) for k in srcmat};M={k:surface(k,True) for k in srcmat}
for o in near.objects:
 for i,m in enumerate(o.data.materials):o.data.materials[i]=N[m.name.split('_')[2]]
exec((R/'Source/lite.py').read_text())
b.context.view_layer.update()
def ext(o):
 return [(min(v.co[i] for v in o.data.vertices),max(v.co[i] for v in o.data.vertices)) for i in range(3)]
for o in masters.objects:
 other=D.objects[o.name.replace('Lite','Near')]
 if 'Cup' in o.name:
  mats=list(o.data.materials);idx=[p.material_index for p in o.data.polygons]
  order=['Tea','Edge','Film','Dew']
  for i,k in enumerate(order):o.data.materials[i]=M[k]
  for p,j in zip(o.data.polygons,idx):p.material_index=order.index(mats[j].name.split('_')[2])
 if 'Bag' in o.name or 'Ticket' in o.name:
  for i,((a,h),(x,y)) in enumerate(zip(ext(o),ext(other))):
   for v in o.data.vertices:v.co[i]=x+(v.co[i]-a)*(y-x)/(h-a)
 o.data.update();o.asset_mark()
b.context.view_layer.update()
for o in list(near.objects)+list(masters.objects):
 for c in (near,masters):c.hide_viewport=False
 o.select_set(True);b.context.view_layer.objects.active=o
 b.ops.export_scene.fbx(filepath=str(R/'FBX'/(o.name+'.fbx')),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_scale_options='FBX_SCALE_UNITS',use_triangles=True,bake_anim=False,path_mode='RELATIVE')
 o.select_set(False)
for c in [near,masters]:
 for o in list(c.objects):
  a=D.collections.new(o.name);c.children.link(a);c.objects.unlink(o);a.objects.link(o)
  a.hide_render=a.hide_viewport='Bag' not in o.name
  if 'Ticket' in o.name:
   o['Data gates']='036_1206, 036_0906, 037_1207, 037_0907 in material. One active only.'
 masters.hide_render=masters.hide_viewport=True
D.orphans_purge(do_recursive=True)
for im in D.images:
 if im.name.startswith('T_CDL_'):im.filepath='//../C_Delivery_v01/Textures/'+im.name
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  r=a.spaces.active.region_3d;r.view_location=(0,0,.18);r.view_distance=.75;r.view_rotation=(.79335,.60876,0,0);a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='TEXTURE'
b.ops.wm.save_as_mainfile(filepath=str(R/'CDL_Assets_v02.blend'),relative_remap=False)
