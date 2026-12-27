"""Portable copy of the P02 local lobby for geometric reviews. Run on the packed OF_013.blend only."""
import bpy as b
from pathlib import Path
s=b.context.scene
assert s['Room']=='OF_013' and Path(b.data.filepath).name=='OF_013.blend'
palette={'dirty_carpet':(.13,.14,.135,1),'white_plaster_02':(.71,.68,.64,1),'white_oak_veneer':(.44,.255,.12,1)}
for m in b.data.materials:
 if not m.use_nodes:continue
 nodes=m.node_tree.nodes
 drops={n:tag for n in nodes if n.type=='TEX_IMAGE' and n.image for tag in palette if tag in n.image.name}
 if not drops:continue
 key=next(iter(drops.values()))
 for n in drops:nodes.remove(n)
 for p in nodes:
  if p.type!='BSDF_PRINCIPLED':continue
  for name in ('Base Color','Normal','Roughness'):
   for link in list(p.inputs[name].links):m.node_tree.links.remove(link)
  p.inputs['Base Color'].default_value=palette[key];p.inputs['Roughness'].default_value=.58
 m.diffuse_color=palette[key]
b.data.orphans_purge(do_recursive=True)
s['Park_origin_cm']=[-1900,-3600,0];s['Usage']='OF_013 local geometry. P02 compact origin. Three surface finishes simplified. Exclude preview collection 90.'
b.context.preferences.filepaths.save_version=0
print('LOCAL LOBBY',len(s.objects),[(i.name,i.packed_file.size if i.packed_file else 0) for i in b.data.images][:9],flush=True)
b.ops.wm.save_as_mainfile(filepath=str(Path(__file__).parent/'Scenes/OF_013_Geometry.blend'),compress=True)
