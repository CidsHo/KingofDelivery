"""Generate inspectable middle-distance meshes, keeping material links and object-space pivots."""
import bpy as b, math,json,csv,numpy as np,os
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1];s=b.context.scene
assert s.name=='P23 | Street details'
b.context.preferences.filepaths.save_version=0
assets=json.loads((R/'Data/Assets.json').read_text())
counts=json.loads((R/'Data/Counts.json').read_text())['references']
atlas={q['id']:q['triangles'] for q in json.loads((R/'Parts/Atlas.json').read_text())}
def bounds(m):
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v);p=v.reshape(-1,3)
 return np.array([p.min(0),p.max(0)])
b.ops.object.select_all(action='DESELECT')
out={};n=0
for o in list(s.objects):
 k=o.name.removeprefix('SM_P23_')
 if k not in assets or atlas[o.name]<1400:
  b.data.objects.remove(o,do_unlink=True);continue
 src=o.data;old=src.name;box=bounds(src);span=box[1]-box[0];total=atlas[old]
 plant=assets[k]['library']=='Planting'
 ratio=.34 if plant else .438
 o.select_set(True);b.context.view_layer.objects.active=o
 while ratio<.86:
  o.data=src.copy()
  mod=o.modifiers.new('Retain large forms','DECIMATE');mod.ratio=ratio;mod.use_collapse_triangulate=True
  b.ops.object.modifier_apply(modifier=mod.name)
  target=o.data
  if target.validate(verbose=False,clean_customdata=False):print("Repaired",old,flush=True)
  target.update()
  assert not target.validate(verbose=False,clean_customdata=False),old
  d=bounds(target);delta=float((abs(d-box)/np.maximum(.05,span)).max())
  new=len(target.loop_triangles)
  if delta<=.05 and new>0 and len(target.uv_layers)==len(src.uv_layers) and len(target.materials)==len(src.materials):break
  o.data=src;b.data.meshes.remove(target);ratio+=.147
 else:
  b.data.objects.remove(o,do_unlink=True);continue
 low=old+'_LOD1';o.name=target.name=low
 o['Source']=old;o['Triangles']=new;o.asset_data.description=old+' | middle distance'
 o.asset_data.tags.new('LOD1');target.asset_mark()
 o.select_set(False)
 assert new<total and low==target.name==o.name
 out[old]=dict(mesh=low,base=total,lod1=new,instances=counts[k],uv=len(target.uv_layers),boundsMaxRatio=round(delta,6),materials=len(target.materials))
 n+=1
s.name='P23 | Middle distance'
# Unlink unused data, retain only referenced image/material libraries.
for m in list(b.data.meshes):
 if not m.library and not m.users:b.data.meshes.remove(m)
for lib in b.data.libraries:
 if not lib.parent:lib.filepath='//'+Path(lib.filepath).name
b.ops.wm.save_as_mainfile(filepath=str(R/'Parts/Mid.blend'),relative_remap=False,compress=True)
(R/'Parts/Mid.json').write_text(json.dumps(out,indent=1))
print('LOD',n,sum(a['instances']for a in out.values()),sum((a['base']-a['lod1'])*a['instances'] for a in out.values()),flush=True)
