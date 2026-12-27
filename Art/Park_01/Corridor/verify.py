"""Read-only geometric audit, then export and reimport A11 meshes in memory."""
import bpy as b, csv, json, math
from pathlib import Path
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parent
assert Path(b.data.filepath).stem=='A_OF011_v01'
def csvfile(name,headers,rows):
 with (R/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(headers);w.writerows(rows)
s=b.context.scene
O=b.data.objects
assert all(i.packed_file for i in b.data.images if i.source=='FILE')
assert O['SM_KOD_A12_Backdrop_v01'].hide_render
assert O['Bounce.006'].hide_render
for fr in (1,31,61,91,101,111,121,131):
 s.frame_set(fr)
 cam=s.camera
 print('CAM',fr,cam.name,[round(x*100,2) for x in cam.matrix_world.translation],cam.data.lens)
 if fr>=101:assert abs(cam.location.z-1.53)<1e-5
s.frame_set(101)
g=b.context.evaluated_depsgraph_get()
layout=list(csv.DictReader((R/'Layout.csv').open(encoding='utf-8-sig')))
assert all((O[row['Instance']].matrix_world.translation*100-Vector([float(row[k]) for k in ('Hall_X_cm','Hall_Y_cm','Local_Z_cm')])).length<.001 for row in layout)
print('INSTANCES',len(layout))
for name,nid,kind in [('SM_KOD_A12_Room1205_v01','Office','Office'),('SM_KOD_A12_Room1206_v01','Studio','Studio'),('SM_KOD_A11_DoorSign_Meeting_v01','Meeting','Meeting')]:
 o=O[name];m=o.material_slots[1].material;nt=m.node_tree
 assert nt.nodes['B01_Data'].image.name=='B01_Door_'+nid+'_Data'
 assert nt.nodes['B01_Text'].image.name=='B01_Door_'+kind+'_Text'
 if nid=='Meeting':
  c=o.matrix_world @ (sum((Vector(u) for u in o.bound_box),Vector())/8)
  assert (c*100-Vector((399.5,-391,158))).length<.002
# A sorted static collision proxy, evaluated mesh triangles including bevels.
# Ignore reference objects and intentionally hidden backdrop. Centimetres.
verts=[];polys=[];names=[]
for obj in s.objects:
 if obj.type!='MESH' or obj.hide_render or not obj.name.startswith(('SM_KOD_A12','SM_KOD_A11')):continue
 ev=obj.evaluated_get(g); me=ev.data
 me.calc_loop_triangles(); n=len(verts)
 verts.extend(ev.matrix_world @ v.co * 100 for v in me.vertices)
 for tri in me.loop_triangles:
  polys.append([n+i for i in tri.vertices]);names.append(obj.name)
tree=BVHTree.FromPolygons(verts,polys,all_triangles=True)
def ray(x,y,z,dir):
 p,n,i,d=tree.ray_cast((x,y,z),dir,2000)
 assert p is not None,(x,y,z,dir)
 return round(d,3),names[i]
def width(y,z):
 a=ray(300,y,z,(-1,0,0));d=ray(300,y,z,(1,0,0))
 return round(a[0]+d[0],3),y,z,*a,*d
Z=[3,9,14,24,28,35,50,62,75,84,91,97.6,98,105,109,115,132,153,158,177,190]
out=[]
for lo,hi in [(-610,-10),(-10,0),(0,300)]:
 tests=[width(j+.5,z) for j in range(lo,hi) for z in Z]
 res=min(tests)
 print('WIDTH',lo,hi,res)
 out.append([lo,hi,*res])
 assert res[0]>=179.99
csvfile('Sections',['StartY_cm','EndY_cm','MinSampleWidth_cm','AtY_cm','AtZ_cm','ToWest_cm','WestHit','ToEast_cm','EastHit'],out)
# Test cylinder centres every centimetre. Nearest surface distance for Z=1..190.
verts2=[];tris=[]
for tri in polys:
 v=[verts[i] for i in tri]
 if min(t.z for t in v)>190 or max(t.z for t in v)<1:continue
 # Whole projections of triangles that intersect the vertical band are conservative here.
 verts2.extend(tuple(t) for t in v)
 tris.append(tuple(range(len(verts2)-3,len(verts2))))
# XY separation from orthogonal swept disk centres to the nearest projected mesh edge.
# Full projected triangles may extend beyond the 1..190 range, never narrowing the test.
import numpy as np
vs=np.array(verts2).reshape(-1,3,3)[:,:,:2]
a=vs.reshape(-1,2);d=np.roll(vs,-1,axis=1).reshape(-1,2)-a
r=np.maximum(1e-20,np.sum(d*d,axis=1))
def closest(x,y):
 v=np.array([x,y])-a
 t=np.clip(np.sum(d*v,axis=1)/r,0.,1.)
 return np.sqrt(np.min(np.sum((v-d*t[:,None])**2,axis=1)))
paths=[('Main',[(300,y) for y in range(300,-611,-2)]),('Approach1207',[(x,-460) for x in range(300,351,2)])]
data=[]
for label,pts in paths:
 for x,y in pts: data.append([label,x,y,round(closest(x,y),3)])
 q=min(p[3] for p in data if p[0]==label)
 assert q>31
 print('SWEEP',label,len(pts),q, 'clearance beyond disk', q-30)
csvfile('Clearance',['Leg','X_cm','Y_cm','CentreToObstacle_cm'],data)
for y in [-10.5,-9.5,-5.,-.5,.5]:
 d,n=ray(260,y,50,(0,0,-1))
 assert abs(d-50)<.001
 print('FLOOR',y,d,n)
print('HEADROOM',ray(300,-5,20,(0,0,1))[0]+20)
# New mesh exports only. Preserve the original transforms in the saved .blend.
fbx=R/'FBX';fbx.mkdir(exist_ok=True)
b.ops.object.select_all(action='DESELECT')
rows=[];checks=[]
for item in sorted({r['Source'] for r in layout if r['Source'].startswith('SM_KOD_A11_')}):
 o=O[item];o.matrix_world=Matrix.Identity(4)
 o.select_set(True);b.context.view_layer.objects.active=o;b.context.view_layer.update()
 ev=o.evaluated_get(g); me=ev.data;me.calc_loop_triangles()
 rows.append([item,*[round(v*100,4) for v in ev.dimensions],len(me.loop_triangles),len(me.materials),','.join(m.name for m in me.materials),sum(q['Source']==item for q in layout)])
 b.ops.export_scene.fbx(filepath=str(fbx/(item+'.fbx')),use_selection=True,object_types={'MESH'},apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Y',axis_up='Z',mesh_smooth_type='FACE',use_triangles=True,use_mesh_modifiers=True,bake_anim=False,path_mode='STRIP',use_custom_props=False)
 o.select_set(False)
csvfile('Catalog',['Asset','X_cm','Y_cm','Z_cm','Triangles','Slots','Materials','Instances'],rows)
b.ops.wm.read_factory_settings(use_empty=True)
for name,x,y,z,nt,ns,*_ in rows:
 b.ops.import_scene.fbx(filepath=str(fbx/(name+'.fbx')),use_anim=False)
 obj=b.context.selected_objects[0];mesh=obj.data;mesh.calc_loop_triangles()
 delta=max(abs(u*100-v) for u,v in zip(obj.dimensions,[x,y,z]))
 assert delta<.01 and ns==len(mesh.materials) and nt==len(mesh.loop_triangles) and len(mesh.uv_layers)==1 and obj.location.length<.0001,(name,delta)
 checks.append([name,round(delta,6),len(mesh.loop_triangles),ns,len(mesh.uv_layers),'PASS'])
csvfile('Reimport',['Asset','MaxDimensionDelta_cm','Triangles','Slots','UVs','Status'],checks)
print('PASS',len(checks))
