"""Camera and store-level geometry checks in local metres."""
import json,csv,bpy as b
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree as BVH
R=Path(__file__).resolve().parent
s=b.context.scene;sku=s.name.split()[-1];root=s.objects['CTRL '+sku]
standalone='dot' not in globals()
def table(label,titles,rows):
 with (R/(sku+'_'+label+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerow(titles.split());w.writerows(rows)
cameras=[[sku+'_Inside',398,72,153,409,558,141,16.2,0.0],[sku+'_Front',400,-397,153,400,154,153,18.62,.059],[sku+'_Hand',388,434,153,419,554,119,23,0]]
table('Cameras','Shot X_cm Y_cm Z_cm TargetX_cm TargetY_cm TargetZ_cm Lens_mm ShiftY',cameras)
if not standalone:group('99 Cameras')
for n,x,y,z,u,v,w,l,shift in cameras if not standalone else []:
 cam=db.cameras.new(n);cam.lens=l;cam.shift_y=shift;cam.clip_start=.035
 o=dot('Camera',cam);o.name=n;o.location=x/100,y/100,z/100
 o.rotation_euler=(V((u,v,w))-V((x,y,z))).to_track_quat('-Z','Y').to_euler()
s.camera=s.objects[cameras[0][0]]
def bounds(p):
 return tuple(min(t[j] for t in p) for j in range(3)),tuple(max(t[j] for t in p) for j in range(3))
def contact(a,c,u,v):
 return all(c[j]>u[j]+.000002 and v[j]>a[j]+.000002 for j in range(3))
def verify():
 def set_ctrl(key,val):
  root[key]=float(val);root.update_tag();b.context.view_layer.update()
 def world(o):
  return [o.matrix_world@V(v) for v in o.bound_box]
 def geo(o):
  m=o.to_mesh()
  try:
   p=[o.matrix_world@v.co for v in m.vertices]
   return bounds(p),BVH.FromPolygons(p,[t.vertices[:] for t in m.loop_triangles],all_triangles=True),len(m.loop_triangles)
  finally:o.to_mesh_clear()
 set_ctrl('Closed',0)
 dg=b.context.evaluated_depsgraph_get()
 slats=[];fixed=[];near=[];tris=0;stock=0
 for o in s.objects:
  if o!=root:assert o.parent==root,o.name
  if o.type not in ['MESH','CURVE','FONT']:continue
  t=o.evaluated_get(dg);u,v=bounds(world(t))
  m=t.to_mesh();tris+=len(m.loop_triangles);t.to_mesh_clear()
  stock+=int(o.type=='FONT')
  if o.name.startswith(sku+' Slat '):slats.append(o);continue
  fixed.append((o.name,u,v))
  if contact(u,v,(2.699,.267,.00001),(5.301,.837,4.074)):
   (u,v),tree,_=geo(t);near.append((o.name,u,v,tree))
 assert len(slats)==54
 slats.sort(key=lambda o:o.name)
 ws=[];runs=[];light=[];first=[]
 for j in range(21):
  set_ctrl('Closed',j/20.)
  poses=[];collisions=[];cross=[]
  for o in slats:
   (a,c),mesh,_=geo(o.evaluated_get(dg))
   if j==0:first.append((o.name,a,c))
   if contact(a,c,(3.70,0,.01),(4.30,4.50,2.2)):cross.append(o.name)
   for n,u,v,t in near+poses:
    if contact(a,c,u,v) and mesh.overlap(t):collisions.append(o.name+' / '+n)
   poses.append((o.name,a,c,mesh))
  ws.append([round(j/20,2),round(min(k[1][2] for k in poses)*100,3),len(near),len(cross),len(collisions),' | '.join(collisions)])
 table('Roller','Closed Bottom_cm NearbyFixed Blocks600 Contacts Detail',ws)
 set_ctrl('Closed',0)
 for indoor,sign in [(0,0),(1,0),(0,1),(.5,.5),(1,1)]:
  set_ctrl('Interior',indoor);set_ctrl('Sign',sign)
  vals=[sum(o.data.energy for o in s.objects if o.type=='LIGHT' and ('Sign' in o.name)==k) for k in [False,True]]
  for name in ['Shelf lip','Lamp','Opal sign','Signal']:
   vals.append(b.data.materials[sku+' '+name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value)
  light.append([indoor,sign]+[round(k,4) for k in vals])
 table('Lighting','Interior Sign Interior_W Sign_W ShelfEmitter LampEmitter LogoEmitter SunEmitter',light)
 # Centreline walk, including the last 32 cm to the delivery stance.
 allgeo=fixed+first
 for j in range(49):
  y=j*.1;end=min(4.82,y+.10);width=8;limiter=''
  for n,u,v in allgeo:
   if not contact(u,v,(0,y,.01),(8,end,2.20)):continue
   w=max(0.,2*max(4.-v[0],u[0]-4.))
   if w<width:width=w;limiter=n
  runs.append([round(y*100),round(end*100),round(width*100,2),limiter])
 table('Route','Y0_cm Y1_cm MinSymmetricWidth_cm Limit',runs)
 height=min(a[2] for n,a,c in allgeo if contact(a,c,(2.71,0,.01),(5.29,.825,4.8)))

 obstructions=[n for n,a,c in allgeo if contact(a,c,(3.78,5.19,.9805),(4.12,5.41,1.43))]
 support=[n for n,a,c in allgeo if contact(a,c,(3.78,5.19,.979),(4.12,5.41,.9801))]
 stance=[n for n,a,c in allgeo if contact(a,c,(3.70,4.52,.01),(4.30,5.12,2.2))]
 lowest=min(q[2] for q in runs)
 ext=bounds([p for _,u,v in allgeo for p in [u,v]])
 result={'asset':sku,'root':root.name,'local_mesh_bounds_cm':[[round(i*100,3) for i in p] for p in ext],
 'nominal_cm':[800,780,402],'route_local_cm':[[400,0,0],[400,450,0],[400,482,0]],
 'bottom_clear_cm':round(height*100,3),'entry_cm':min(x[2] for x in runs[:8]),'min_walk_cm':lowest,
 'stance_overlaps':stance,'drop_size_cm':[34,22,45],'drop_local_cm':[395,530,98],
 'drop_support':support,'drop_overlaps':obstructions,'text_objects':stock,'lights':len([o for o in s.objects if o.type=='LIGHT']),'objects':len(s.objects),'triangles':tris,
 'materials':len({m.material.name for o in s.objects for m in o.material_slots if m.material}),'status':'P09 local, static samples'}
 (R/(sku+'_QA.json')).write_text(json.dumps(result,indent=2)+'\n')
 print('STORE CHECK',result,flush=True)
 assert not any(q[4] for q in ws) and ws[0][3]==0 and ws[-1][3]>0
 assert lowest>=60 and result['entry_cm']>=258 and 2.8<=height<=3.2
 assert not obstructions and support and not stance
 assert all(abs(k[j]-light[-1][j]*k[int(j in (3,6,7))])<.001 for k in light for j in range(2,8))
 assert all(abs(minpt-v)<.002 for minpt,v in zip(ext[1],[8,7.8,4.02]))
 assert ext[0][0]>=-.00001 and ext[0][1]>=-.00001
 assert ext[1][2]-ext[0][2]<=4.13 and stock==4
 assert all(o.data.font.packed_file for o in s.objects if o.type=='FONT')
 print('PASS',sku,flush=True)
if standalone:verify()
