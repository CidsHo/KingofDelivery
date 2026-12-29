"""Read back actual visibility, opening, shop lights and unscaled slat positions from the master."""
import bpy as b,json,csv,math,collections,os
from pathlib import Path
R=Path(__file__).resolve().parents[1];s=b.context.scene
exec((R/'Source/schedule.py').read_text())
db={r['id']:r for r in csv.DictReader((R/'Data/Trading.csv').open())}
libraryByStore={};info={};trees=[];windows={};issues=[]
for src in (R/'Checks').glob('*.json'):
 if src.stem not in ['Belt','Ground','Details','Row','Old','Street','B','C','Edge','Gardens']:continue
 d=json.loads(src.read_text());info.update(d.get('shops',{}));trees+=d.get('trees',[])
 for k in d.get('shops',{}):libraryByStore[k]=src.stem
 if 'windowFaces'in d:windows[src.stem]=d['windowFaces']
assert set(info)==set(db)
info['S03']['lights']=[(o.name,'Task') for o in s.objects if o.type=='LIGHT' and o.name.startswith('S03_Interior')]
frames={};counts=collections.Counter();samples={}
def check(kind,k,ok,*args):
 counts[kind]+=1
 if not ok:issues.append([frame,k,kind,*args])
# Object names are unique only inside a given library.
objects=collections.defaultdict(dict)
for o in s.objects:
 if o.library:objects[Path(o.library.filepath).stem][o.name]=o
def measure(frame):
 s.frame_set(frame);b.context.view_layer.update()
 v={}
 for k,st in info.items():
  obs=objects[libraryByStore[k]]
  expected={n:value(t,frame,n=='Shutter') for n,t in timetable(db[k]).items()}
  ctl=obs[st['clock']]
  for n,e in expected.items():check('clock',k,abs(ctl[n]-e)<.001,n,ctl[n],e)
  for name,track,rev in st['visible']:
   o=obs[name]
   hide=bool(expected[track])==rev
   check('visible',k,o.hide_render==hide and o.hide_viewport==hide,name,o.hide_render,hide)
  watts=0.
  for name,track in st['lights']:
   energy=obs[name].data.energy;watts+=energy
   check('lamps',k,(energy>.001)==bool(expected[track]),name,energy,track)
  z=[round(obs[t].matrix_world.translation.z,4) for t in st['feet']]
  if frame in [0,615]:samples.setdefault(k,[]).append(z)
  if frame>=615:
   lo,hi=samples[k][:2]
   for f,i,j in zip(z,lo,hi):
    e=i*expected['Shutter']+j*(1-expected['Shutter'])
    check('clearance',k,j-i>2.39 and abs(f-e)<.012,f,e,i,j)
  v[k]={'admit':int(expected['Admit']),'watts':round(watts,2),'foot':z[0],'outside':int(expected['Outside'])}
 frames[frame]=v
 print('AT',frame,sum(v[k]['admit'] for k in v),v['Cafe'],len(issues),flush=True)
for frame in [0,615,1139,1174,1201,1220,1225,1230,1231,1232,1235,1290,1326,1416,1440,446,447,448,450,452]:
 measure(frame)
for k in info:
 check('loop',k,frames[0][k]==frames[1440][k])
print('ISSUES',len(issues),issues[:3],flush=True)
stats={'storeCount':len(info),'lights':sum(len(x['lights']) for x in info.values()),'shutters':sum(len(x['feet']) for x in info.values()),'counts':counts,'issues':issues,'frames':frames,'trees':len(trees),'treeModels':dict(collections.Counter(o[1]for o in trees)),'windowFaces':windows}
(R/'Checks/Hours.json').write_text(json.dumps(stats,ensure_ascii=False,indent=1))
s.frame_set(615)
if not os.getenv('KOD_COLLECT'):assert not issues
