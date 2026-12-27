"""Ray test the level parts of the courier walks. Checks the floor at centre and both shoulder offsets."""
import bpy as b,math,csv,json,sys
import numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from pathlib import Path
R=Path(__file__).resolve().parent
def inspect_paths():
 parts=json.loads((R/'Routes.json').read_text())
 checks=[]
 for k,path in parts.items():
  if not k.startswith('15-'):continue
  z=path['z']
  for a,c in zip(path['pts'],path['pts'][1:]):
   v=V(a);u=V(c);steps=max(1,math.ceil((u-v).length/.2))
   dx,dy=(u-v).normalized()
   for i in range(steps+1):
    x,y=v.lerp(u,i/steps)
    for d in [-.28,0,.28]:checks.append([k,i,x-dy*d,y+dx*d,z,d])
 points=[];faces=[]
 for it in b.context.evaluated_depsgraph_get().object_instances:
  o=it.object
  if o.type!='MESH' or o.hide_render:continue
  mt=it.matrix_world.copy()
  bound=[mt@V(p) for p in o.bound_box]
  # Horizontal surfaces only, large enough to be flooring.
  mn=np.min(bound,axis=0);mx=np.max(bound,axis=0)
  if ((mx-mn)[:2].min()<.18 or mn[0]>14 or mx[0]<-39 or mn[1]>4 or mx[1]<-85):continue
  if not any(mn[2]-.025<q<mx[2]+.025 for q in [0,-6.12,-9.72,-13.32,25.2,46.8,72.46]):continue
  me=o.data
  v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
  verts=v.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
  tris=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',tris)
  f=tris.reshape(-1,3);p=verts[f]
  floor=(p[:,:,2].max(axis=1)-p[:,:,2].min(axis=1)<.001)
  if not floor.any():continue
  inds,idx=np.unique(f[floor],return_inverse=True)
  faces.extend((idx.reshape(-1,3)+len(points)).tolist());points.extend(verts[inds].tolist())
 tree=BVHTree.FromPolygons(points,faces,all_triangles=True)
 defects=[];records={}
 for k,i,x,y,z,d in checks:
  a,m,j,l=tree.ray_cast((x,y,z+.02),(0,0,-1),.056)
  rec=records.setdefault(k,[0,0,0])
  rec[0]+=1
  if a is None:
   defects.append([k,i,round(x,3),round(y,3),z,d]);rec[1]+=1
  else:rec[2]=max(rec[2],round(abs(z-a[2])*1000,2))
 print('SUPPORT',len(checks),len(defects),defects[:8],flush=True)
 with (R/'Checks/Support.csv').open('w',newline='') as h:
  w=csv.writer(h,lineterminator='\n');w.writerow(['Path','Samples','NoFloor','MaxAbsDeviation_mm'])
  for k,t in records.items():w.writerow([k]+t)
 if '--survey' not in sys.argv:assert not defects
if __name__=='__main__':inspect_paths()
