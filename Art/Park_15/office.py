"""Restore a 60 cm approach all the way to the existing P07 delivery pad, keeping the door and cabinet fixed."""
from pathlib import Path
import bpy as b,csv
from mathutils import Vector as V,Matrix
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath)==R.parent/'Park_14/Blocks/A.blend'
s.frame_set(615)
log=[]
for col,delta in [('Task chair 03',(0,.193,0)),('Task chair 04',(-.153,0,0)),('07  Work bay details',(-.095,.739,0))]:
 targets=[]
 for o in b.data.collections[col].objects:
  if o.type not in ('MESH','CURVE'):continue
  if col.startswith('07'):
   ctr=o.matrix_world@(sum((V(q) for q in o.bound_box),V())/8)
   if not (o.name.startswith(('Leaf','Planter','Soil')) and 5.1<ctr.x<6.2 and -27.35<ctr.y<-26.09):continue
  targets.append(o)
 print(col,len(targets),flush=True)
 assert len(targets)>4
 old={o:o.matrix_world.copy() for o in targets}
 for o in targets:
  if o.parent not in targets:o.matrix_world=Matrix.Translation(delta)@old[o]
 b.context.view_layer.update()
 for o in targets:
  assert (o.matrix_world.translation-old[o].translation-V(delta)).length<.00004
  log.append([o.name,*delta])
with (R/'Checks/Office.csv').open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['Item','DX_m','DY_m','DZ_m']);w.writerows(log)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(R/'Blocks/A.blend'),compress=False)
