"""Use P14 as immutable input. Each cut operates in the same world grid, including nested mesh batches."""
import bpy as b,bmesh,csv,sys
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parent
s=b.context.scene
f=Path(b.data.filepath)
assert f.parent==R.parent/'Park_14/Blocks'
tag=f.stem
b.context.preferences.filepaths.save_version=0
s.frame_set(615);logs=[]
def cut(o,low,high):
 bm=bmesh.new()
 me=o.data.copy() if o.data.users>1 else o.data
 bm.from_mesh(me);bm.transform(o.matrix_world)
 for p in (low,high):
  for j in range(3):
   v=V((0,0,0));v[j]=1
   bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),dist=.00001,plane_co=V(p),plane_no=v)
 dead=[q for q in bm.faces if all(a-.000001<u<c+.000001 for a,u,c in zip(low,q.calc_center_median(),high))]
 logs.append((o.name,len(dead),low,high));print('CUT',logs[-1],flush=True)
 bmesh.ops.delete(bm,geom=dead,context='FACES')
 if not bm.faces:b.data.objects.remove(o,do_unlink=True)
 else:
  bm.transform(o.matrix_world.inverted());bm.to_mesh(me);me.update();o.data=me
 bm.free()
def remove(o):
 logs.append((o.name,len(o.data.polygons),'unit','unit'))
 b.data.objects.remove(o,do_unlink=True)
if tag=='Rail':
 cut(s.objects['P14 Rail Ticket hall finishes'],(-21.15,-.51,-6.129),(-16.29,-.07,-2.71))
if tag=='Ground':
 cut(s.objects['P13 A HVAC'],(-14.62,-29.58,72.45),(-12.30,-28.78,75.17))
 for k in ['P12 Block 47','P13 Background ground']:cut(s.objects[k],(-43.85,-53.45,-1),(-36.95,-31,1))
 cut(s.objects['P13 Background ground'],(0,-7.77,-1),(7.4,-3.63,1))
 for name in ['P13 Garden seat.050','P13 Court tree.038']:remove(s.objects[name])
if tag=='Gardens':
 cut(s.objects['P14 Gardens Orchard walk'],(-44.6,-42,-.5),(-36.8,-17,2))
 for o in list(s.objects):
  x,y,z=o.location
  if -44.6<x<-36.8 and -42<y<-17 and o.type=='MESH':remove(o)
if tag=='Street':
 cut(s.objects['02B · Granite slabs, drainage and tactile strips'],(-44.22,-60.1,-1),(-36.58,-52,1))
 for name in ['P08 Stone tile.001','P08 Screed.001']:cut(s.objects[name],(0,-7.77,-1),(7.4,-3.63,.01))
 for name in ['Shoe','Slats','Cushion','Distress','Jar','Soil','Stem','Ficus']:
  cut(s.objects['P08 '+name],(.1,-7.81,-1),(7.76,-3.6,3))
 cut(s.objects['A • 06F • office'],(-26.91,-6.22,25.196),(2.91,-5.62,28.33))
 cut(s.objects['A • full height mullions and roof'],(-26.89,-6.25,25.196),(2.89,-5.64,28.33))
 cut(s.objects['A • full height mullions and roof'],(-14.62,-29.27,72.45),(-12.3,-28.86,75.17))
assert len(logs)>0
with (R/'Checks'/('Cuts_'+tag+'.csv')).open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['Part','RemovedFaces','Low','High']);w.writerows(logs)
b.data.orphans_purge(do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'Blocks'/f.name),compress=True)
