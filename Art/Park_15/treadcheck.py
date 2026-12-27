"""Whole-step headroom including the stair slabs and landings. Surface support must exist on three tracks."""
from pathlib import Path
import bpy as b,numpy as np,csv,sys
from mathutils import Vector as V
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from dimensions import flights,treads
def measure():
 rows=[];lo=[];hi=[]
 for n,x,y,d,z in flights:
  for index,(a,c,h) in enumerate(treads()):
   x0,x1=sorted([x+a*d,x+c*d]);r=y-.815
   lo.append([x0+.0005,r-.3,z-h+.014]);hi.append([x1-.0005,r+.3,z-h+2.10])
   rows.append([n,index+1,(x0+x1)/2,r,z-h,set(),set()])
 from design import stairs,halfsteps
 for tag,f in enumerate(stairs):
  name,x,d,y,t,z,n,r,h,l=f
  for j,(a,c,q,u) in enumerate(halfsteps(f)):
   x0,x1=sorted([a,c])
   lo.append([x0+.0005,q-.30,u+.014]);hi.append([x1-.0005,q+.30,u+2.1])
   rows.append([name,j+1,(a+c)/2,q,u,set(),set()])
  u=z-n*h
  for i in range(7):
   X=x+d*(n*r+l*.5);q=t+(y-t)*i/6
   lo.append([X-.30,q-.30,u+.014]);hi.append([X+.30,q+.30,u+2.1])
   rows.append([name,'L'+str(i),X,q,u,set(),set()])
 lo=np.array(lo);hi=np.array(hi)
 for it in b.context.evaluated_depsgraph_get().object_instances:
  o=it.object
  if o.type!='MESH' or o.hide_render:continue
  mt=it.matrix_world.copy()
  corners=np.asarray([mt@V(p) for p in o.bound_box]);m=corners.min(axis=0);n=corners.max(axis=0)
  idx=np.flatnonzero(((n>lo-[0,0,.018])&(m<hi)).all(axis=1))
  if not idx.size:continue
  me=o.data
  v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v)
  verts=v.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
  tris=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',tris)
  p=verts[tris.reshape(-1,3)];mn=p.min(axis=1);mx=p.max(axis=1)
  for i in idx:
   name,index,x,y,z,hits,pad=rows[i]
   box=(mx[:,:2]>lo[i,:2]).all(axis=1)&(mn[:,:2]<hi[i,:2]).all(axis=1)
   if np.any(box&(mx[:,2]>lo[i,2])&(mn[:,2]<hi[i,2])):hits.add(o.name)
   if len(pad)==3:continue
   f=p[box&(abs(mx[:,2]-z)<.004)&(abs(mn[:,2]-z)<.004),:,:2]
   for j in (-.285,0,.285):
    edge=np.roll(f,-1,axis=1)-f;off=[x,y+j]-f
    t=edge[:,:,0]*off[:,:,1]-edge[:,:,1]*off[:,:,0]
    if np.any((t>=-1.e-5).all(axis=1)|(t<=1.e-5).all(axis=1)):pad.add(j)
 defects=[]
 with (R/('Checks/Steps.csv' if 'Walk' in b.context.scene.name else 'Checks/LocalSteps.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('Flight Step X Y Z Ground_samples Band_cm Top_cm Suspects'.split())
  for name,index,x,y,z,hits,pad in rows:
   w.writerow([name,index,*[round(p,5) for p in [x,y,z]],len(pad),60,210,' | '.join(hits)])
   if hits or len(pad)!=3:defects.append((name,index,hits,pad))
 print('STEPS',len(rows),len(defects),defects[:5],flush=True)
 if '--survey' not in sys.argv:assert not defects
 return defects
if __name__=='__main__':measure()
