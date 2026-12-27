"""Final A12 pass after scripts, before QA. Retain the shared lobby seat, clear the staff access."""
import bpy as b
from pathlib import Path
s=b.context.scene
assert s.get('P07') and not s.get('P07_Seat')
s['P07_Seat']='North directory'
moved=[]
for o in list(s.objects):
 if o.name.startswith(('Return bench','Bench bracket')) and -42<o.location.y<-41:
  o.location.x+=1.106;o.location.y+=25.602;moved.append(o.name)
assert len(moved)==3,moved
# Continue the existing view beyond the north and west windows.
R=Path(__file__).resolve().parent
outlook=b.data.collections.new('P07 | Outlook • P04 B+C');s.collection.children.link(outlook)
with b.data.libraries.load(str(R.parent/'Park_04/Site/P04_District.blend'),link=False) as (src,dst):
 dst.objects=[v for v in src.objects if v.startswith(('B / ','C / ','B • ','C • ')) or v in ['H01','H02','H03','H04','H05','H06','H07','R06','R11','R14','R15']]
for o in dst.objects:outlook.objects.link(o)
outlook['Note']='Remove this group when mounting the district'
print('Added exterior',len(dst.objects),flush=True)
import csv
from mathutils import Vector as V
# Keep the cameras on the walking side of the open leaf.
updates={
 'Architect':((-18.74,-12.517,1.53),(-23.152,-9.426,1.34),21),
 'Finance':((-4.976,-12.736,1.53),(-1.235,-9.101,1.298),21),
 'Private':((-15.818,-26.765,1.53),(-17.644,-26.135,1.269),20),
 'Reading':((-24.245,-17.605,1.53),(-27.827,-18.554,1.35),19),
 'Photo':((.214,-17.858,1.53),(3.711,-16.389,1.351),23),
 'West':((-20.132,-23.27,1.53),(-24.713,-26.287,1.275),20),
 'Lounge':((-9.794,-38.373,1.53),(-6.805,-37.928,1.247),19),
 'Wash':((-6.161,-17.002,1.53),(-4.16,-18.832,1.392),19),
 'Stair':((-16.417,-17.022,1.53),(-18.747,-17.627,1.424),19)}
rows=list(csv.reader((R/'Cameras.csv').open()))
for j,r in enumerate(rows):
 if r[0] not in updates:continue
 p,t,f=updates[r[0]];cam=s.objects['P07 '+r[0]]
 cam.location=(*p[:2],p[2]+46.8)
 cam.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
 cam.data.lens=f
 rows[j]=[r[0],round(p[0]*100),round(p[1]*100),4833,round(t[0]*100),round(t[1]*100),round((46.8+t[2])*100),f]
with (R/'Cameras.csv').open('w',newline='') as f:csv.writer(f,lineterminator='\n').writerows(rows)
s.frame_set(660)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
