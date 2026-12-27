"""Re-open the installed Walk scene to check retained drivers, camera poses and relative dependencies."""
import bpy as b,csv
from mathutils import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath).stem=='Walk'
libs={q.name:q for q in b.data.libraries}
assert len(libs)==10 and all(q.filepath.startswith('//../Blocks/') and Path(b.path.abspath(q.filepath)).is_file() for q in libs.values())
assert all(not o.is_missing for o in s.objects)
assert all(q.packed_file for q in b.data.images if q.source=='FILE')
assert all(q.packed_file for q in b.data.fonts if q.filepath and not q.filepath.startswith('<'))
assert 'S03 Store.DisplayName' in s.objects and 'P13 A HVAC' in s.objects
assert len([o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN'])==1
print('Loaded',len(s.objects),flush=True)
checks=list(csv.DictReader((R/'Checks/CameraWalk.csv').open()))
assert len(checks)==28
logs=[]
for minute,stage in [(660,'first'),(660,'lift'),(660,'upper'),(1290,'last')]:
 s.frame_set(minute)
 batch=[q for q in checks if q['Stage']==stage]
 for q in batch:
  cam=s.objects[q['Camera']]
  cam['Walk_m']=float(q['Metres']);cam.update_tag()
 b.context.view_layer.update()
 for q in batch:
  cam=s.objects[q['Camera']]
  err=(cam.matrix_world.translation-V([float(q[j]) for j in 'XYZ'])).length
  assert err<.003,(q,err)
  assert all(fc.driver.is_valid for fc in cam.animation_data.drivers)
  logs.append([q['Camera'],minute,stage,q['Metres'],round(err*1000,4)])
 print(stage,max(q[-1] for q in logs),flush=True)
with (R/'Checks/Reopened.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Camera','Minute','Stage','Metres','Error_mm']);w.writerows(logs)
print('WALK OK',len(libs),len(logs),flush=True)
