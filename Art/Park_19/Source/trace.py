"""Read back actual linked scene, export triangle surfaces for the route camera, and sample walking routes."""
import bpy as b, numpy as np, math, json,os,sys
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parents[1]
D=Path(os.environ.get('KOD_CACHE','/workspace/scratch/p19'));D.mkdir(exist_ok=True,parents=True)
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
shots=json.loads((R/'Data/Shots.json').read_text())
for row in json.loads((R/'Data/Close.json').read_text()):
 name,pos,aim,lens=row
 o=s.objects.get('P19 '+name)
 if o is None:
  data=b.data.cameras.new('P19 '+name)
  o=b.data.objects.new('P19 '+name,data);s.collection.objects.link(o)
 o.data.lens=lens;o.data.clip_start=.027;o.data.clip_end=380
 o.location=pos;o.rotation_euler=(V(aim)-V(pos)).to_track_quat('-Z','Y').to_euler()
 shots=[k for k in shots if k[0]!=name]+[row]
report['objects']=len(s.objects)
for row in shots:
 if row[0]=='Bank':
  row[1]=[-15.06,-24.55,-4.59]
  o=s.objects['P19 Bank'];o.location=row[1];o.rotation_euler=(V(row[2])-V(row[1])).to_track_quat('-Z','Y').to_euler()
(R/'Data/Shots.json').write_text(json.dumps(shots))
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
def register(m):
 if m in mats:return mats[m][0]
 i=len(mats);name=m.name if m else 'default'
 col=[.45,.46,.48];alpha=1.;metal=.0;emit=0.;im=''
 if m:
  col=list(m.diffuse_color[:3]);alpha=m.diffuse_color[3];metal=m.metallic
  if m.use_nodes:
   bs=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
   if bs:
    ac=bs.inputs['Base Color'];col=list(ac.default_value[:3])
    alpha=bs.inputs['Alpha'].default_value
    metal=bs.inputs['Metallic'].default_value
    emit=bs.inputs['Emission Strength'].default_value if sum(bs.inputs['Emission Color'].default_value[:3])>0 or bs.inputs['Emission Color'].is_linked else 0.
    if emit>0 and sum(col)<.15:col=list(bs.inputs['Emission Color'].default_value[:3])
    if m.library and m.library.name=='Details.blend':
     im=name.split('.')[0]
   elif any(n.type=='EMISSION'for n in m.node_tree.nodes):emit=1.6
   elif any(n.type in ['BSDF_GLASS','BSDF_TRANSPARENT']for n in m.node_tree.nodes):alpha=.22
  if 'glass' in name.lower() or 'glazing' in name.lower():alpha=min(.29,alpha)
 mats[m]=(i,name,col,alpha,metal,emit,im)
 return i
regions=[(-43,1,-13.7,5,14,-6.41),(-42,-4,-6.6,0,15,-.32),(-29,-38,-6.55,-1,-2,-.44),(-27,-42,-.35,0,-10,10.88),(-20,-42.2,46.3,6.2,-9,51)]
for o in sorted(valid,key=lambda obj:obj.name):
 if o.type!='MESH' or o.hide_render or not o.data.polygons:continue
 a=np.asarray(o.matrix_world,dtype='f')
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
 res=np.zeros((N,3,9),dtype='f')
 res[:,:,:3]=xyz
 normals=field(m.vertices,'normal')@np.linalg.pinv(a[:3,:3])
 normals/=np.maximum(.0001,np.linalg.norm(normals,axis=1,keepdims=True))
 res[:,:,3:6]=normals[ti]
 if m.uv_layers.active:
  uv=field(m.uv_layers.active.data,'uv',2)
  res[:,:,6:8]=uv[field(m.loop_triangles,'loops',3,np.int32)[mask]]
 ids=np.array([register(mat)for mat in m.materials]or[register(None)])
 mid=field(m.loop_triangles,'material_index',1,np.int32)[mask,0]
 res[:,:,8]=ids[np.minimum(len(ids)-1,mid),None]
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
# Use linked render meshes with real triangles. Narrow strip tests, including tread headroom.
mn=tri[:,:,:3].min(1);mx=tri[:,:,:3].max(1)
keep=np.zeros(len(mn),bool)
def include(r):
 global keep
 keep|=((mn<r[3:]).all(1)&(mx>r[:3]).all(1))
for r in [(-41,3,-13,4,9,-4),(-20,-25.02,-6.55,-2,9,-4),(-18,-36,46.55,3,-18,48.68),(-24,-41,-.31,-5,-16,6.55)]:
 include(r)
objids=np.array(objids)[keep].tolist()
verts=tri[keep,:,:3].copy().reshape(-1,3)
del tri,mn,mx
tree=BVHTree.FromPolygons(verts.tolist(),np.arange(len(verts)).reshape(-1,3).tolist(),all_triangles=True)
def cast(p,d,n):
 hit,normal,idx,dist=tree.ray_cast(V(p),V(d),n)
 return None if hit is None else (round(dist,4),names[objids[idx]],list(hit))
def test(P):
 fails=[];total=0;minclear=.92;noFloor=[]
 for i,(a,b1) in enumerate(zip(P,P[1:])):
  a,b1=V(a),V(b1);step=b1-a
  if abs(step.z)>2:continue
  n=math.ceil(step.length/.125)
  if not n:continue
  right=V((step.y,-step.x,0)).normalized()
  for k in range(n+1):
   p=a+step*(k/n);total+=1
   floor=cast(p+V((0,0,.224)),(0,0,-1),.518)
   if not floor:noFloor.append([i,[round(v,2)for v in p]])
   for z in [.295,.59,1.06,1.53,1.792]:
    for side in [right,-right]:
     hit=cast(p+V((0,0,z)),side,.92)
     if hit:
      minclear=min(minclear,hit[0])
      if hit[0]<.34:fails.append([i,[round(v,3)for v in p],z,hit[0],hit[1]])
   for offset in [0,.298,-.298]:
    q=p+right*offset+V((0,0,.295))
    v=cast(q,(0,0,1),1.51)
    if v:fails.append([i,[round(vv,3)for vv in p],'head',v[0],v[1]])
 return dict(samples=total,limitedSide=minclear,noFloorCount=len(noFloor),noFloor=noFloor[:8],nHits=len(fails),hits=fails[:14],obstacles=sorted(set(it[-1] for it in fails))[:24])
report['samples']={}
for name in ['P15 Walk Metro','P17 Metro 1207','P17 Metro Pantry','P15 Walk EastPlatform','P15 Walk Coffee']:
 report['samples'][name]=test(tracks[name]['path'])
report['samples']['Entrance']=test([[-12.6,-40,0],[-12.6,-20.4,0],[-16.27,-20.4,0]])
report['samples']['Void']=dict(obstructed=[])
for x in np.arange(-22.47,-5.77,.46):
 for y in np.arange(-35.22,-22.76,.46):
  if min(math.hypot(x-X,y-Y) for X in [-21.32,-6.49] for Y in [-33.34,-23.93])<.49:continue
  r=cast((x,y,4.92),(0,0,1),1.43)
  if r:report['samples']['Void']['obstructed'].append([x,y,r[1]])
for k,v in report['samples'].items():print(k,v.get('noFloorCount'),v.get('nHits'),v.get('obstacles'),len(v.get('obstructed',[])))
(R/'Checks'/('Park.json' if full else 'Inspect.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1))


b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
