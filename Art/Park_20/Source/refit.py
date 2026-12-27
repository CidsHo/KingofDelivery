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
for o in list(s.objects):
 if key=="A" and o.instance_collection:
  x,y,z=o.matrix_world.translation
  if -18.02<x<6.15 and -41.91<y<-12.921 and 46.7<z<50.51:gone.add(o);continue
 if key=="Mall" and o.instance_collection and o.name.startswith(("P09 | 201 ","P09 | 202 ","P09 | 203 ","P09 | 204 ")):
  gone.add(o);continue
 if o.library or o.type not in ['MESH','LIGHT','FONT','CURVE']:continue
 c=lookup.get(o,'')
 def cut(*lim):
  if o not in gone:chop(o,lim)
 if key=='Street':
  if c.startswith(("C03","C04","80 Locator 16")):gone.add(o);continue
  if c.startswith('P08 | Proxy') and not o.name.startswith('A • full'):continue
  cut(-36.52,-52.44,-.155,-16.001,-35.924,10.54)
  cut(-36.52,-36.07,-.155,-23.225,-25.250,10.54)
  cut(-30.26,-25.255,-.155,-18.91,-21.802,10.54)
  cut(-30.35,-42.38,5.32,6.33,-32.0,10.54) if c.startswith('P08 | Proxy') else None
 elif key=='Mall':
  cut(-30.25,-42.25,5.35,-15.98,-21.79,10.53)
  cut(-16.011,-36.12,5.35,-5.045,-21.77,10.53)
 elif key=='A':
  if 'Curtain wall' in o.name:cut(5.81,-39.45,46.795,6.32,-12.95,50.499)
# The former SW descending flight below 3F no longer leads anywhere.
# The 3F to 4F flight keeps its own steps and handrail on top of this finished landing.
if key=='Mall':
 for o in list(s.objects):
  if o.name in ('P09 Flight rail','P09 Stair','P09 Nose'):
   chop(o,(-28.44,-37.29,10.50,-25.14,-31.382,11.91))
 for o in list(s.objects):
  if o.name=='P09 Screed':
   finish=o.data.materials[0];col=o.users_collection[0];break
 def fill(name,x,X,y,Y,z,Z):
  m=b.data.meshes.new(name)
  m.from_pydata([(i,j,k) for k in (z,Z) for i,j in [(x,y),(X,y),(X,Y),(x,Y)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
  m.materials.append(finish);col.objects.link(b.data.objects.new(name,m))
 fill('P20 3F SW landing',-28.396,-25.213,-37.281,-31.359,10.548,10.8)

n=len(gone)
b.data.batch_remove(ids=list(gone))
b.data.orphans_purge(do_recursive=True)
(R/'Checks'/(key+'_cuts.json')).write_text(json.dumps({'removedObjects':n,'intersected':records},ensure_ascii=False))
s.name='P20 '+key
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/(key+'.blend')),compress=True,relative_remap=True)
print('saved',key,n,len(records),len(s.objects),list(o.name for o in s.collection.children)[:8])

