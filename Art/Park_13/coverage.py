"""One line per approved lot. Check actual parts, placement and exterior connections."""
from pathlib import Path
import csv,json,math,hashlib
R=Path(__file__).resolve().parent
def read(n):return json.loads((R/n).read_text(encoding='utf-8-sig'))
def rows(n):return list(csv.DictReader((R/n).open(encoding='utf-8-sig')))
config=read('Sources.json')
metrics=read('Checks/Metrics.json')
legs=read('Routes.json')
qc=rows('Checks/Routes.csv')
assert metrics['runs']==len(legs) and metrics['candidates']==0
assert metrics['segments']==len(qc) and all(int(x['Suspects'])==0 for x in qc)
ext={q['From']:q for q in rows('Checks/Outdoor.csv')}
assert len(ext)==37 and all(x['Checked']=='clear' and float(x['Snap_cm'])<=10 for x in ext.values())
proxy={q['lot']:q for q in rows('Proxy/Map.csv')}
roll=rows('Floors/QA.csv')
assert sum(int(t['Open']) for t in roll)==113 and sum(int(t['ClearSegments']) for t in roll)==895
assert set(x['Floor'] for x in roll)=={'%02d'%i for i in range(6,19)}
names={'A':'A 座与五层商场','B':'蓝灰办公楼','C':'暖木办公楼','S03':'半日茶间'}
names.update({x['Key'][:3]:x['zh-CN'] for x in rows('../Park_10/Old/Strings.csv') if x['Key'].endswith('.Front')})
names.update({x['store']:x['display'] for x in rows('../Park_10/Row/Stores.csv')})
assert set(config)=={q['level'][6:] for q in rows('Checks/Loaded.csv') if q['level'].startswith('Level ')}
reach=read('Journeys.json')
assert len(reach)==54
for k,r in reach.items():
 assert r['from'][-1][:2]==r['to'][0][:2]
 assert abs(sum(math.dist(a,c) for side in ['from','to'] for a,c in zip(r[side],r[side][1:]))-r['distance'])<.001
count=0
with (R/'Coverage.csv').open('w',encoding='utf-8-sig',newline='') as file:
 w=csv.writer(file,lineterminator='\n')
 w.writerow(['Lot','Use','Floors','Usable','Libraries','Outside','ToSouth_m','IndoorCheck','Proxy','Tris'])
 for lot in rows('../Park_04/Site/Lots.csv'):
  i=lot['ID'];q=proxy[i];g={'B':'B01','C':'C01'}.get(i,i)
  if i=='A':
   bank=['Street','Mall','A'];label='商场 01–05，办公 06–18 选层';entry=['A-S','A-N','A-E','A-W'];walk='ML1-036'
  elif i in ['B','C']:
   bank=[i];label='首层大堂与上部双租户选层';entry=[g];walk=g
  elif i[0] in 'HW':
   bank=['Edge'];label='首层交接';entry=[i];walk=i
  else:
   bank=['Street','Props'] if i=='S03' else ['Old' if i[0]=='S' else 'Row']
   label='沿街首层';entry=[i];walk='ML1-036' if i=='S03' else i
  assert walk in legs and all(k in ext for k in entry)
  assert all((R/'Blocks'/(tag+'.blend')).is_file() for tag in bank)
  assert (R/'Proxy'/q['file']).is_file() and hashlib.sha256((R/'Proxy'/q['file']).read_bytes()).hexdigest()==q['sha256']
  assert int(q['floors'])==int(lot['Floors'])
  w.writerow([i,names.get(i,'住宅' if i[0]=='H' else '外围办公'),lot['Floors'],label,' '.join(bank),' '.join(entry),' '.join(ext[j]['Length_m'] for j in entry),walk,q['file'],q['tris']])
  count+=1
assert count==len(proxy)==34 and sum(int(q['tris']) for q in proxy.values())==40512
assert all(f['Open'] in ('0.0','0.5','1.0') for f in rows('Checks/Lift.csv'))
print('Verified',count,'sites,',len(ext),'gates,',len(legs),'runs,',len(qc),'swept segments,',len(reach),'multi-level journeys')
