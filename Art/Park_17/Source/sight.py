"""Independently reload local cameras from the saved master; linked geometry is not needed here."""
from pathlib import Path
import bpy as b,math,json,csv
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
tr=json.loads((R/'Data/Walks.json').read_text())
with b.data.libraries.load(str(R/'Scenes/Park.blend'),link=False) as (a,d):d.objects=list(tr.keys())
for o in d.objects:s.collection.objects.link(o)
rows=[]
for n in [0,-10,-7,-3,-1]:
 for k,q in tr.items():
  o=s.objects[k];o['Walk_m']=q['metres'][n];o.update_tag()
 b.context.view_layer.update()
 for k,q in tr.items():
  o=s.objects[k];a=V(q['target']);a.z+=46.8
  delta=(V(q['path'][n])+V((0,0,1.53))-o.matrix_world.translation).length
  roll=o.rotation_euler.y
  dot=(o.matrix_world.to_quaternion()@V((0,0,-1))).dot((a-o.matrix_world.translation).normalized()) if n==-1 else None
  assert abs(roll)<.0001 and delta<.002 and (dot is None or dot>.999),(k,roll,delta,dot)
  rows.append([k,n,round(delta*1000,4),round(roll,6),dot])
with (R/'Checks/Sight.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('camera index error_mm roll_rad aim_dot'.split());w.writerows(rows)
print('VERIFIED',len(rows),flush=True)
