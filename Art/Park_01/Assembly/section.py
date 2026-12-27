"""Run on A12_Layout.blend produced by assemble.py. Remove old proxy objects from the section."""
from pathlib import Path
import bpy as b
from mathutils import Vector
R=Path(__file__).resolve().parent
s=b.context.scene
c=b.data.collections.get('A12 · OF_012')
for o in list(c.objects):
 if o.type=='EMPTY':continue
 if o.name.startswith('SM_KOD_') and not o.name.startswith(('SM_KOD_A11_','SM_KOD_A12_')):
  print('Old blockout omitted',o.name,flush=True)
  c.objects.unlink(o)
  continue
 pts=[o.matrix_world @ Vector(p) for p in o.bound_box]
 if min(p.z for p in pts)>49.455 or ('slab' in o.name.lower() and max(p.z for p in pts)>46.81):
  o.hide_render=True;o.hide_viewport=True
b.data.orphans_purge(do_recursive=True)
s.camera.data.clip_start=84-46.8-1.92
s.camera.location.x=-59.05
s.cycles.samples=10
s.world.node_tree.nodes.get('Background').inputs[1].default_value=1.7
s.render.filepath='//Floor.png'
b.context.preferences.filepaths.save_version=0
print('Packed images',len([i for i in b.data.images if i.packed_file]),'Missing',[i.name for i in b.data.images if i.source=='FILE' and not i.packed_file],flush=True)
print('Assemblies',[(o.name,tuple(round(q,2) for q in o.matrix_world.translation)) for o in s.objects if o.type=='EMPTY'],flush=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'P01_A12.blend'),compress=True)
if '--render-study' in __import__('sys').argv:b.ops.render.render(write_still=True)
