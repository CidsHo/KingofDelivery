"""Straight-line clock sampler and row-keyed CSV for gameplay handoff. No Blender dependency."""
from pathlib import Path
import json,csv,math
from schedule import timetable,minute,value
R=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((R/'Data/Trading.csv').open()))
assert len(rows)==len({k['id'] for k in rows})==27
events=[];opened=[0]*1440;tests=0;examples={}
for row in rows:
 k=row['id'];a=minute(row['open']);z=minute(row['close'])
 table=timetable(row)
 for m in range(1440):
  q={n:value(t,m,n=='Shutter')for n,t in table.items()}
  assert q['Admit']==int(a<=m<z) and q['Task']>=q['Admit']>=q['Outside']
  assert q['Last']<=q['Admit'] and q['Admit']==q['Sign']
  assert not(q['Shutter'] and q['Admit']) and not(q['Plate'] and (q['Shutter']!=1 or q['Admit']))
  opened[m]+=int(q['Admit']);tests+=1
 for m in sorted({x for t in table.values()for x,v in t}):
  events.append([k+'_'+str(m).zfill(4),k,m]+[int(value(t,m,n=='Shutter')) for n,t in table.items()])
 assert all(t[0][1]==t[-1][1]for t in table.values())
with (R/'Data/ShopEvents.csv').open('w',encoding='utf-8',newline='')as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Name','ShopId','Minute',*table]);w.writerows(events)
with (R/'Data/RoomLights.csv').open('w',encoding='utf-8',newline='')as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Name','RoomType','Channel','Minute','Emission'])
 for mat,points in json.loads((R/'Data/Occupancy.json').read_text()).items():
  use,num=mat.split()[-2:];assert points[0][1]==points[-1][1] and all(i[0]<j[0] for i,j in zip(points,points[1:]))
  for m,v in points:w.writerow([f'{use}_{num}_{m:04}',use,int(num),m,v])
for m in (0,446,450,615,1140,1200,1220,1225,1230,1231,1235,1290,1320,1410):
 examples[f'{m//60:02}:{m%60:02}']=opened[m]
summary={'stores':len(rows),'admissionMinuteChecks':tests,'keys':len(events),'openAt':examples}
print(summary)
(R/'Checks/Schedule.json').write_text(json.dumps(summary,indent=1))
