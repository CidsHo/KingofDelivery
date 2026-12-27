"""Validate provisional OF_013 walk lane against Blender-evaluated world bounds in local metres."""
import bpy as b,csv,json,math
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene; deps=b.context.evaluated_depsgraph_get()
assert tuple(s['Park_origin_cm'])==(-1900,-3600,0)
entries=[];reserve=[]
for o in s.objects:
 if o.type not in ('MESH','CURVE','FONT') or o.hide_render:continue
 tags=' '.join(k.name for k in o.users_collection)
 if '90 |' in tags:continue
 obj=o.evaluated_get(deps)
 if o.type in ['FONT','CURVE']:
  mesh=obj.to_mesh()
  bounds=[obj.matrix_world @ v.co for v in mesh.vertices]
  obj.to_mesh_clear()
  if not bounds:continue
 else:bounds=[obj.matrix_world @ Vector(v) for v in obj.bound_box]
 x,y,z=[min(p[i] for p in bounds) for i in range(3)]
 X,Y,Z=[max(p[i] for p in bounds) for i in range(3)]
 if o.name.startswith('SM_KOD_A12_LiftFrame'):
  reserve.append((o.name,round(100*(.5*(x+X)-19),3),round(Y*100-3600,3)))
 if z>=2.2 or Z<=.008:continue
 entries.append((x,y,X,Y,o.name))
def at(t):
 left=(-1.,'');right=(15.,'')
 for x,y,X,Y,n in entries:
  if not y-.000001<=t<=Y+.000001:continue
  if X<7 and X>left[0]:left=(X,n)
  elif x>7 and x<right[0]:right=(x,n)
  elif x<=7<=X:raise AssertionError((n,x,y,X,Y,t))
 return [round(k*100,2) for k in (t,left[0],right[0],right[0]-left[0],min(7-left[0],right[0]-7))]+[left[1],right[1]]
snaps=sorted({r for x,y,X,Y,n in entries for r in (y,Y) if -.15<r<15.3}|{-.15,0.,15.,15.3})
stations=sorted(set(snaps+[(a+k)/2 for a,k in zip(snaps,snaps[1:])]+[i*.025 for i in range(-6,613)]))
rows=[at(t) for t in stations]
with (R/'LobbyWidth.csv').open('w',encoding='utf-8-sig',newline='') as fp:
 t=csv.writer(fp,lineterminator='\n');t.writerow('Y_cm Left_cm Right_cm Width_cm HalfWidthAtAxis_cm L R'.split());t.writerows(rows)
assert all(r[4]>=30 for r in rows)
assert all(abs(r[1]-v)<.01 for r,v in zip(sorted(reserve,key=lambda r:r[1]),[-1346,-1054]))
assert len(reserve)==2
assert at(0)[3]>=400
missing=[o.name for o in b.data.images if o.source=='FILE' and not o.packed_file]
assert not missing,missing
report=dict(origin_cm=list(s['Park_origin_cm']),sample_count=len(rows),floor_step_max_mm=2,entry_width_cm=at(0)[3],narrowest=min(rows,key=lambda v:v[3]),axis_min_clearance_cm=min(v[4] for v in rows),door_centres_X_and_north_edge_Y_cm=reserve,packed_images=sum(int(bool(o.packed_file)) for o in b.data.images),missing_files=missing,method='Static gate open, evaluated axis-aligned bounds, 0.8–220 cm height. Refer to README.')
(R/'Lobby.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(report,flush=True)
