"""Read back actual linked scene, export triangle surfaces for the route camera, and sample walking routes."""
import bpy as b, numpy as np, math, json,os,sys
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
D=Path(os.environ.get('KOD_CACHE',R/'Cache/check'));D.mkdir(exist_ok=True,parents=True)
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
selected=tracks['P15 Walk South']
cam=s.objects['P15 Walk South']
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
    for n in m.node_tree.nodes:
     if n.type=='TEX_IMAGE' and n.image:
      for f in [Path(n.image.filepath).stem,n.image.name.split('.')[0],name.split('.')[0]]:
       for root in [R,R.parent/'Park_20',R.parent/'Park_19']:
        path=root/'Graphics'/(f+'.png')
        if path.is_file():im=os.path.relpath(path,R)
   elif any(n.type=='EMISSION'for n in m.node_tree.nodes):emit=1.6
   elif any(n.type in ['BSDF_GLASS','BSDF_TRANSPARENT']for n in m.node_tree.nodes):alpha=.22
  if 'glass' in name.lower() or 'glazing' in name.lower():alpha=min(.29,alpha)
 mats[m]=(i,name,col,alpha,metal,emit,im)
 return i
regions=[(-23,-86,-.31,2,-76,2.8),(-2,-80,-.32,2,-53,2.65),(-36,-56,-.35,12,-18,3),(-18,-43,5.6,8,-18,8.33),(1,-42,-.16,5.9,-33.15,13.17),(-22,-34,10.4,6,-29,13),(-18,-28,46.4,-6,-19.,49)]
F=open(D/'visual.f32','wb');Q=open(D/'tri.f32','wb');I=open(D/'index.npy.raw','wb')
count=0;num=0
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
 qa=any((lo<r[3:]).all() and (hi>r[:3]).all() for r in regions)
 size=max(hi-lo)
 exterior=lo[2]<87 and hi[2]>-.3 and lo[0]<36 and hi[0]>-70 and hi[1]>-101 and lo[1]<3
 view=exterior and (size>=1.6 or (size>.044 and hi[0]>-44 and lo[0]<14 and lo[1]<-13 and (hi[2]>46 and lo[2]<51 or lo[2]<7.1)) or qa and size>.009)
 if not qa and not view:continue
 m=o.data
 pts=field(m.vertices,'co')@a[:3,:3].T+a[:3,3]
 ti=field(m.loop_triangles,'vertices',3,np.int32)
 if not ti.size:continue
 xyz=pts[ti];mn=xyz.min(1);mx=xyz.max(1)
 if qa:
  mask=np.zeros(len(ti),bool)
  for r in regions:mask|=((mn<r[3:]).all(1)&(mx>r[:3]).all(1))
  if mask.any():
   names.append((o.library.name if o.library else '')+'/'+o.name)
   xyz[mask].tofile(Q);n=int(mask.sum());count+=n
   np.full(n,len(names)-1,dtype='i').tofile(I)
 if not view:continue
 c=(mn+mx)*.5;x,y,z=c.T;size=(mx-mn).max(1)
 def near(X,Y):return (x-X)**2+(y-Y)**2
 close=np.minimum.reduce([near(-20.4,-83.6),near(-8.4,-25.7),near(-25,-37),near(-14,-20),near(0,-53)])
 mask=((mx[:,2]>-.7)&(mn[:,2]<12)&(mn[:,1]<-10)&(mx[:,1]>-114)&(mn[:,0]<44)&(mx[:,0]>-70)&((size>.305)|((size>.063)&(y<-16)&(x>-41)&(x<9))|((size>.017)&(close<22))|(close<4)))|((mx[:,2]>11.9)&(mn[:,2]<99)&((size>1.37)|((mn[:,2]<52)&(mx[:,2]>46)&(x>-20)&(x<6)&(y<-16)&(y>-36)&((size>.039)|(close<10)))))
 if not mask.any():continue
 ti=ti[mask];xyz=xyz[mask];N=len(ti)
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
 res.tofile(F);num+=N
F.close();Q.close();I.close()
np.save(D/'index',np.fromfile(D/'index.npy.raw',dtype='i'))
(D/'names.json').write_text(json.dumps(names))
(D/'mats.json').write_text(json.dumps(list(mats.values())))
print('surfaces',count,num,len(names),flush=True)
report.update(qaTriangles=count,viewTriangles=num)
(R/'Checks'/'Park.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))
