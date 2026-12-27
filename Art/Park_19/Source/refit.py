"""Trim affected source blocks in world metres, retaining all other source collections."""
import bpy as b,bmesh,sys,json,os
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];s=b.context.scene
b.context.preferences.filepaths.save_version=0
key=Path(b.data.filepath).stem
if key=='Street':
 root=b.data.collections['KOD Street']
 root.children.unlink(root.children['P17 Lobby'])
 b.data.orphans_purge(do_recursive=True)
lookup={o:c.name for c in b.data.collections for o in c.objects}
records=[];gone=set()
def chop(o,lim):
 global records
 x,y,z,X,Y,Z=lim
 a=o.matrix_world
 if o.type in ['LIGHT','FONT','CURVE']:
  p=a.translation
  if x<p.x<X and y<p.y<Y and z<p.z<Z:gone.add(o)
  return
 if o.type!='MESH':return
 pts=[a@V(p)for p in o.bound_box]
 span=[(min(i),max(i)) for i in zip(*pts)]
 if any(high<=lim[i] or low>=lim[i+3] for i,(low,high) in enumerate(span)):return
 def inside(p):return x<p.x<X and y<p.y<Y and z<p.z<Z
 if all(inside(q) for q in pts):
  gone.add(o);return
 if key=='A' and max(o.dimensions)<1.85:
  if inside((pts[0]+pts[6])/2):gone.add(o)
  return
 if o.data.users>1 or o.data.library:o.data=o.data.copy()
 m=o.data;bm=bmesh.new();bm.from_mesh(m);bm.transform(a)
 old=len(bm.faces)
 # Limit cuts to crossing triangles, retaining the UV and material layers.
 for j,v in enumerate(lim):
  i=j%3
  if not span[i][0]<v<span[i][1]:continue
  normal=V((0,0,0));normal[i]=1
  bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=normal*v,plane_no=normal,dist=.00001)
 faces=[f for f in bm.faces if inside(f.calc_center_median())]
 if faces:
  bmesh.ops.delete(bm,geom=faces,context='FACES')
  if len(bm.faces)==0:gone.add(o)
  else:
   bm.transform(a.inverted_safe());bm.to_mesh(m);m.update()
  records.append([o.name,old,len(faces),len(bm.faces)])
 bm.free()
for o in list(s.objects):
 if o.library or o.type not in ['MESH','LIGHT','FONT','CURVE']:continue
 c=lookup.get(o,'')
 def cut(*lim):
  if o not in gone:chop(o,lim)
 if key=='Street':
  if c.startswith('P08 | Proxy'):continue
  cut(-23.39,-36.06,-.15,-5.09,-21.8,9.3)
  cut(-17.72,-21.801,-.001,-7.48,-13.24,9.3)
  # The cut extends 1 mm below the finish to include shop tile and sill remnants.
 elif key=='Mall':
  cut(-22.8,-35.6,5.35,-5.55,-22.54,10.61)
  cut(-17.66,-21.9,5.2,-7.54,-13.26,25.19)
 elif key=='A':
  if o.name=='P07 Floor slab':o.location.z-=.014
  if o.name.startswith(('P07 Floor slab','P07 Curtain wall')):continue
  cut(-18.02,-41.91,46.792,6.15,-12.921,50.5)
 elif key=='B1':
  if '01 Concourse' in c or '04 Public' in c:
   cut(-25.75,-3.42,-6.11,-7.85,0,-1.805)
   cut(-17.67,-21.85,-6.117,-7.54,-13.33,-1.81)
  if '02 Vertical' in c:cut(-19.35,-22.076,-6.18,-6.88,-13.3,-1.77)
 elif key=='Rail':
  if c.endswith('Concourse'):
   if 'Slabs' not in o.name:
    cut(-29.46,-.55,-6.119,-7.78,1.14,-.44)
    cut(-29.46,1.139,-6.119,-10.05,6.32,-1.72)
    cut(-21.14,6.319,-6.119,-16.21,9.44,-1.72)
    if 'Ticket hall finishes' in o.name:cut(-22.42,-.55,-6.136,-15.01,9.41,-6.118)
    if 'Fare line' in o.name:cut(-29.46,4.48,-6.123,-10.05,6.30,-4)
   else:
    cut(-29.46,-.51,-2.44,-10,6.3,-1.73)
    # Set back station granite where the two shop finishes already run to the sill.
    for x1,x2 in [(-29.25,-22.318),(-15.194,-8.002)]:
     cut(x1,-.30,-6.127,x2,1.,-6.1191)
  if 'Platform screens' in o.name:
   y=2.864 if o.name.endswith('-1') else 12.136
   # Complete removal of the old extruded station names and diagram dots.
   if y<5:cut(-76.1,3.001,-9.207,44.1,3.202,-8.014)
   else:cut(-76.1,11.796,-9.207,44.1,11.999,-8.014)
n=len(gone)
b.data.batch_remove(ids=list(gone))
b.data.orphans_purge(do_recursive=True)
(R/'Checks'/(key+'_cuts.json')).write_text(json.dumps({'removedObjects':n,'intersected':records},ensure_ascii=False))
s.name='P19 '+key
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/(key+'.blend')),compress=True,relative_remap=True)
print('saved',key,n,len(records),len(s.objects),list(o.name for o in s.collection.children)[:8])

