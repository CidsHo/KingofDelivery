"""Extract the visible street solids, including linked mesh instances, from the open Blender scene."""
import bpy as b,numpy as np,json,os,time,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=Path(os.getenv('KOD_CACHE',R/'Cache'));D.mkdir(parents=True,exist_ok=True)
s=b.context.scene;s.frame_set(615)
links=[]
for lib in b.data.libraries:
 p=Path(b.path.abspath(lib.filepath,library=lib.parent)).resolve()
 links.append([os.path.relpath(p,R),p.exists()])
missing=[o.name for o in b.data.objects if o.is_missing]
missingFiles=[o.name for o in b.data.images if o.source=='FILE' and o.filepath and not o.packed_file and not Path(b.path.abspath(o.filepath,library=o.library)).is_file()]
print('LINKS',links,missing,missingFiles,flush=True)
assert all(t[1] for t in links) and not missing
def field(d,key,kind='f'):
 a=np.empty(len(d)*3,dtype=kind);d.foreach_get(key,a)
 return a.reshape(-1,3)
valid=set()
def collect(c):
 if c.hide_render:return
 valid.update(c.objects)
 for ch in c.children:collect(ch)
collect(s.collection)
instances=[]
for it in b.context.evaluated_depsgraph_get().object_instances:
 if it.is_instance and it.object.type=='MESH' and not it.object.original.hide_render:
  o=it.object.original
  if o.type=='MESH':instances.append((o,np.array(it.matrix_world,dtype='f')))
names=[];objs=[];n=0
f=open(D/'geo.bin','wb');fid=open(D/'objects.bin','wb')
used={};colmap={o:c.name for c in b.data.collections for o in c.objects}
for o,a in [(o,np.asarray(o.matrix_world,dtype='f')) for o in sorted(valid,key=lambda o:o.name) if o.type=='MESH' and not o.hide_render]+instances:
 v=np.array(o.bound_box)@a[:3,:3].T+a[:3,3];lo=v.min(0);hi=v.max(0)
 lib=o.library.name.split('.')[0] if o.library else 'park'
 coll=colmap.get(o,"-")
 if lib in ('Belt','Streetlife','Planting','Stock') or coll.startswith('22 '):
  key=o.data.name
  if key not in used:used[key]=[len(o.data.polygons),0]
  used[key][1]+=1
 if lo[0]>226 or hi[0]<-226 or lo[1]>176 or hi[1]<-176 or lo[2]>2.25 or hi[2]<-.16:continue
 m=o.data
 if not len(m.polygons):continue
 pos=field(m.vertices,'co')@a[:3,:3].T+a[:3,3]
 ti=field(m.loop_triangles,'vertices','i')
 z=pos[:,2][ti]
 ti=ti[(z.min(1)<2.25)&(z.max(1)>-.16)]
 if not len(ti):continue
 key=lib+'/'+o.name
 pos[ti].tofile(f);np.full(len(ti),len(names),dtype='i').tofile(fid);n+=len(ti)
 names.append(key);objs.append([key,coll,lo.round(3).tolist(),hi.round(3).tolist()])
f.close();fid.close()
for k,t in [('names',names),('objects',objs)]: (D/(k+'.json')).write_text(json.dumps(t,ensure_ascii=False))
result=dict(scene=s.name,libraries=links,missing=missing,images=missingFiles,visible=len(valid),instances=len(instances),extractedMeshes=len(names),triangles=n)
print('STREET',s.name,n,len(names),flush=True)
if s.name.startswith('P23'):
 (R/'Checks/Links.json').write_text(json.dumps(result,ensure_ascii=False,indent=1))
 (R/'Checks/Stock.json').write_text(json.dumps(used,ensure_ascii=False,indent=1))
