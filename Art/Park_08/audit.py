"""Reopen the built ground floor, check character clearance + attached controls."""
import bpy as b,json,sys,csv
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
assert s['P08']
print('Missing',[(i.name,i.filepath) for i in b.data.images if i.source=='FILE' and not i.packed_file],flush=True)
print('Bad fonts',[i.name for i in b.data.fonts if i.filepath and not i.filepath.startswith('<') and not i.packed_file],flush=True)
for k in s.collection.children:
 if k.name.startswith(('P08','P05','01D','07 ·')):print(k.name,len(k.all_objects),flush=True)
assert not [i for i in b.data.images if i.source=='FILE' and not i.packed_file]
assert all(i.packed_file for i in b.data.fonts if i.filepath and not i.filepath.startswith('<'))
with (R/'Checks/Channels.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Minute Root Interior Sign Opening'.split())
 for t in [660,1095,1290,0]:
  s.frame_set(t)
  for name in ['S03 | Controls','C01 | Controls','C02','CTRL C03','C04 Root']:
   o=s.objects[name]
   w.writerow([t,name,round(o['Interior'],4),round(o['Sign'],4),round(1-o['Closed'] if 'Closed' in o else o['Open'],4)])
s.frame_set(660)
exec(compile((R/'sweep.py').read_text(),'sweep.py','exec'),globals())
