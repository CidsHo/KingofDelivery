"""Run after east.py in headless Blender to verify the P07 three east entrances."""
import bpy as b,numpy as np,math,csv,json
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree as BVH
r=Path(__file__).resolve().parent;s=b.context.scene
z=46.8
routes={'1208':(-8.9,1.2,.769,1.78,.754,.855),'1209':(-5.3,1.824,1.717,1.82,2.331,.75),'1210':(-1.7,1.68,1.34,1.71,1.96,.89)}
def solid(pts,tris):return BVH.FromPolygons(pts.tolist(),tris,all_triangles=True,epsilon=0)
def write(name,keys,rows):
 with (r/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(keys.split());w.writerows(rows)
def overlaps(low,high,a,c):return (high>a).all() and (low<c).all()
def capture(o,mt):
 me=o.to_mesh()
 try:
  arr=np.empty(len(me.vertices)*3,dtype='f');me.vertices.foreach_get('co',arr)
  pts=arr.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
  faces=[tuple(t.vertices) for t in me.loop_triangles]
  return pts,faces
 finally:o.to_mesh_clear()
dg=b.context.evaluated_depsgraph_get();fixed=[];sweep=[];route_rows=[];notes={};hand=[]
for it in dg.object_instances:
 o=it.object
 if o.type not in ['MESH','FONT','CURVE','SURFACE'] or o.hide_render:continue
 mt=it.matrix_world.copy()
 pts=np.asarray([mt@V(x) for x in o.bound_box])
 if not overlaps(pts.min(0),pts.max(0),[-12.5,-29.5,z],[2,-25.4,z+2.35]):continue
 p,t=capture(o,mt)
 if not t:continue
 a=p.min(0);c=p.max(0)
 if not overlaps(a,c,[-12.5,-29.5,z],[2,-25.4,z+2.35]):continue
 tri=p[np.asarray(t)]
 fixed.append((o.name,a,c,p,t,tri.min(1),tri.max(1)))
def hitlist(a,c):
 return [n for n,lo,hi,v,t,tl,th in fixed if overlaps(lo,hi,a,c) and ((tl<c).all(1)&(th>a).all(1)).any()]
for room,(base,sx,sy,dx,dy,dz) in routes.items():
 x=base+1
 hinge=s.objects['P07 Hinge '+room];assert abs(hinge['degree']-95.)<1e-5
 pivot=np.asarray(hinge.matrix_world.translation)
 items={o.name for o in hinge.children}
 moving={n:(v,t) for n,lo,hi,v,t,tl,th in fixed if n in items}
 assert len(moving)==len(items),(room,items-set(moving))
 near=[(n,a,c,solid(v,t)) for n,a,c,v,t,tl,th in fixed if n not in items and overlaps(a,c,pivot+[-1.1,-1.1,-.1],pivot+[1.1,1.1,2.23])]
 a=np.array([x-.30,-28.66,z+.014]);c=np.array([x+.30,-26.99,z+2.1])
 checks=[]
 for deg in range(96):
  d=math.radians(deg-95);C,S=math.cos(d),math.sin(d);rot=np.array([[C,S,0],[-S,C,0],[0,0,1]])
  hits=[];blocked=[];right=base+1.4695;left=base+.5305
  for n,(v,t) in moving.items():
   q=(v-pivot)@rot+pivot
   lo,hi=q.min(0),q.max(0)
   if overlaps(lo,hi,a,c):blocked.append(n)
   # Conservative projected width across the full leaf depth up to 210 cm.
   if hi[2]>z+.014 and lo[2]<z+2.1:left=max(left,hi[0])
   body=None
   for name,u,w,tree in near:
    if not overlaps(lo,hi,u,w):continue
    if body is None:body=solid(q,t)
    if body.overlap(tree):hits.append(n+' / '+name)
  row=[room,deg,len(moving),len(near),len(hits),'; '.join(hits),int(not blocked),round(max(0,right-left)*100,3)]
  checks.append(row);sweep.append(row)
 first=next((e[1] for e in checks if e[6]),None)
 print('SWEEP',room,sorted(set(e[5] for e in checks))[:3],first,checks[-1],flush=True)
 paths=[(-12,-29),(x,-29),(x,-28),(x,-28+sy),(base+sx,-28+sy)]
 for j,(u,v) in enumerate(zip(paths,paths[1:])):
  lo=np.array([*np.minimum(u,v)-.30,z+.014]);hi=np.array([*np.maximum(u,v)+.30,z+2.10])
  hits=hitlist(lo,hi)
  route_rows.append([room,j+1,*[round(c*100,2) for c in (*u,*v)],round(math.dist(u,v)*100,2),len(hits),' | '.join(hits)])
  if hits:print('ROUTE',room,j+1,hits[:8],flush=True)
 point=np.array([base+dx,-28+dy,z+dz]);hits=hitlist(point+[-.17,-.11,.0005],point+[.17,.11,.45])
 support=hitlist(point+[-.001,-.001,-.001],point+[.001,.001,.0001])
 hand.append([room,*[round(p*100,2) for p in point],round(math.dist(paths[-1],point[:2])*100,2),len(hits),' | '.join(hits),' | '.join(support)])
 print('DROP',hand[-1],flush=True)
 notes[room]=dict(hinge_cm=[round(i*100,2) for i in pivot],door_cm=[round(x*100),-2800,4680],open_deg=95,controller=hinge.name,property='degree',sweep_clear_from_deg=first,route_cm=[[round(v*100,2) for v in p] for p in paths],drop_cm=hand[-1][1:4],drop_size_cm=[34,22,45])
 for ang in [0,45,95]:
  hinge['degree']=float(ang);hinge.update_tag();b.context.view_layer.update()
  assert abs(hinge.rotation_euler.z-math.radians(ang))<.00001
write('Sweep','Room AngleDeg Moving Fixed Contacts Detail Clear600 ProjectedWidth_cm',sweep)
write('Routes','Room Segment X0_cm Y0_cm X1_cm Y1_cm Length_cm Overlaps Detail',route_rows)
write('Handoff','Room X_cm Y_cm Z_cm HorizontalReach_cm Overlaps Detail Support',hand)
(r/'Delivery.json').write_text(json.dumps(notes,indent=2)+'\n')
assert all(q[4]==0 for q in sweep) and all(q[-2]==0 for q in route_rows) and all(q[5]==0 and q[-1] for q in hand)
print('PASS P07 East',flush=True)
