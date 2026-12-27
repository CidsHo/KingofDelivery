"""Run in a Blender factory session. Check transformed GLB stock and worker handoff."""
from pathlib import Path
import bpy as b
import csv,math,sys
from mathutils import Vector,Euler
R=Path(__file__).resolve().parent;root=R.parent
def csvrows(p):return list(csv.DictReader((R/p).open()))
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.gltf(filepath=str(R/'Delivery/Stock.glb'))
rows={r['instance']:r for r in csvrows('Data/Instances.csv') if r['id'][0:4]=='Book' and r['id'][4:].isdigit()}
seen=set();worst=0;err=0
for o in b.context.scene.objects:
 if o.type!='MESH':continue
 d=rows[o.name];seen.add(o.name)
 assert len(o.data.materials)==1 and len(o.data.color_attributes)>=1
 target=Vector([float(d[k]) for k in ['x','y','z']])
 worst=max(worst,(o.location-target).length)
 M=Euler([float(d[k]) for k in ['rx','ry','rz']]).to_matrix()
 N=o.matrix_world.to_3x3()
 for i,k in enumerate(['sx','sy','sz']):err=max(err,(M.col[i]*float(d[k])-N.col[i]).length)
assert len(seen)==len(rows) and len(b.data.meshes)==16 and worst<.00001 and err<.00001,(len(seen),len(b.data.meshes),worst,err)
evidence=[('Stock',len(seen),len(b.data.meshes),worst,err)]
print(evidence,flush=True)
b.ops.wm.open_mainfile(filepath=str(R/'Scenes/SH_B105_Start.blend'),use_scripts=False)
s=b.context.scene
assert not any('Bay 5 coffee' in c.name for c in b.data.collections)
assert len(b.data.collections['16 05 / Standing references'].objects)==4
assert not any(q.is_missing for q in list(b.data.images)+list(b.data.objects)+list(b.data.meshes))
assert s.camera.name=='P16 CoffeeIn'
sys.path.insert(0,str(root/'Components/Source'))
from placement import Catalog
library=Catalog(root);col=b.data.collections['16 05 / Edit here']
a=library.place(col,'K-Test-A','Book02',(-15,-8,-6.114));c=library.place(col,'K-Test-B','Book02',(-15,-9,-6.114))
assert a.data==c.data and a.data.library and len(b.data.libraries)==1
evidence.append(('TemporaryTwoPlacements',2,1,'',''))
with (R/'Checks/Exchange.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('test objects meshes max_position_error_m max_basis_error'.split());w.writerows(evidence)
