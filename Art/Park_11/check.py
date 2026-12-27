"""Run during rebuild and independently on an opened B.blend or C.blend."""
from pathlib import Path
import bpy as b,json,csv
from mathutils import Vector as V
R=Path(__file__).resolve().parent
standalone='built' not in globals()
s=b.context.scene;sku=s.name.split()[-1]
root=s.objects['CTRL '+sku]
cx,depth,floors,level=(29,30,22,12) if sku=='B' else (-61,28,15,9)
def elev(k):return 0. if k==1 else round(5.4+(k-2)*3.6,2)
def address(k,side):return sku+f'{k:02d}'+('01' if side<0 else '02')
def update(k):
 root['Floor']=int(k);root.update_tag();b.context.view_layer.update()
def table(key,head,rows):
 with (R/(sku+'_'+key+'.csv')).open('w',newline='') as file:
  f=csv.writer(file,lineterminator='\n');f.writerow(head.split());f.writerows(rows)
def bounds(o,offset):
 a=[o.matrix_world@V(p) for p in o.bound_box]
 return tuple(min(p[i] for p in a)-(offset if i==2 else 0) for i in range(3)),tuple(max(p[i] for p in a)-(offset if i==2 else 0) for i in range(3))
def overlap(a,c,u,v):
 return all(u[i]<c[i]-.00001 and v[i]>a[i]+.00001 for i in range(3))
def verify():
 assert len([o for o in s.objects if o.type=='EMPTY'])==1
 update(level);dg=b.context.evaluated_depsgraph_get()
 slab=s.objects[sku+' Tenant slab'];fixed=[];mov=[];triangles=0
 for o in s.objects:
  if o==root:continue
  assert o.parent in (root,slab),o.name
  if o.type not in ('MESH','FONT'):continue
  if o.type=='FONT':assert o.data.font.packed_file
  if o.hide_render:continue
  oe=o.evaluated_get(dg)
  me=oe.to_mesh();triangles+=len(me.loop_triangles);oe.to_mesh_clear()
  if o.parent==slab:
   mov.append((o.name,*bounds(oe,elev(level))))
  elif not o.name.startswith(sku+' Backdrop'):
   fixed.append((o.name,*bounds(oe,0)))
 # Banded shells are batched. Check their actual triangles, including the floor and turnstiles.
 # Separate moving and static geometry so identical interior results transfer to each elevation.
 import numpy as np
 def parts(coll,dz):
  result=[]
  for n,u,v in coll:
   if v[2]<dz+.011 or u[2]>dz+2.22:continue
   o=s.objects[n].evaluated_get(dg);m=o.to_mesh()
   arr=np.empty(3*len(m.vertices),dtype='f');m.vertices.foreach_get('co',arr)
   pts=arr.reshape(-1,3)@np.asarray(o.matrix_world.to_3x3()).T+np.asarray(o.matrix_world.translation)
   pts[:,2]-=dz
   t=np.empty(3*len(m.loop_triangles),dtype=np.int32);m.loop_triangles.foreach_get('vertices',t)
   o.to_mesh_clear()
   if not len(t):continue
   f=pts[t.reshape(-1,3)]
   result.append((n,pts.min(0),pts.max(0),f.min(1),f.max(1)))
  return result
 ground=parts(fixed,0)
 # Adjust only the prefilter elevation. The vertices are recomputed from the evaluated mesh.
 upper=parts([(n,(a[0],a[1],a[2]+elev(level)),(c[0],c[1],c[2]+elev(level))) for n,a,c in mov],elev(level))
 # Per-floor perimeter geometry is static. Verify each shell lies outside a central safe rectangle
 # of +/- 11 m and world Y=16..31 m across the occupied height.
 bands={}
 for n,u,v in fixed:
  if n.startswith(sku+' Band and glass '):
   k=int(n.split()[-1])
   if k==1:continue
   ts=parts([(n,u,v)],elev(k))
   for _,_,_,l,r in ts:
    a=(cx-11,16,.011);c=(cx+11,31,2.21)
    assert not ((l<c).all(1)&(r>a).all(1)).any(),(k,n)
   bands[k]=True
 assert len(bands)==floors-1
 def hits(pool,a,c):
  return [n for n,u,v,l,r in pool if overlap(a,c,u,v) and ((l<c).all(1)&(r>a).all(1)).any()]
 def path(key,k,points,pool):
  routes[key]={'z':elev(k),'pts':points}
  for j,(p,q) in enumerate(zip(points,points[1:])):
   assert p[0]==q[0] or p[1]==q[1]
   a=[min(p[i],q[i])-.3 for i in range(2)]+[.012]
   c=[max(p[i],q[i])+.3 for i in range(2)]+[2.2]
   overlap_names=hits(pool,a,c)
   track.append([key,k,j+1,*p,*q,60,len(overlap_names),' | '.join(overlap_names)])
 def point(u,y):return [round(cx+u,3),y]
 routes={};track=[];checks=[];units=[]
 path(sku+'01',1,[point(0,14),point(0,19),point(0,24.85),point(-1.68,24.85),point(-1.68,27.723)],ground)
 for k in range(2,floors+1):
  update(k)
  hidden=[i for i in range(2,floors+1) if s.objects[sku+' Backdrop '+str(i)].hide_render]
  visible=[o for o in s.objects if o.type=='FONT' and o.name.startswith(sku+' Unit ') and not o.hide_render]
  checks.append([k,elev(k),round(slab.matrix_world.translation.z,3),','.join(map(str,hidden)),len(visible)])
  for side in [-1,1]:
   key=address(k,side);x=side*6.4
   path(key,k,[point(-1.68,27.723),point(-1.68,24.85),point(x,24.85),point(x,21.236)],upper)
   drop=[round(cx+x,3),20.691,round(elev(k)+.9,3)]
   hit=hits(upper,[cx+x-.17,20.581,.9005],[cx+x+.17,20.801,1.35])
   support=hits(upper,[cx+x-.003,20.688,.8995],[cx+x+.003,20.694,.90025])
   units.append([key,k,'West' if side<0 else 'East',elev(k),*point(x,23.49),*drop,len(hit),' | '.join(support)])
 update(level)
 table('FloorCheck','Level Expected_z Actual_z HiddenInsert NumberPlates',checks)
 table('Addresses','Address Floor Unit FloorZ DoorX DoorY DropX DropY DropZ DropBlocked Support',units)
 table('Routes','Key Floor Segment X0 Y0 X1 Y1 Width_cm Conflicts Detail',track)
 # The combined table is deterministic when the buildings are built in either order.
 (R/(sku+'_Routes.json')).write_text(json.dumps(routes,indent=2)+'\n')
 union={}
 for tower in ['B','C']:
  f=R/(tower+'_Routes.json')
  if f.exists():union.update(json.loads(f.read_text()))
 (R/'Routes.json').write_text(json.dumps(union,indent=2)+'\n')
 result=dict(asset=sku,main_floor=level,storeys=floors,height=round(5.4+(floors-1)*3.6,3),aperture_levels=len(checks),objects=len(s.objects),lights=len([o for o in s.objects if o.type=='LIGHT']),triangles=triangles,routes=len(routes),segments=len(track),blocked=[q for q in track if q[-2]],drop_blocked=[q for q in units if q[-2] or not q[-1]])
 print('QA',result,'FloorCheck',checks[:2],flush=True)
 (R/(sku+'_QA.json')).write_text(json.dumps(result,indent=2)+'\n')
 assert not result['blocked'] and not result['drop_blocked']
 assert all(q[1]==q[2] and str(q[0])==q[3] and q[4]==2 for q in checks)
 print('PASS',sku,flush=True)
if standalone:verify()
