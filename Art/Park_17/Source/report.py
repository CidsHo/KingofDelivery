"""Collect measured values only after both assemblies have been opened again."""
from pathlib import Path
import csv,json,collections,math
R=Path(__file__).resolve().parents[1]
def rows(k):
 with (R/k).open() as f:return list(csv.DictReader(f))
def out(k,items):
 with (R/k).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(items[0]),lineterminator='\n');w.writeheader();w.writerows(items)
inst=rows('Data/A12.csv')+rows('Data/Lobby.csv')
reg={v['id']:v for f in ['../Components/Registry.csv','Parts/Registry.csv'] for v in rows(f)}
out('Data/Instances.csv',inst)
use=collections.Counter(o['id'] for o in inst)
assert all(r['id'] in use for r in rows('Parts/Registry.csv'))
out('Checks/Usage.csv',[dict(id=k,version=reg[k]['version'],count=v,tests=sum(int(p['test_only']) for p in inst if p['id']==k),triangles=int(reg[k]['triangles']),expanded_triangles=v*int(reg[k]['triangles']),slots=int(reg[k]['slots'])) for k,v in sorted(use.items())])
print('placements',len(inst),'masters',len(use),'tests',sum(int(o['test_only']) for o in inst),'tris',sum(int(reg[k]['triangles']) for k in use))
compare=[]
for a,q in zip(rows('Checks/P15.csv'),rows('Checks/A12.csv')):
 assert a['zone']==q['zone']
 if a['zone']=='Junction':continue
 compare.append(dict(zone=a['zone'],p15=a['clear_m'],p17=q['clear_m'],difference=round(float(q['clear_m'])-float(a['clear_m']),4),centred=q['centred_m'],target=q['target_m']))
out('Checks/Compare.csv',compare)
results=[]
def log(t,k,q):results.append(dict(test=t,result=k,evidence='Park_17/'+q))
for k in ['A12','Lobby']:
 f='Checks/'+k+'.csv'
 for r in rows(f):
  if r['zone']=='Junction':continue
  log(k+' '+r['zone'],'pass' if float(r['centred_m'])>=float(r['target_m']) else 'partial',f)
for k in ['A','G']:
 f='Checks/Path_'+k+'.csv';p=rows(f)
 print(k,len(p),'width',min(float(r['clear_diameter']) for r in p),'head',min(float(r['headroom']) for r in p),'samples',sum(int(r['points']) for r in p))
 for name in sorted(set(v['route'] for v in p)):
  a=[v for v in p if v['route']==name]
  ok=all(float(v['clear_diameter'])>=.95 and float(v['headroom'])>=2.1 and -.025<=float(v['floor_min'])<=float(v['floor_max'])<=.025 for v in a)
  log(k+' static path '+name,'pass' if ok else 'partial',f)
assert len(rows('Checks/Swing.csv'))==62 and not any(int(o['count']) for o in rows('Checks/Swing.csv'))
assert len(rows('Checks/Tracks.csv'))==85 and len(rows('Checks/Inspect_tracks.csv'))==20
assert all(o['status']=='pass' for o in rows('Parts/FBX_Check.csv'))
for t,k in [('1206 and 1207 swept samples','Checks/Swing.csv'),('17 cameras','Checks/Tracks.csv'),('4 inspection cameras','Checks/Inspect_tracks.csv'),('13 FBX round trips','Parts/FBX_Check.csv'),('kit placement','Checks/Usage.csv')]:log(t,'pass',k)
for t in ['UE movement and collisions','UE budget and look','interactive delivery and live elevator']:log(t,'pending','RETURN.md')
out('Checks/Measurements.csv',results)
views=sorted('Park_17/Views/'+p.name for p in (R/'Views').glob('*.png'))
(R/'delivery.json').write_text(json.dumps(dict(task='P17_A12',scene='Park_17/Scenes/Inspect.blend',registries=['Components/Registry.csv','Park_17/Parts/Registry.csv'],instances='Park_17/Data/Instances.csv',measurements='Park_17/Checks/Measurements.csv',views=views),indent=2)+'\n')
