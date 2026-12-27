"""Read back actual linked scene, export triangle surfaces for the route camera, and sample walking routes."""
import bpy as b, numpy as np, math, json,os,sys
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parents[1]
D=Path(os.environ.get('KOD_CACHE','/workspace/scratch/p20'));D.mkdir(exist_ok=True,parents=True)
s=b.context.scene
s.frame_set(615)
L=[]
for l in b.data.libraries:
 p=Path(b.path.abspath(l.filepath,library=l.parent)).resolve()
 L.append([l.name,os.path.relpath(p,R),p.exists()])
report={'scene':s.name,'objects':len(s.objects),'libraries':L,'missing':[x.name for x in b.data.objects if x.is_missing]}
print('BINDINGS',report,flush=True)
assert not report['missing'] and all(l[-1] for l in L)
full=s.name.endswith('Park')
tracks=json.loads((R/'Data/Walks.json').read_text())
selected=tracks['P15 Walk Metro']
cam=s.objects['P15 Walk Metro']
report['cameraError']=0.
for station,p in zip(selected['metres'],selected['path']):
 cam['Walk_m']=station;cam.update_tag();b.context.view_layer.update()
 e=(cam.matrix_world.translation-V((p[0],p[1],p[2]+1.53))).length
 report['cameraError']=max(report['cameraError'],e)
cam['Walk_m']=0;cam.update_tag();b.context.view_layer.update()
print('camera',report['cameraError'],flush=True)
def field(d,key,n=3,kind=np.float32):
 a=np.empty(len(d)*n,dtype=kind)
 d.foreach_get(key,a)
 return a.reshape(-1,n)
valid=set()
def collect(c):
 if c.hide_render:return
 valid.update(c.objects)
 for q in c.children:collect(q)
collect(s.collection)
mats={};names=[];arrays=[];objids=[];rg=[];triangles=0
regions=[(-43,1,-13.7,5,14,-6.41),(-42,-4,-6.6,0,15,-.32),(-29,-38,-6.55,-1,-2,-.44),(-37,-56,-.35,8,-8,10.88),( -25,-80,-.35,2,-55,2.1),(-20,-42.2,46.3,6.2,-9,51)]
instances=[]
for it in b.context.evaluated_depsgraph_get().object_instances:
 if it.is_instance and it.object.type=='MESH':
  o=it.object.original
  if o.hide_render or o.type!='MESH' or not hasattr(o.data,'vertices'):continue
  instances.append((o,np.array(it.matrix_world,dtype='f')))
report['instancedMeshes']=len(instances)
for o,a in [(o,np.asarray(o.matrix_world,dtype='f')) for o in sorted(valid,key=lambda obj:obj.name) if o.type=='MESH' and not o.hide_render and o.data.polygons]+instances:
 bc=np.array(o.bound_box)@a[:3,:3].T+a[:3,3]
 lo=bc.min(0);hi=bc.max(0)
 if not any((lo<r[3:]).all() and (hi>r[:3]).all() for r in regions):continue
 m=o.data
 pts=field(m.vertices,'co')@a[:3,:3].T+a[:3,3]
 ti=field(m.loop_triangles,'vertices',3,np.int32)
 if not ti.size:continue
 xyz=pts[ti];mn=xyz.min(1);mx=xyz.max(1)
 mask=np.zeros(len(ti),bool)
 for r in regions:mask|=((mn<r[3:]).all(1)&(mx>r[:3]).all(1))
 if not mask.any():continue
 xyz=xyz[mask];ti=ti[mask];N=len(ti)
 res=xyz
 names.append((o.library.name if o.library else '')+'/'+o.name)
 objids.extend([len(names)-1]*N)
 arrays.append(res)
tri=np.concatenate(arrays)
del arrays
tri.tofile(D/'tri.f32')
(D/'mats.json').write_text(json.dumps(list(mats.values())))
np.save(D/'index',np.array(objids,dtype='i'))
(D/'names.json').write_text(json.dumps(names))
print('surfaces',len(tri),len(names),flush=True)

(R/'Checks'/'Park.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
