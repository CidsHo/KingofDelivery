"""Trace delivery legs in world metres, with explicit transitions between lift landings."""
from pathlib import Path
import json,csv,math
R=Path(__file__).resolve().parent
def read(p):return json.loads((R/p).read_text())
cfg=read('Routes.json')
lengths={}
def points(name):
 r=cfg[name];return [[round(x,4),round(y,4),r['z']] for x,y in r['pts']]
def distance(p):return round(sum(math.dist(a[:2],c[:2]) for a,c in zip(p,p[1:])),3)
def join(*legs):
 acc=[]
 for x in legs:
  if acc:assert acc[-1]==x[0],(acc[-1],x[0])
  acc+=x[bool(acc):]
 return acc
full={}
def trace(key,go,leave,bank):
 assert go[-1][:2]==leave[0][:2],key
 full[key]={'bank':bank,'distance':round(distance(go)+distance(leave),3),'from':go,'to':leave}
for k in ['036','037','Tea','1201','1202','1203','1204','1205','1208','1209','1210','1211','1212','Wash','Reception','Stair1','Stair2','WestLink']:
 trace('S03-'+k,join(points('ML1-036'),points('A01-Car')),join(points('A12-Car')[::-1],points('A12-'+k)),'A')
for k in ['B1201','B1202','C0901','C0902']:
 trace(k,points(k[0]+'01'),points(k),k[0])
# Commercial lift uses a common waiting point at y = -20.4 on the lobby side, 20 cm before the end of the measured run.
a=points('ML1-036')
go=join(a[:9],points('ML1-Spine')[:2]+[points('ML1-Lift')[0]],points('ML1-Lift'))
go[-1][1]=-20.4
for k in cfg:
 if k[:2]=='ML' and k[2] in '2345' and not k.endswith('Lift'):
  trace(k,go,join(points(k[:3]+'_Lift'),points(k)),'Mall')
(R/'Journeys.json').write_text(json.dumps(full,ensure_ascii=False,separators=(',',':'))+'\n')
with (R/'Checks/Journeys.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['ID','Lift','FromX','FromY','LiftX','LiftY','WalkIn_m','Level_m','WalkOut_m','EndX','EndY','Total_m'])
 for k,r in full.items():
  a,c=r['from'],r['to']
  w.writerow([k,r['bank'],*a[0][:2],*a[-1][:2],distance(a),c[0][2],distance(c),*c[-1][:2],r['distance']])
print('Cross-floor journeys',len(full))
