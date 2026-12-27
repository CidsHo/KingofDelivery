"""Blender P07 static sweeps in a 60 cm square. Evaluate visible meshes, curves, and collection instances."""
import bpy as b, numpy as np, math, csv, json
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parent
cfg=json.loads((R/'Routes.json').read_text())
s=b.context.scene;s.frame_set(600)
assert not [a for a in b.data.libraries if a.users_id]
assert all(i.packed_file for i in b.data.images if i.source=='FILE')
assert all(i.packed_file for i in b.data.fonts if i.filepath and not i.filepath.startswith('<'))
assert len([o for o in s.objects if o.type=='CAMERA' and o.name.startswith('P06 ') and abs(o.location.z-48.33)<1e-4])==11
for name,local,expected in [('1207',(1.15,-.10,0),(-11,-32.6,46.8)),('Pantry',(2,-.10,0),(-13,-33.6,46.8)),('1207',(2,1.812,.75),(-9.088,-33.45,47.55))]:
 assert (s.objects['P06 Parent '+name].matrix_world@V(local)-V(expected)).length<.0001
rows=[]
for k,pts in cfg['routes'].items():
 if k in ('1208','1209','1210') and not s.objects.get('P07 Hinge 1208'):continue
 for j,(a,c) in enumerate(zip(pts,pts[1:])):
  assert a[0]==c[0] or a[1]==c[1]
  lo=(np.minimum(a,c)-30)/100;hi=(np.maximum(a,c)+30)/100
  rows.append((k,j+1,a,c,lo,hi,set()))
z=cfg['floor_z']/100
h1,h2=[z+i/100 for i in cfg['height_range']]
cnt=0
for it in b.context.evaluated_depsgraph_get().object_instances:
 o=it.object
 if o.hide_render or o.type not in {'MESH','CURVE','FONT','SURFACE'}:continue
 cnt+=1
 mt=it.matrix_world.copy()
 box=np.array([mt@V(p) for p in o.bound_box]);m=box.min(axis=0);n=box.max(axis=0)
 if m[2]>=h2 or n[2]<=h1:continue
 test=[r for r in rows if (n[:2]>r[4]).all() and (m[:2]<r[5]).all()]
 if not test:continue
 me=o.data if o.type=='MESH' else o.to_mesh()
 if not me:continue
 v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
 pts=v.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
 tris=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',tris)
 p=pts[tris.reshape(-1,3)];mn=p.min(axis=1);mx=p.max(axis=1)
 for k,j,a,c,lo,hi,hits in test:
  use=(mx[:,2]>h1)&(mn[:,2]<h2)&(mx[:,0]>lo[0])&(mx[:,1]>lo[1])&(mn[:,0]<hi[0])&(mn[:,1]<hi[1])
  if use.any():hits.add(o.name)
 if o.type!='MESH':o.to_mesh_clear()
with (R/'Checks/Routes.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Run Part X1_cm Y1_cm X2_cm Y2_cm Length_cm Band_cm Zlo_cm Zhi_cm Suspects Items'.split())
 for k,j,a,c,lo,hi,hits in rows:
  if hits:print('Overlap',k,j,sorted(hits),flush=True)
  w.writerow([k,j,*a,*c,round(math.dist(a,c)),60,1.4,210,len(hits),' | '.join(sorted(hits))])
print(cnt,'evaluated, segments',len(rows),'candidates',sum(len(r[-1]) for r in rows),flush=True)
if '--survey' not in __import__('sys').argv:assert not any(r[-1] for r in rows)
