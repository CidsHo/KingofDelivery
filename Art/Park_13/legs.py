"""Offline runs for the selected store and tower schedule. Metres, X east, Y north."""
from pathlib import Path
import json,csv
R=Path(__file__).resolve().parent
def read(p):return json.loads((R.parent/p).read_text(encoding='utf-8-sig'))
runs={};gates={}
def add(k,v):
 data=dict(z=v['z'],pts=v['pts'])
 assert k not in runs
 runs[k]=data
for file in ['Park_10/Old/Routes.json','Park_10/Row/Routes.json','Park_11/Routes.json','Park_12/Edge/Routes.json']:
 for k,v in read(file).items():
  if v['z']!=0 and not k.startswith(('B12','C09')):continue
  add(k,v)
  if v['z']==0:gates[k]=v['pts'][0]
for k,v in read('Park_08/Routes.json').items():
 if k=='C03':continue
 if k=='C04':v['pts'].insert(0,[-12,-40])
 if k=='036':v['pts'].insert(0,[-20.38,-83.3])
 add('ML1-'+k,v)
for k,v in read('Park_09/Routes.json').items():
 if any(k.endswith('_'+i['id']) and i['shut'] for i in read('Park_09/Inventory.json')):continue
 add('ML'+k,v)
for k,v in read('Park_07/Routes.json')['routes'].items():
 add('A12-'+k,dict(z=46.8,pts=[[x*.01,y*.01] for x,y in v]))
for k,v in read('Park_12/Ground/Routes.json').items():
 if k.startswith(('H_','V_')):add('Road-'+k,v)
for lb,z in [("A01-Car",0),("A12-Car",46.8)]:add(lb,dict(z=z,pts=[[-12,-21],[-13.46,-21],[-13.46,-18.62]]))
gates.update({'A-S':[0,-53],'A-N':[-12,-1],'A-W':[-37,-10],'A-E':[13,-10],'S03':[-21,-79.15]})
assert len(gates)==37,(len(gates),gates)
for k,v in runs.items():
 for a,c in zip(v['pts'],v['pts'][1:]):
  assert a[0]==c[0] or a[1]==c[1],(k,a,c)
for tag,d in [('Routes',runs),('Gates',gates)]:
 (R/(tag+'.json')).write_text(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
print(len(runs),len(gates))
