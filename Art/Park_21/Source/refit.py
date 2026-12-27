"""Trim affected source blocks in world metres, retaining all other source collections."""
import bpy as b,bmesh,sys,json,os
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];s=b.context.scene
b.context.preferences.filepaths.save_version=0
key=Path(b.data.filepath).stem
lookup={o:c.name for c in b.data.collections for o in c.objects}
records=[];gone=set()
def chop(o,lim):
 global records
 x,y,z,X,Y,Z=lim
 a=o.matrix_world
 if o.type in ['LIGHT','FONT','CURVE']:
  p=a.translation if o.type=="LIGHT" else a@((V(o.bound_box[0])+V(o.bound_box[6]))*.5)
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
for o in list(s.objects)+[o for o in b.data.objects if key=='Mall' and o.name.startswith('Bake ') and o.name not in s.objects]:
 if o.library:continue
 c=lookup.get(o,'')
 def cut(*lim):
  if o not in gone:chop(o,lim)
 if key=='Street':
  if c.startswith(('06 South wall','07 Sliding','08 Canopy','01A · ML south','23 Kiosk','25 East terminus','26 Graphic banner')):gone.add(o);continue
  if c.startswith(('C02','02 ·','03 ·','04 ·','06 ·','06B','P08 | Proxy')):continue
  if c.startswith(('01 Shell','02 Storefront','03 Furniture','04 Pottery','05 Lighting','06 Loose','04 Replace')):continue
  cut(-7.998,-52.44,-.154,11.815,-36.045,5.999)
  cut(-7.998,-36.08,4.17,11.815,-35.26,5.999)
  cut(3.12,-36.16,-.12,11.814,-34.64,5.999)
  cut(3.82,-36.24,2.58,7.03,-35.26,5.44)
 elif key=='Mall':
  # 306 is a collection instance, its master uses local, unrotated coordinates.
  if c.startswith('Bake'):
   if o.name=='Bake Window bench and chairs':gone.add(o)
   elif not o.name.startswith('Bake Tiles'):cut(5.565,-.23,-.008,8.25,4.593,4.18)
   continue
  cut(-2.151,-33.708,10.815,2.682,-31.162,14.934)
  # Keep the 206 food tenant and its tracks. The two floors have different throat widths.
  if o.name.startswith(('P09 shutter 20','P09 20')) and o.name.split(' ')[2:3] not in (['205'],['206']): 
   if ' 205' not in o.name and ' 206' not in o.name:gone.add(o);continue
  if o.type=='EMPTY' or c.startswith('P09 | Proxy'):continue
  cut(-16.002,-42.174,5.304,5.73,-33.702,10.528)
  cut(1.596,-35.602,5.304,5.48,-33.653,10.48)
  cut(.06,-41.704,10.81,5.68,-33.68,14.964)
  cut(1.64,-41.507,10.467,5.435,-35.445,11.069)
  cut(-5.052,-36.583,6.04,-2.11,-32.74,10.165)
n=len(gone)
b.data.batch_remove(ids=list(gone))
b.data.orphans_purge(do_recursive=True)
(R/'Checks'/(key+'_cuts.json')).write_text(json.dumps({'removedObjects':n,'intersected':records},ensure_ascii=False))
s.name='P21 '+key
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/(key+'.blend')),compress=True,relative_remap=True)
print('saved',key,n,len(records),len(s.objects))
