"""Offline swept box: conservative triangle envelopes, across one or more vertical levels."""
from pathlib import Path
from mathutils import Vector as V
import bpy as b,numpy as np,math,csv,json,sys
R=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(660);s.render.use_persistent_data=False
def check(cfg,out):
 rows=[];cnt=0;total=0;unique={}
 for k,e in cfg.items():
  z=e['z'];pts=e['pts']
  for j,(a,c) in enumerate(zip(pts,pts[1:])):
   assert a[0]==c[0] or a[1]==c[1],(k,a,c)
   lo=np.r_[np.minimum(a,c)-.3,z+.014];hi=np.r_[np.maximum(a,c)+.3,z+2.10]
   rows.append((k,j+1,a,c,lo,hi,set()))
 lows=np.array([r[4] for r in rows]);highs=np.array([r[5] for r in rows])
 for it in b.context.evaluated_depsgraph_get().object_instances:
  o=it.object
  if o.hide_render or o.type not in {'MESH','CURVE','FONT','SURFACE'}:continue
  cnt+=1;mt=it.matrix_world.copy()
  if o.type=='MESH':
   tid=o.data.as_pointer()
   if tid not in unique:unique[tid]=len(o.data.loop_triangles)
   total+=unique[tid]
  box=np.array([mt@V(p) for p in o.bound_box]);m=box.min(axis=0);n=box.max(axis=0)
  idx=np.flatnonzero(((n>lows)&(m<highs)).all(axis=1))
  if not idx.size:continue
  me=o.data if o.type=='MESH' else o.to_mesh()
  if not me:continue
  v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
  pts=v.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
  tris=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',tris)
  p=pts[tris.reshape(-1,3)];mn=p.min(axis=1);mx=p.max(axis=1)
  for i in idx:
   k,j,a,c,lo,hi,hits=rows[i]
   use=(mx[:,2]>lo[2])&(mn[:,2]<hi[2])&(mx[:,0]>lo[0])&(mx[:,1]>lo[1])&(mn[:,0]<hi[0])&(mn[:,1]<hi[1])
   if use.any():hits.add(o.name)
  if o.type!='MESH':o.to_mesh_clear()
 with (out/'Routes.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('Run Part Z_cm X1_cm Y1_cm X2_cm Y2_cm Length_cm Band_cm Zlo_cm Zhi_cm Suspects Items'.split())
  for k,j,a,c,lo,hi,hits in rows:
   if hits:print('Overlap',k,j,sorted(hits),flush=True)
   w.writerow([k,j,round(cfg[k]['z']*100),*[round(v*100,2) for v in [*a,*c]],round(math.dist(a,c)*100,2),60,1.4,210,len(hits),' | '.join(sorted(hits))])
 stats=dict(evaluated=cnt,meshes=len(unique),meshTriangles=sum(unique.values()),expandedTriangles=total,runs=len(cfg),segments=len(rows),candidates=sum(len(r[-1]) for r in rows))
 (out/'Metrics.json').write_text(json.dumps(stats,indent=1)+'\n')
 print('CHECK',stats,flush=True)
 if '--survey' not in sys.argv:assert not stats['candidates'],stats
if __name__=='__main__':
 # Exercise all four tenancies, including the initially closed C03.
 if s.get('P08'):
  target=s.objects['CTRL C03']
  target['Closed']=0.;target.update_tag()
 b.context.view_layer.update()
 check(json.loads((R/'Routes.json').read_text()),R/'Checks')
