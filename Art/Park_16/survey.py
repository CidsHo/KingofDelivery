"""Reopen a saved B1 to measure scene geometry; excludes temporary people only."""
import bpy as b,numpy as np,csv,math
from collections import Counter
from pathlib import Path
R=Path(__file__).resolve().parent
file=Path(b.data.filepath);before=file.stem=='Market';version='P15' if before else 'P16'
S=b.context.scene
def report(name,header,rows):
 with (R/name).open('w',newline='') as f:
  wr=csv.writer(f,lineterminator='\n');wr.writerow(header.split());wr.writerows(rows)
def bounds(o):
 verts=np.array(o.bound_box);m=np.array(o.matrix_world);q=verts@m[:3,:3].T+m[:3,3]
 return q.min(axis=0),q.max(axis=0)
fit=b.data.collections.get('16 Fit')
if fit:
 assert not any(m.is_missing for m in list(b.data.meshes)+list(b.data.objects))
 assert all(t.packed_file for t in b.data.images if t.source=='FILE')
 assert all(f.packed_file for f in b.data.fonts if f.filepath and not f.filepath.startswith('<'))
 assert len(b.data.libraries)==1 and b.data.libraries[0].filepath=='//../../Components/ShopKit.blend'
 reg={r['id']:r for r in csv.DictReader((R.parent/'Components/Registry.csv').open())}
 data=[];used={};stats={};scale=[]
 for o in S.objects:
  name=o.get('part')
  if not name:continue
  if o.name in fit.objects:
   lo,hi=bounds(o);scale.append([o.name,*[round(float(i),4) for i in [*lo,*hi,*(hi-lo)]]])
  assert o.data.library and name==o.data.name
  assert o.data['version']==reg[name]['version']
  assert used.setdefault(name,o.data)==o.data
  stats.setdefault(name,Counter())[o['store']]+=1
  data.append([o.name,name,o.data['version'],*[round(t,7) for t in [*o.location,*o.rotation_euler,*o.scale]],o.users_collection[0].name,o['store'],int(o.name in fit.objects)])
 report('Data/Instances.csv','instance id version x y z rx ry rz sx sy sz collection store test_only',sorted(data))
 report('Checks/Forms.csv','object xmin ymin zmin xmax ymax zmax span_X span_Y span_Z',sorted(scale))
 rows=[]
 for k,d in sorted(stats.items()):
  tri=int(reg[k]['triangles']);rows.append([k,d['F'],d['B'],sum(d.values()),tri,tri*sum(d.values()),reg[k]['slots']])
 report('Checks/Usage.csv','id florist bookshop count source_triangles expanded_triangles slots',rows)
 print('ASSETS',len(used),len(data),'shared',sum(all(v>0 for v in r[1:3]) for r in rows),'tri',sum(r[4] for r in rows),sum(r[5] for r in rows),'omitted',set(reg)-set(used))
 fit.hide_viewport=True
 b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
M=-6.12;low=M+.02;high=M+2.10
# Every evaluated triangle, conservative horizontal bounds for a rectangular continuous passage.
blocks=[];names=[];lookup={}
for o in S.objects:
 if o.type!='MESH' or (fit and o.name in fit.objects):continue
 ob=o.evaluated_get(dg);mn,mx=bounds(ob)
 if mx[2]<low or mn[2]>high or mx[1]<-37 or mn[1]>-5 or mn[0]>-7:continue
 mesh=ob.data
 key=mesh.as_pointer()
 if key not in lookup:
  vv=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',vv)
  ii=np.empty(len(mesh.loop_triangles)*3,'i');mesh.loop_triangles.foreach_get('vertices',ii)
  lookup[key]=(vv.reshape(-1,3),ii.reshape(-1,3))
 vv,ii=lookup[key]
 mat=np.array(ob.matrix_world);p=(vv@mat[:3,:3].T+mat[:3,3])[ii];lo=p.min(1);hi=p.max(1)
 mask=(lo[:,2]<high)&(hi[:,2]>low)
 if mask.any():
  blocks.append(np.column_stack((lo[mask,:2],hi[mask,:2],np.full(mask.sum(),len(names)))));names.append(o.name)
A=np.vstack(blocks)
def result(label,axis,u1,u2,mid,target,vertical):
 # axis 0 = walking in X. Project geometry onto the transverse direction
 n=1-axis;band=A[(A[:,axis]<u2)&(A[:,axis+2]>u1)]
 inside=band[(band[:,n]<=mid)&(band[:,n+2]>=mid)]
 left=band[band[:,n+2]<mid];right=band[band[:,n]>mid]
 if len(inside):
  L=H=mid;a=c=names[int(inside[0,4])]
 else:
  f=left[left[:,n+2].argmax()];g=right[right[:,n].argmin()]
  L=f[n+2];H=g[n];a=names[int(f[4])];c=names[int(g[4])]
 actual=H-L;sym=2*min(mid-L,H-mid)
 print(label,round(actual,3),round(sym,3),a,c,flush=True)
 # Three strips across target envelope, steps not greater than 10 cm.
 if vertical:
  z=[];head=[]
  for pos in np.linspace(u1,u2,math.ceil((u2-u1)*10)+1):
   for v in [-target*.48,0,target*.48]:
    x,y=((pos,mid+v) if axis==0 else (mid+v,pos))
    for dz,out in [(-1,z),(1,head)]:
     ok,p,*_=S.ray_cast(dg,(x,y,M+.3),(0,0,dz),distance=6.)
     out.append(p.z-M if ok else -999.)
  checks.append([label,len(z),round(min(z),4),round(max(z),4),round(min(head)-max(z),4)])
 return [label,'XY'[axis],u1,u2,mid,round(L,4),round(H,4),round(actual,4),round(sym,4),target,a,c]
checks=[]
tests=[('Concourse',1,-35,-6,-18.72,3.2),('Flowers_entry',0,-21.872,-21.152,-17.53,2.2),('Flowers_pass',0,-23.53,-21.157,-17.53,2.2),('Flowers_turn',0,-23.36,-21.56,-17.53,1.8),('Flowers_staff',1,-20.87,-18.03,-23.825,.95),('Books_entry',0,-16.356,-15.314,-30.64,2.2),('Books_cross',0,-16.24,-7.35,-30.64,2.2),('Books_transverse',1,-35.03,-26.35,-11.851,1.45),('Books_turn',0,-12.84,-11.04,-30.64,1.8),('Books_rear',0,-8.993,-7.31,-30.64,2.2)]
results=[result(*test,not before) for test in tests]
report('Checks/'+version+'.csv','zone axis from_m to_m centre_m edge_L edge_R clear_m centred_m target_m left_limit right_limit',results)
if not before:
 report('Checks/Vertical.csv','zone floor_points floor_low_m floor_high_m overhead_m',checks)
 print(checks)
