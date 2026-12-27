"""Start on P13 Ground, write only the P14 work copy. Split each intersected pavement and the lower backdrop."""
from pathlib import Path
import bpy as b,csv
from mathutils import Vector as V
R=Path(__file__).resolve().parent
exec((R/'dimensions.py').read_text())
s=b.context.scene
assert (R.parent/'Park_13/Blocks/Ground.blend').resolve()==Path(b.data.filepath).resolve()
holes=[opening(d) for d in flights[:3]]
dead=[];rows=[];totals=[0.,0.]
for o in s.objects:
 if o.type!='MESH':continue
 x,y,z=o.matrix_world.translation
 if o.name.startswith(('P13 Court tree','P13 Garden seat')) and (-72<x<45 and .1<y<14 or 13<x<40 and -53<y<-14 or -44<x<-26 and 15<y<45):dead.append(o);continue
 if 'Grove' in o.name and (-37<x<6 and 16<y<44 or 24<x<36 and -47<y<-32):dead.append(o);continue
 ps=[o.matrix_world@V(p) for p in o.bound_box]
 a,c,h=[min(p[i] for p in ps) for i in range(3)]
 d,e,t=[max(p[i] for p in ps) for i in range(3)]
 if 'Pocket lawn' in o.data.name and (-37<a<0 and 14<c<26 or 23<a<25 and -48<c<-45):
  dead.append(o);continue
 if not o.name.startswith(('P12 Block ','P13 Background ground')):continue
 before=[(a,c,d,e)];after=clips(before,holes)
 if before==after:continue
 assert len(o.data.vertices)==8
 inv=o.matrix_world.inverted();vs=[];fs=[]
 for x0,y0,x1,y1 in after:
  i=len(vs);vs.extend([inv@V((xx,yy,zz)) for zz in [h,t] for xx,yy in [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]])
  fs.extend([tuple(i+k for k in f) for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]])
 me=b.data.meshes.new('P14 trimmed '+o.data.name)
 me.from_pydata(vs,[],fs);me.materials.append(o.data.materials[o.data.polygons[0].material_index]);o.data=me
 area=(d-a)*(e-c)-sum((u-x)*(v-y) for x,y,u,v in after)
 totals[t<-.12]+=area
 rows.append([o.name,len(after),round(area,4)])
print('CUT',rows,totals,'removed',len(dead),flush=True)
assert all(abs(q-13.8*4.4*3)<.002 for q in totals)
with (R/'Checks/Cuts.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Ground','Remaining pieces','Opening_m2']);w.writerows(rows)
with (R/'Checks/Replaced.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Name','Data']);w.writerows([[o.name,o.data.name] for o in dead])
b.data.batch_remove(dead);b.data.orphans_purge(do_recursive=True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(R/'Blocks/Ground.blend'),compress=True)
