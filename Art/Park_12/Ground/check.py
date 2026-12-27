"""Static, meter-based ground test, standalone Blender 4.3.2 or at build time."""
import bpy as b,csv,json,numpy as np
from pathlib import Path
from mathutils import Vector as V
from collections import Counter
R=Path(__file__).resolve().parent
standalone='built' not in globals()
s=b.context.scene
plan=json.loads((R/'Plan.json').read_text())
routes=json.loads((R/'Routes.json').read_text())
def contact(a,c,u,v):return all(v[j]>a[j]+.00005 and c[j]>u[j]+.00005 for j in range(3))
def verify():
 root=s.objects['CTRL Ground'];b.context.view_layer.update()
 assert len([o for o in s.objects if o.type=='EMPTY'])==1
 dg=b.context.evaluated_depsgraph_get();tracked=[];tri=0;unique={}
 for o in s.objects:
  if o==root:continue
  assert o.parent==root
  if o.type not in ['MESH','FONT']:continue
  t=o.evaluated_get(dg);m=t.to_mesh()
  try:
   n=len(m.loop_triangles);tri+=n;unique[o.data.name]=n
   pp=np.empty(len(m.vertices)*3,dtype='f');m.vertices.foreach_get('co',pp)
   points=pp.reshape(-1,3)@np.asarray(t.matrix_world.to_3x3()).T+np.asarray(t.matrix_world.translation)
   if not len(points):continue
   u=points.min(0);v=points.max(0)
   if v[2]<.052 or u[2]>2.20:continue
   tix=np.empty(n*3,dtype=np.int32);m.loop_triangles.foreach_get('vertices',tix)
   g=points[tix.reshape(-1,3)];bounds=g.min(1),g.max(1)
   tracked.append((o.name,u,v,*bounds))
  finally:t.to_mesh_clear()
 rows=[]
 def test(key,x,y,u,v,low=.052):
  a=(x,y,low);c=(u,v,2.2)
  hits=[n for n,l,h,t,q in tracked if contact(a,c,l,h) and ((q>a).all(1)&(t<c).all(1)).any()]
  rows.append([key,x,y,u,v,low,2.2,len(hits),' | '.join(hits)])
 for key,z in plan['entrances'].items():test(key,*z)
 for key,seq in routes.items():
  for j,(p,q) in enumerate(zip(seq['pts'],seq['pts'][1:])):
   assert p[0]==q[0] or p[1]==q[1]
   test(key+'.'+str(j),min(p[0],q[0])-.3,min(p[1],q[1])-.3,max(p[0],q[0])+.3,max(p[1],q[1])+.3)
 for j,r in enumerate(plan['props']):test('Prop'+str(j),*r)
 for key,(x,y,c) in plan['crossings'].items():
  test('Street.'+key,x-(7 if c else 2.8),y-(2.8 if c else 7),x+(7 if c else 2.8),y+(2.8 if c else 7))
 with (R/'Clearance.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('Area Xmin Ymin Xmax Ymax LowZ HighZ Hits Detail'.split());w.writerows(rows)
 # Sum the disjoint pavement and carriageway rectangles and compare with project extent.
 def area(r):return (r[2]-r[0])*(r[3]-r[1])
 cells=plan['ground']+plan['roads']
 occupied=sum(area(c) for c in cells)
 retains=area(plan['retained'])
 under=sum(area(c) for c in plan['sites'].values())-31*1.5
 checks=[]
 for n,i,a in [(0.,0.,0.),(.5,1.,.5),(1.,1.,1.),(0.,1.,1.)]:
  for k,val in [('Night',n),('Interior',i),('Sign',a)]:root[k]=val
  root.update_tag();b.context.view_layer.update()
  flow=sum(o.data.energy for o in s.objects if o.type=='LIGHT' and o.data.type=='AREA')
  output=[b.data.materials['Ground '+k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value for k in ['Night lantern','Walk','Sign type']]
  checks.append([n,i,a,round(flow,2)]+[round(w,4) for w in output])
 with (R/'Lighting.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('Night Interior Sign LocalLight_W StreetEmitter WalkEmitter SignEmitter'.split());w.writerows(checks)
 qa=dict(bounds=[-225,-175,225,175],objects=len(s.objects),triangles=tri,unique_triangles=sum(unique.values()),fixtures=Counter(q[0] for q in plan['fixtures']),crossings=len(plan['crossings']),entries=len(plan['entrances']),routes=len(routes),tests=len(rows),collisions=[r for r in rows if r[-2]],surface_area=occupied,hold_area=retains,building_area_excluding_hold=under,total_area=occupied+retains+under)
 (R/'QA.json').write_text(json.dumps(qa,indent=2)+'\n')
 print('QA',qa,flush=True)
 assert abs(occupied+retains+under-450*350)<1e-3
 assert checks[0][3]==0 and checks[2][3]>0 and checks[0][4]==0 and checks[2][4]>0
 assert not qa['collisions']
 print('PASS Ground',flush=True)
if standalone:verify()
