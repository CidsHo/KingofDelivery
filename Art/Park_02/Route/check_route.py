"""Measure the placed static route in Blender. Swept plane rectangles checked against evaluated triangle bounds."""
import bpy as b,numpy as np,csv,math,collections
from pathlib import Path
from mathutils import Vector
R=Path(b.data.filepath).parent
s=b.context.scene
assert len(b.data.libraries)==5 and all(Path(b.path.abspath(lib.filepath)).is_file() for lib in b.data.libraries)
assert len(s.timeline_markers)==11
for src in s.objects:
 if src.type=='EMPTY':print(src.name,len(src.instance_collection.all_objects),flush=True)
mods=collections.Counter()
for img in b.data.images:
 if img.source=='FILE' and not img.packed_file:
  print('external image',img.name,flush=True)
print('packed images',sum(bool(i.packed_file) for i in b.data.images),flush=True)
paths=[([(-20.38,-82.97),(-21,-82.97),(-21,-80),(-21,-79.15),(0,-79.15),(0,-52),(0,-44),(0,-40),(-12,-40),(-12,-36),(-12,-21)],0),([(-12,-21),(-12,-27),(-9,-27),(-8.6,-27)],46.8)]
rows=[]
for points,z in paths:
 for a,c in zip(points,points[1:]):
  rows.append((a,c,z,np.minimum(a,c)-.3,np.maximum(a,c)+.3,[]))
dep=b.context.evaluated_depsgraph_get()
for inst in dep.object_instances:
 o=inst.object
 if o.hide_render or o.type not in {'MESH','CURVE','FONT','SURFACE'}:continue
 m=inst.matrix_world.copy()
 if inst.is_instance and inst.parent.type=='EMPTY':mods[inst.parent.name]+=1
 box=np.array([m@Vector(v) for v in o.bound_box]);mn=box.min(axis=0);mx=box.max(axis=0)
 test=[r for r in rows if mx[2]>r[2]+.014 and mn[2]<r[2]+2.10 and (mx[:2]>r[3]).all() and (mn[:2]<r[4]).all()]
 if not test:continue
 mesh=o.data if o.type=='MESH' else o.to_mesh()
 if mesh is None:continue
 v=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',v)
 v=v.reshape(-1,3)@np.asarray(m.to_3x3()).T+np.asarray(m.translation)
 t=np.empty(len(mesh.loop_triangles)*3,'i');mesh.loop_triangles.foreach_get('vertices',t)
 p=v[t.reshape(-1,3)];low=p.min(axis=1);high=p.max(axis=1)
 for a,c,z,lo,hi,hits in test:
  use=(high[:,2]>z+.014)&(low[:,2]<z+2.1)&(high[:,0]>lo[0])&(high[:,1]>lo[1])&(low[:,0]<hi[0])&(low[:,1]<hi[1])
  if use.any():hits.append(o.name)
 if o.type!='MESH':o.to_mesh_clear()
assert len(mods)==5,mods
print('Evaluated',mods,flush=True)
with (R/'Check.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('Segment Level_cm X0_cm Y0_cm X1_cm Y1_cm Length_cm Width_cm Zmin_cm Zmax_cm PossibleOverlaps Detail'.split())
 for j,(a,c,z,lo,hi,hits) in enumerate(rows,1):
  print(j,len(hits),hits[:6],flush=True)
  w.writerow([j]+[round(100*i) for i in (z,*a,*c,math.dist(a,c))]+[60,1.4,210,len(hits),' | '.join(hits)])
