"""Door clearance with the carried mesh extent, in world metres. No saved scene changes."""
import bpy as b,numpy as np,csv,os,json
from mathutils import Vector as V
s=b.context.scene;r=s.objects['S03 | Controls'];ctrl=s.objects['CTRL Orders']
def update():
 r.update_tag();ctrl.update_tag();b.context.view_layer.update()
def bb(o):
 t=o.evaluated_get(b.context.evaluated_depsgraph_get());me=t.to_mesh()
 try:
  p=np.asarray([t.matrix_world@v.co for v in me.vertices]);return np.array([p.min(0),p.max(0)])
 finally:t.to_mesh_clear()
def union(a):return np.array([np.min([i[0] for i in a],0),np.max([i[1] for i in a],0)])
def dist(a,b):return np.linalg.norm(np.maximum(0,np.maximum(b[0]-a[1],a[0]-b[1])))
doors=[o for o in s.objects if o.name.startswith('SM_KOD_B03_EntryLeaf')]
assert len(doors)==2
log={'missing':[i.name for i in b.data.images if i.source=='FILE' and i.users and not i.packed_file and not os.path.isfile(b.path.abspath(i.filepath))],'cameras_cm':{o.name:list(o.matrix_world.translation*100) for o in s.objects if o.type=='CAMERA'}}
assert not log['missing']
assert not any(c.name.startswith(('P02','GUIDES')) for c in b.data.collections)
items={}
for code in [36,37]:
 ctrl['Order']=code;update()
 root=s.objects['P13 Pickup %03d'%code]
 items[code]=union([bb(o) for o in root.children])-np.array(root.matrix_world.translation)
 assert len(root.children)==(2 if code==36 else 3)
rows=[]
for i in range(91):
 r['Open']=i/90;update()
 a,d=sorted([bb(o) for o in doors],key=lambda x:x[0,0]);gap=d[0,0]-a[1,0]
 rows.append([i,gap,*[min(dist(q,p+[-21,-81.25,.90]) for q in (a,d)) for p in items.values()]])
assert abs(gap-1.482)<.001
with open('QA/DoorSweep.csv','w') as f:
 w=csv.writer(f);w.writerow(['degrees','gap_m','wait036_m','wait037_m']);w.writerows(rows)
log['waiting_clearance_m']=np.min(rows,axis=0)[2:].tolist()
log['gap_m']=gap
log['side_clearance_m']={}
# Continuous straight sweep: union of start and end AABBs encloses the entire translation.
fixed={o.name:bb(o) for o in s.objects if o.type=='MESH' and not o.hide_render and 'P13_Order' not in o}
for code,p in items.items():
 swept=union([p+[-21,y,.90] for y in (-81.25,-79.15)])
 for name,q in fixed.items():
  if dist(swept,q)>0:continue
  ob=s.objects[name].evaluated_get(b.context.evaluated_depsgraph_get());mesh=ob.to_mesh()
  apts=np.asarray([ob.matrix_world@v.co for v in mesh.vertices])
  for tri in mesh.loop_triangles:
   verts=apts[list(tri.vertices)]
   assert dist(swept,[verts.min(0),verts.max(0)])>0,name
  ob.to_mesh_clear()
 log['side_clearance_m'][code]=min(dist(swept,q) for q in (a,d))
log['lights']=[]
for k in ['Interior','Sign','PickupScreen','Public']:
 r[k]=0.;update()
 log['lights'].append([k+' off cumulative',{o.name:o.data.energy for o in s.objects if o.type=='LIGHT'},{n:b.data.materials['M_B03_'+n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value for n in ['Orders','Header','LED']}])
json.dump(log,open('QA/Carry.json','w'),indent=2)
