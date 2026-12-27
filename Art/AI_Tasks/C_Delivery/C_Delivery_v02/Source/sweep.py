"""Conservative envelope of bag and ticket during a 90 degree right-angle carry at P15 route bend."""
import bpy as b, numpy as np,csv
from pathlib import Path
R=Path(__file__).resolve().parents[1];s=b.context.scene;s.frame_set(615);dg=b.context.evaluated_depsgraph_get()
# Direction south to east. Local body pivot (-12,-29), right offset .18, forward .45.
# Circle around pivot contains every pose, including bag half-diagonal.
r=np.hypot(.45,.18)+np.hypot(.137,.083)
lo=np.array([-12-r,-29-r,47.699]);hi=np.array([-12+r,-29+r,48.091])
t=0;hits=[]
for o in s.objects:
 if o.type!='MESH' or o.hide_render:continue
 q=o.evaluated_get(dg);m=q.data
 if not m.polygons:continue
 p=np.array([tuple(v.co) for v in m.vertices]);mat=np.array(q.matrix_world);p=p@mat[:3,:3].T+mat[:3,3]
 if (p.min(0)>hi).any() or (p.max(0)<lo).any():continue
 tri=np.array([tuple(i.vertices) for i in m.loop_triangles]);a=p[tri];t+=len(a)
 n=((a.min(1)<=hi)&(a.max(1)>=lo)).all(1).sum()
 if n:hits.append((o.name,n))
print('sweep',t,r,hits[:15])
with open(R/'Checks/P15_Sweep.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Radius_m','NarrowPhaseTriangles','Candidates']);w.writerow([r,t,hits])
