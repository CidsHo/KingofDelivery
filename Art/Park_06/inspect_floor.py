"""Read back an integrated P06_A12 scene. Inspect both hinges and export a navigational cutaway for review."""
from pathlib import Path
import bpy as b,csv,math,numpy as np,os
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree as BVH
root=Path(__file__).resolve().parent
s=b.context.scene
assert s.get('P06_final')
s.frame_set(600)
dg=b.context.evaluated_depsgraph_get()
def vtx(mesh,mt):
 v=np.empty(len(mesh.vertices)*3,dtype='f');mesh.vertices.foreach_get('co',v)
 return (v.reshape(-1,3)@np.asarray(mt.to_3x3()).T)+np.asarray(mt.translation)
def geom(o):
 ev=o.evaluated_get(dg);mesh=ev.to_mesh()
 try:
  return vtx(mesh,ev.matrix_world),[tuple(t.vertices) for t in mesh.loop_triangles]
 finally:ev.to_mesh_clear()
def tree(v,t):return BVH.FromPolygons(v.tolist(),t,all_triangles=True,epsilon=0)
def sweep(door,pivot,opened,sign,portal):
 P=np.asarray(pivot.matrix_world.translation)
 moving={o.name:geom(o) for o in pivot.children if o.type in ['MESH','CURVE']}
 assert moving
 lo=np.array([portal[0]-.61,portal[1]-.30,46.814])
 hi=np.array([portal[0]+.61,portal[1]+.30,48.9])
 fixed=[]
 for o in s.objects:
  if o.name in moving or o.type not in ('MESH','FONT','CURVE','SURFACE') or o.hide_render:continue
  ev=o.evaluated_get(dg)
  world=ev.matrix_world
  bb=np.array([world@V(v) for v in ev.bound_box])
  if np.any(bb.max(0)<P+[-1.15,-1.15,-.16]) or np.any(bb.min(0)>P+[1.15,1.15,2.25]):continue
  v,t=geom(o)
  if t:fixed.append((o.name,v.min(0),v.max(0),tree(v,t)))
 print('SWEEP',door,'pivot',P,'parts',len(moving),len(fixed),flush=True)
 results=[]
 for angle in range(0,opened+1,2):
  r=math.radians((angle-opened)*sign);sn,cs=math.sin(r),math.cos(r)
  rot=np.array([[cs,sn,0],[-sn,cs,0],[0,0,1]])
  pairs=[];blocking=[]
  for label,(v,t) in moving.items():
   p=(v-P)@rot+P;mn=p.min(0);mx=p.max(0)
   if (mx>lo).all() and (mn<hi).all():blocking.append(label)
   mt=None
   for name,a,c,st in fixed:
    if (mn<c).all() and (mx>a).all():
     if mt is None:mt=tree(p,t)
     if mt.overlap(st):pairs.append(label+' / '+name)
  results.append([door,angle,len(moving),len(fixed),len(pairs),' | '.join(pairs),int(not blocking),' | '.join(blocking)])
 print('SWEEP',door,'pairs',sorted(set(row[5] for row in results))[:6],'first pass',next(row[1] for row in results if row[6]),flush=True)
 return results
P=next(o for o in s.objects if o.name.startswith('Hinge pivot') and o.parent and o.parent.name=='P06 Parent Pantry')
rows=sweep('Pantry',P,164,-1,(-13,-33.6))+sweep('1207',s.objects['Hinge 1207 | open 96'],96,1,(-11,-32.6))
with (root/'Checks/Sweep.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('Door Deg Moving Static Candidates Contacts Clear600 BandIntrusions'.split());w.writerows(rows)
# Geometry-only cutaway generated from placed objects. Drop sub-centimetre hardware, full shell far context and ceiling.
palette={};meshrooms={};n=0
def bucket(name):
 if name not in meshrooms:meshrooms[name]=([],[],[])
 return meshrooms[name]
def col(m):
 name=m.name if m else 'Default'
 if name not in palette:
  rgba=list(m.diffuse_color) if m else [.8,.8,.8,1]
  if m and m.use_nodes:
   p=m.node_tree.nodes.get('Principled BSDF')
   if p and not p.inputs['Base Color'].is_linked:rgba=list(p.inputs['Base Color'].default_value)
  if 'lass' in name:rgba=[.23,.51,.53,.35]
  for key,c in [('carpet',(.21,.23,.22)),('Carpet',(.21,.23,.22)),('oak',(.54,.35,.21)),('walnut',(.21,.08,.038)),('ash',(.5,.35,.2)),('Walnut',(.18,.099,.056))]:
   if key in name:rgba=[*c,1.]
  palette[name]=(len(palette),rgba)
 return palette[name][0]
for it in dg.object_instances:
 o=it.object
 if o.type!='MESH' or o.hide_render:continue
 mt=it.matrix_world.copy()
 v=np.array([mt@V(v) for v in o.bound_box]);u=v.min(0);a=v.max(0)
 if u[2]>48.6 or a[2]<46.771 or u[0]<-16.8 or a[0]>6.25 or u[1]<-36.65 or a[1]>-19.72:continue
 if np.max(a-u)<.074 or np.sort(a-u)[-2]<.014:continue
 data=o.original.data
 if not isinstance(data,b.types.Mesh) or len(data.vertices)>340 or not data.polygons:continue
 p=vtx(data,mt)
 mid=(u+a)/2
 if mid[0]<-13.05 and mid[1]<-31:grp='Pantry'
 elif mid[0]>-10.95 and mid[1]<-31.34:grp='1207'
 elif mid[0]>=-9 and mid[1]>-28.22:grp='East'
 else:grp='Hall'
 vs,fs,js=bucket(grp)
 i=len(vs)
 vs.extend([(round(x,4),round(y,4),round(min(z-46.8,1.46),4)) for x,y,z in p])
 ma=col(o.active_material)
 for face in data.polygons:fs.append(tuple(a+i for a in face.vertices));js.append(ma)
 n+=1
print('Collected',n,'objects',len(palette),'materials',flush=True)
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name='P06 | Spatial reference | capped 146 cm'
s['Note']='Simplified spatial study. XY in metres, Z local to 12F. Full source P06_A12.blend.'
ms=[]
for key,(i,color) in palette.items():
 m=b.data.materials.new(key);m.diffuse_color=color;ms.append(m)
for k,(pts,faces,indices) in meshrooms.items():
 me=b.data.meshes.new(k);me.from_pydata(pts,[],faces);me.validate()
 for m in ms:me.materials.append(m)
 for f,j in zip(me.polygons,indices):f.material_index=j
 o=b.data.objects.new('P06 | '+k,me);s.collection.objects.link(o)
s.render.engine='BLENDER_WORKBENCH';s.display.shading.color_type='MATERIAL';s.display.shading.light='STUDIO'
s.display.shading.show_cavity=True;s.display.shading.cavity_type='WORLD'
s.display.shading.show_shadows=True
s.render.resolution_x=1600;s.render.resolution_y=1200
cam=b.data.cameras.new('Plan');cam.type='ORTHO';cam.ortho_scale=24.5
o=b.data.objects.new('Plan',cam);s.collection.objects.link(o);o.location=(-5.05,-28.2,29);s.camera=o
for sc in b.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':
   ar=a.spaces.active;ar.region_3d.view_perspective='CAMERA';ar.shading.type='SOLID';ar.shading.color_type='MATERIAL';ar.overlay.show_overlays=False
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Scenes/P06_Cutaway.blend'),compress=True)
