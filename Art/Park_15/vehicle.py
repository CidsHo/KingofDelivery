"""Approximate low speed lane and grade check, world +X east +Y north. No turning dynamics."""
from pathlib import Path
import math,sys,csv,json,bpy as b,numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from design import drive,P,Q
def drivepath(s):
 # s=+1 into garage, -1 out. Generate in downhill order and reverse for exit.
 result=[]
 def point(x,y,z):
  v=V((x,y,z))
  if result:
   last=result[-1]
   if (last-v).length<.001:return
   c=math.ceil((last-v).length/.194)
   result.extend(last.lerp(v,i/c) for i in range(1,c))
  result.append(v)
 def arc(x,y,r,a,c,h):
  for t in np.linspace(a,c,int(abs(c-a)*r/9.0)+2):
   t=math.radians(t);point(x+r*math.cos(t),y+r*math.sin(t),h)
 def straight(k):
  x,p=drive[k]
  for y,z in p:point(x+(1 if k==0 else -1)*s*1.465,y,z)
 x=-40.4+s*1.465
 if s==1:
  point(-28,-63,0);arc(x+5.6,-57.4,5.6,-90,-180,0)
 else:
  point(-52,-63,0);arc(x-5.6,-57.4,5.6,-90,0,0)
 straight(0);arc(-34.925,-17.6,5.475-1.465*s,180,0,-4.86);straight(1)
 # Junctions near both ramp ends. Keep corners inside the 11.5 m aisles.
 yc=-54.756-s*1.392
 r=-50.6-yc
 arc(-29.45-1.465*s+r,-50.6,r,180,270,P)
 x=-4.724+s*1.385
 r=4.81+1.21*s
 arc(x-r,yc+r,r,-90,0,P)
 u=7.6-s*1.465
 arc((x+u)/2,-14.996,(u-x)/2,180,0,P)
 straight(2)
 arc(1.83,-46.49,5.77-1.465*s,0,-90,Q)
 point(-4.72,-52.26+1.465*s,Q)
 return result[::s]
def treeof():
 p=[];idx=[];labels=[];owners=[]
 for it in b.context.evaluated_depsgraph_get().object_instances:
  o=it.object
  if o.hide_render or o.type not in {'MESH','CURVE','FONT'}:continue
  mt=it.matrix_world.copy()
  def select(lo,hi):
   return ((hi[...,0]>-53.4)&(lo[...,0]<11.9)&(hi[...,1]>-65)&(lo[...,1]<-5.1)&(hi[...,2]>-13.48)&(lo[...,2]<2.44)&((lo[...,0]<-35)|(lo[...,2]<-2.18)|(lo[...,1]<-59.1)))
  box=np.array([mt@V(v) for v in o.bound_box])
  if not select(box.min(axis=0),box.max(axis=0)):continue
  me=o.data if o.type=='MESH' else o.to_mesh()
  if not me:continue
  v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
  verts=v.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
  tr=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',tr)
  f=tr.reshape(-1,3);pts=verts[f]
  side=select(pts.min(axis=1),pts.max(axis=1))
  if side.any():
   # Keep only faces intersecting an expanded band around the driving surfaces
   near=pts[side];lo=near.min(axis=1);hi=near.max(axis=1)
   sel=(lo[:,2]<-7.319)|(lo[:,0]<-25.3)|(lo[:,1]<-59.1)
   selecttri=f[side][sel]
   if len(selecttri):
    uniq,ir=np.unique(selecttri,return_inverse=True)
    idx.extend((ir.reshape((-1,3))+len(p)).tolist())
    p.extend(verts[uniq].tolist());owners.append(o.name);labels.extend([len(owners)-1]*len(selecttri))
  if o.type!='MESH':o.to_mesh_clear()
 print('DRIVE triangles',len(idx),flush=True)
 return BVHTree.FromPolygons(p,idx,all_triangles=True),[owners[k] for k in labels]
def main():
 tree,names=treeof();rows=[];count=0
 for name,direction in [('In',1),('Out',-1)]:
  path=drivepath(direction)
  for i,c in enumerate(path):
   f=path[min(i+1,len(path)-1)]-path[max(i-1,0)];f.z=0;f.normalize()
   g=V((f.y,-f.x,0));hits=set();supports=0;h=3.
   for j in range(-5,6):
    u=c+g*(.19*j);p=u+V((0,0,.037))
    a,m,k,l=tree.ray_cast(p,(0,0,-1),.109)
    supports+=a!=None
    a,m,k,l=tree.ray_cast(p,(0,0,1),2.963)
    if a:
     h=min(h,.037+l)
     if .037+l<2.2:hits.add(names[k])
   if hits or supports<11:count+=1
   rows.append([name,i,*[round(v,4) for v in c],round(h,4),supports,' | '.join(sorted(hits))])
 with (R/'Checks/Drive.csv').open('w',newline='') as out:
  w=csv.writer(out,lineterminator='\n');w.writerow('Way Index X Y Z Height_m Tracks Objects'.split());w.writerows(rows)
 print('ROAD',len(rows),count,min(r[5] for r in rows),flush=True)
 if '--survey' not in sys.argv:assert count==0
if __name__=='__main__':main()
