"""Prepare real-scale CC0 assets for linked reuse from the verified glTF cache."""
import bpy as b,json,math,sys,os,numpy as np
from pathlib import Path
from mathutils import Matrix,Vector as V
R=Path(__file__).resolve().parents[1];D=Path(os.getenv('PH_ROOT',R/'Cache'))
def fresh():
 b.ops.wm.read_factory_settings(use_empty=True);b.context.preferences.filepaths.save_version=0
assets=json.loads((R/'Data/Library.json').read_text());index={}
for typ in ['Stock','Planting']:
 fresh()
 for k,row in assets.items():
  if not row['model'] or (k.startswith(('shrub','potted','flower','grass','periwinkle','weed')))!=(typ=='Planting'):continue
  f=D/'models'/k/(k+'.gltf')
  prev=set(b.data.objects);b.ops.import_scene.gltf(filepath=str(f),import_pack_images=True)
  items=set(b.data.objects)-prev
  group=sorted([o for o in items if o.type=='MESH'],key=lambda o:o.name)
  if k.startswith(('potted_','power_box','metal_toolbox','metal_trash_can')):
   b.ops.object.select_all(action='DESELECT')
   for o in group:o.select_set(True)
   b.context.view_layer.objects.active=group[0]
   b.ops.object.join();group=group[:1];group[0].name=k
  for j,o in enumerate(group):
   b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o
   mat=o.matrix_world.copy();o.data=o.data.copy();m=o.data
   original=len(m.polygons)
   limit=18500 if k.startswith('potted')else 9500 if k.startswith(('shrub','flower','cardboard','metal')) else 6500 if k.startswith(('plastic','bananas','periwinkle','power')) else 4600
   if original>limit*1.32:
    mod=o.modifiers.new('Street LOD','DECIMATE');mod.ratio=max(.072,limit/original);mod.use_collapse_triangulate=True
    b.ops.object.modifier_apply(modifier=mod.name)
   m=o.data;m.transform(mat)
   p=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',p);p=p.reshape(-1,3)
   lo=p.min(0);hi=p.max(0);u,v,_=(lo+hi)/2
   if typ=='Planting':
    base=p[p[:,2]<lo[2]+(hi[2]-lo[2])*.054]
    u,v,_=(base.min(0)+base.max(0))/2
   m.transform(Matrix.Translation((-u,-v,-lo[2])))
   key=k+(f'_{j}' if len(group)>1 else '')
   m.name='SM_P23_'+key;m.asset_mark();m.use_fake_user=True
   index[key]=dict(source=k,original=o.name,dims=(hi-lo).round(4).tolist(),faces=len(m.polygons),before=original,library=typ)
   o.name='P23 '+key;o.parent=None;o.matrix_world=Matrix.Translation(((len(index)%8)*3,(len(index)//8)*3,0));o.asset_mark()
  for o in list(b.data.objects):
   if o not in group and o not in prev:b.data.objects.remove(o,do_unlink=True)
 for i in b.data.images:
  if i.source=='FILE' and i.users>0 and not i.packed_file:i.pack()
 b.ops.wm.save_as_mainfile(filepath=str(R/'Parts'/(typ+'.blend')),compress=True)
 print('READY',typ,len(index),flush=True)
(R/'Data/Assets.json').write_text(json.dumps(index,indent=1,ensure_ascii=False))
