"""Run on the re-opened all-level file. Evaluate all geometry including collection instances."""
import json,sys,math,csv
from pathlib import Path
from mathutils import Vector as V
import bpy as b,numpy as np
R=Path(__file__).resolve().parent
s=b.context.scene
def audit():
 s.frame_set(660)
 print('Libraries',[(q.name,len(q.users_id)) for q in b.data.libraries],flush=True)
 assert set('Level '+k for k in json.loads((R/'Sources.json').read_text())).issubset(c.name for c in s.collection.children)
 assert all(not ob.is_missing for ob in s.objects)
 assert len([o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN'])==1
 assert all(img.packed_file for img in b.data.images if img.source=='FILE')
 assert all(font.packed_file for font in b.data.fonts if font.filepath and not font.filepath.startswith('<'))
 for c in s.collection.children:
  if c.name.startswith('Level '):assert len(c.all_objects)>10,(c.name,len(c.all_objects))
 with (R/'Checks/Loaded.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['level','objects','meshes','lights','fonts'])
  for c in s.collection.children:
   a=list(c.all_objects)
   w.writerow([c.name,len(a),*[sum(o.type==k for o in a) for k in ['MESH','LIGHT','FONT']]])
 for o in s.objects:
  if o.name.startswith('A • ') and any(k in o.name for k in ('12F','02F','03F','04F','05F')):raise ValueError(o.name)
 print('Environment ok',flush=True)
 # Twenty-centimetre street grid. Draw padded projected triangle rectangles into a 2D difference array.
 step=5;X=-178;Y=-129;W=1736;H=1366
 field=np.zeros((H+1,W+1),dtype=np.int32)
 def mark(mn,mx):
  keep=(mn[:,2]<2.10)&(mx[:,2]>.014)
  if not np.any(keep):return
  lo=np.ceil((mn[keep,:2]-[X+.302,Y+.302])*step).astype('i')
  hi=np.floor((mx[keep,:2]-[X-.302,Y-.302])*step).astype('i')+1
  x,y=lo.clip(0,[W,H]).T;u,v=hi.clip(0,[W,H]).T
  np.add.at(field,(y,x),1);np.add.at(field,(v,u),1)
  np.add.at(field,(y,u),-1);np.add.at(field,(v,x),-1)
 src=R.parent/'Park_08/sweep.py'
 code=src.read_text().split("if __name__==")[0]
 code=code.replace('  if not idx.size:continue','  street=m[2]<2.1 and n[2]>.014\n  if not street and not idx.size:continue')
 code=code.replace('  for i in idx:','  if street:mark(mn,mx)\n  for i in idx:')
 code=code.replace("if '--survey' not in sys.argv:assert not stats['candidates'],stats","return stats")
 code=code.replace("if o.hide_render or","if 'Turf visual tufts' in o.name or o.hide_render or")
 env=dict(__file__=str(src),mark=mark)
 exec(compile(code,str(src),'exec'),env)
 stats=env['check'](json.loads((R/'Routes.json').read_text()),R/'Checks')
 sys.path.insert(0,str(R))
 from treadcheck import measure
 from dimensions import flights,opening
 measure()
 for fr in flights[:3]:
  x,y,x2,y2=opening(fr)
  mark(np.array([[x,y,-.1]]),np.array([[x2,y2,.1]]))
 mark(np.array([[-43.91,-53.45,-.1]]),np.array([[-36.91,-30.9,.1]]))
 mask=field.cumsum(0,dtype='i').cumsum(1,dtype='i')[:H,:W]>0
 np.savez_compressed(R/'Checks/Grid.npz',mask=mask,x=X,y=Y,rate=step)
 print('Grid',mask.shape,int(mask.sum()),flush=True)
 # Read the city schedule at several positions. UTC has no meaning in this 24 h light study.
 with (R/'Checks/Clock.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('minute group property level'.split())
  roots=[s.objects['CTRL '+tag] for tag in ('B','C','Ground','Edge','Props','Old','Row')]+[s.objects['P14 Rail Switches'],s.objects['P14 Gardens Switches'],s.objects['C01 | Controls'],s.objects['S03 | Controls']]
  roots.extend(s.objects['P15 '+k+' Switches'] for k in ('Market','Motor','Sky'))
  for t in [0,660,1095,1290,1440]:
   s.frame_set(t)
   for o in roots:
    for prop in ('Interior','Night','Sign','Service'):
     if prop in o:
      v=float(o[prop])
      if prop=='Night' and t in (0,660,1440):assert abs(v-int(t!=660))<.001,(o.name,t,v)
      w.writerow([t,o.name,prop,round(v,5)])
 d={}
 exec((R/"Lift/check.py").read_text(),d)
 d["verify"](s,R)
 if '--survey' not in sys.argv:assert not stats['candidates'],stats
audit()
