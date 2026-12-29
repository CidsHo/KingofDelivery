"""Self-contained offline player review made from matching Cycles frames."""
from pathlib import Path
import base64,csv,json,subprocess as sub
from schedule import timetable
R=Path(__file__).resolve().parents[1]
data={}
def src(key):
 if key not in data:
  old=key.startswith('old/')
  f=(R.parent/'Park_23' if old else R)/'Views'/(key.split('/')[-1]+'.png')
  assert f.exists(),f
  jpg=sub.check_output(['convert',str(f),'-sampling-factor','4:4:4','-quality','95','jpg:-'])
  data[key]='data:image/jpeg;base64,'+base64.b64encode(jpg).decode()
 return key
slides=json.loads((R/'Data/Plates.json').read_text())
for group in slides:
 for card in group['shots']:
  src(card[0])
for r in slides:
 assert all(key.startswith('old/') or key.rsplit('_',1)[1].isdigit() for key,label in r['shots'])
rows=list(csv.DictReader((R/'Data/Trading.csv').open()))
for r in rows:r['tracks']=timetable(r)
plates=[]
for file in ('Views/Trees.png','Graphics/Interiors.png'):
 jpg=sub.check_output(['convert',str(R/file),'-sampling-factor','4:4:4','-quality','91','jpg:-'])
 plates.append('data:image/jpeg;base64,'+base64.b64encode(jpg).decode())
occupancy=json.loads((R/'Data/Occupancy.json').read_text())
payload=json.dumps(dict(photos=data,shows=slides,stores=rows,plates=plates,occupancy=occupancy),ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
(R/'Review.html').write_text((R/'Source/Review.html.in').read_text().replace('/*DATA*/',payload))
print(len(slides),len(data),len(rows))
