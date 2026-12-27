"""Read back the evaluated Blender meshes, including trim, foliage, hardware and door sweeps."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
from mathutils.bvhtree import BVHTree
import numpy as np
file=Path(b.data.filepath)
before=file.parent.name=='Blocks';g=file.stem=='Lobby'
label='P15' if before else 'Lobby' if g else 'A12'
M=0 if g else 46.8
fit=b.data.collections.get('P17 G Fit' if g else 'P17 A Fit')
if not before:
 assert fit
 assert not any(m.is_missing for m in list(b.data.meshes)+list(b.data.objects)+list(b.data.libraries))
 assert all(i.packed_file for i in b.data.images if i.source=='FILE')
 assert not any([l for l in b.data.libraries if not l.filepath.startswith('//')])
 reg={r['id']:r for p in [C/'Registry.csv',R/'Parts/Registry.csv'] for r in csv.DictReader(p.open())}
 data=[];used={};humans=[]
 for o in s.objects:
  name=o.get('P17_ID')
  if not name:continue
  assert o.data.library and name==o.data.name
  assert o.data['version']==reg[name]['version']
  assert used.setdefault(name,o.data)==o.data
  test=o.name in fit.objects
  data.append([o.name,name,o.data['version'],*[round(t,7) for t in [*o.location,*o.rotation_euler,*o.scale]],o.users_collection[0].name,o['Use'],int(test)])
  if test:humans.append([o.name,*[round(i,4) for i in bounds(o)]])
 table(R/('Data/'+label+'.csv'),'instance id version x y z rx ry rz sx sy sz collection area test_only',sorted(data))
 table(R/('Checks/'+label+'_fit.csv'),'instance xmin ymin zmin xmax ymax zmax',sorted(humans))
 fit.hide_viewport=True
s.frame_set(615);b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
tests=[('Centre',1,-31.3,-26.8,-12,.95),('West',1,-31.3,-26.8,-13.588,.90),('East',1,-31.3,-26.8,-10.413,.90),('West_lift',1,-21.54,-18.68,-13.46,.95),('Centre_exit',1,-26.8,-21.54,-12,2.2)] if g else [
 ('East',0,-10.91,5.36,-29 if before else -29.34,2.20),
 ('Branch',1,-35.64,-27.67,-12 if before else -12.26,2.20),
 ('Lift_to_turn',1,-27.95,-21.04,-12 if before else -12.26,2.20),
 ('West_lift',1,-21.54,-18.68,-13.46,.95),
 ('Junction',0,-12.91 if before else -13.16,-11.11 if before else -11.36,-29.34,1.80),
 ('Office_entry',1,-28.29,-26.66,5.06 if before else 4.92,.95),
 ('Handoff',0,3.12,5.06,-26.74,.95),
 ('Review_entry',0,-11.38,-9.73,-32.60 if before else -32.787,.95),
 ('Review_front',1,-34.74,-32.72,-9.972 if before else -9.897,.95),
 ('Pantry_entry',0,-13.75 if before else -14.31,-12.53,-33.60 if before else -33.70,.95)]
low=M+.018;high=M+2.1
blocks=[];names=[];lookup={};solids=[];leaves=[];verts={}
for o in s.objects:
 if o.type!='MESH' or (fit and o.name in fit.objects) or o.hide_render:continue
 ob=o.evaluated_get(dg);x,y,z,X,Y,Z=bounds(ob)
 if Z<low or z>high+.05 or X<-19 or x>7 or Y<-37 or y>-16:continue
 mesh=ob.data
 key=mesh.as_pointer()
 if key not in lookup:
  vv=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',vv)
  ii=np.empty(len(mesh.loop_triangles)*3,'i');mesh.loop_triangles.foreach_get('vertices',ii)
  lookup[key]=(vv.reshape(-1,3),ii.reshape(-1,3))
 vv,ii=lookup[key];mat=np.array(ob.matrix_world);p=(vv@mat[:3,:3].T+mat[:3,3])
 if o.get('P17_ID','').startswith('Door_'):leaves.append((o,vv,ii))
 elif not before and not g and ((X>4 and x<5.75 and Y>-28.25 and y<-26.61) or (X>-11.12 and x<-9.45 and Y>-33.58 and y<-32.0)):solids.append((o.name,p,ii))
 if z>high:continue
 tris=p[ii];lo=tris.min(1);hi=tris.max(1);mask=(lo[:,2]<high)&(hi[:,2]>low)
 if mask.any():blocks.append(np.column_stack((lo[mask,:2],hi[mask,:2],np.full(mask.sum(),len(names)))));names.append(o.name)
A=np.vstack(blocks)
def result(label,axis,u1,u2,mid,target):
 n=1-axis;band=A[(A[:,axis]<u2)&(A[:,axis+2]>u1)]
 inside=band[(band[:,n]<=mid)&(band[:,n+2]>=mid)]
 left=band[band[:,n+2]<mid];right=band[band[:,n]>mid]
 if len(inside):L=H=mid;a=c=names[int(inside[0,4])]
 else:
  f=left[left[:,n+2].argmax()];h=right[right[:,n].argmin()]
  L=f[n+2];H=h[n];a=names[int(f[4])];c=names[int(h[4])]
 actual=H-L;sym=2*min(mid-L,H-mid)
 print(label,round(actual,3),round(L,3),round(H,3),a,c,flush=True)
 return [label,'XY'[axis],u1,u2,mid,round(L,4),round(H,4),round(actual,4),round(sym,4),target,a,c]
table(R/('Checks/'+label+'.csv'),'zone axis from_m to_m centre_m edge_L edge_R clear_m centred_m target_m left_limit right_limit',[result(*test) for test in tests])
if leaves:
 def tree(pts,ii):return BVHTree.FromPolygons(pts.tolist(),ii.tolist(),all_triangles=True)
 trees=[(n,tree(p,ii)) for n,p,ii in solids if len(ii)]
 rows=[]
 for o,vv,ii in leaves:
  for deg in range(0,91,3):
   m=np.array(Matrix.Translation(o.matrix_world.translation)@Matrix.Rotation(math.radians(deg-90)*(-1 if 'Studio' in o.name else 1)+o.rotation_euler.z,4,'Z'))
   t=tree(vv@m[:3,:3].T+m[:3,3],ii)
   hit=[n for n,q in trees if t.overlap(q)]
   rows.append([o.name,deg,len(hit),'|'.join(hit)])
 print('HITS',sorted(set(q[3] for q in rows if q[2])),flush=True)
 table(R/'Checks/Swing.csv','leaf degrees count objects',rows)
