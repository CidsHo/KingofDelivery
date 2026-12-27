"""Sample the actual rebuilt upper approaches on the production block. Use evaluated triangles."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
import numpy as np,tempfile
from mathutils.bvhtree import BVHTree
assert Path(b.data.filepath).stem in ('Lobby','A')
lobby=Path(b.data.filepath).stem=='Lobby';level=0 if lobby else 46.8
fit=b.data.collections['P17 G Fit' if lobby else 'P17 A Fit'];fit.hide_viewport=True
s.frame_set(615);b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
# Upper inspection paths share a common approach. Keep the lift and each doorway in the test.
tracks=json.loads((R/'Data/Inspect.json').read_text())
tag='G' if lobby else 'A'
routes={'Gates':tracks['P17 Gates to 1206']['path'][:4]} if lobby else {key.split()[-1]:[p for p in q['path'] if p[2]==46.8] for key,q in tracks.items() if 'Gates' not in key}
marks=[];limits=[];names=[];hits=[];zverts=[];zfaces=[];count=0
for o in s.objects:
 if o.type not in ('MESH','CURVE') or o.name in fit.objects or o.hide_render:continue
 ob=o.evaluated_get(dg);x,y,z,X,Y,Z=bounds(ob)
 if Z<level-.14 or z>level+3.7 or X<-18 or x>6.6 or Y<-36.6 or y>-16.6:continue
 m=ob.data if o.type=='MESH' else ob.to_mesh()
 if m is None or not len(m.vertices):continue
 vv=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',vv)
 ii=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',ii)
 mat=np.array(ob.matrix_world);p=(vv.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]);p[:,2]-=level
 tri=p[ii.reshape(-1,3)];lo=tri.min(1);hi=tri.max(1)
 mask=(lo[:,2]<2.10)&(hi[:,2]>.018)
 if mask.any():
  limits.append(np.column_stack((lo[mask,:2],hi[mask,:2],np.full(mask.sum(),len(names)))));names.append(o.name)
  if not lobby:
   t=tri[mask,:,:2]
   marks.append(t.astype('f'))
 mask=(hi[:,2]<.29)|(lo[:,2]>1.93)
 if mask.any():
  v=tri[mask].reshape(-1,3);zverts.extend(v.tolist());zfaces.extend(np.arange(count,count+len(v)).reshape(-1,3).tolist());count+=len(v)
B=np.vstack(limits)
if marks:
 with (R/'Checks/plan.tmp').open('wb') as f:np.save(f,np.concatenate(marks))
tree=BVHTree.FromPolygons(zverts,zfaces,all_triangles=True)
rows=[]
for k,seq in routes.items():
 for j,(a,p) in enumerate(zip(seq,seq[1:])):
  a=np.array(a[:2]);p=np.array(p[:2]);mn=np.minimum(a,p);mx=np.maximum(a,p)
  # Distance from each triangle's horizontal bounds to the whole axis-aligned centreline, including turns.
  assert abs((a-p).prod())<1e-6
  distances=np.maximum(np.maximum(mn-B[:,2:4],B[:,:2]-mx),0.)
  radii=(distances**2).sum(1)**.5
  i=radii.argmin();width=2*radii[i]
  xis=np.linspace(0,1,math.ceil(np.linalg.norm(p-a)*10)+1)
  side=(p-a)/np.linalg.norm(p-a);side=np.array((side[1],-side[0]))
  ground=[];head=[]
  for r in xis:
   for v in [-.405,0,.405]:
    x,y=a+r*(p-a)+side*v
    for l,out in [(-1,ground),(1,head)]:
     q=tree.ray_cast((x,y,.42),(0,0,l),5.)[0];out.append(round(q.z,5) if q else -999.)
  rows.append([k,j,*a,*p,round(width,4),names[int(B[i,4])],len(ground),min(ground),max(ground),round(min((v for v in head if v>-100),default=3.60)-max(ground),5),head.count(-999.)])
table(R/('Checks/Path_'+tag+'.csv'),'route segment x1 y1 x2 y2 clear_diameter limiting_object points floor_min floor_max headroom no_ceiling_hit',rows)
print('WIDTH',min(q[6] for q in rows),'Z',min(q[-4] for q in rows),max(q[-3] for q in rows),min(q[-2] for q in rows),flush=True)
# Test both paired formations at the closest measured gap. Include the carried bag.
if not lobby:
 poses={o.name:bounds(o) for o in fit.objects}
 for i,axis in [(1,1),(2,0)]:
  load=[v for k,v in poses.items() if 'Bag' in k and k.endswith('%03d'%i)];ped=poses['A12_Fit_Walk_%03d'%i]
  hits.append(['East' if i==1 else 'Branch',round(ped[axis]-max(v[axis+3] for v in load),4)])
 table(R/'Checks/Passing.csv','zone transverse_gap_m',hits)
