"""Inspect middle distance options in the local Belt block. No change to the primary files.
With -- KEY, also save a separately named Belt_KEY.blend in Scenes for that eye point.
"""
import bpy as b,sys,json,csv,math,os
from pathlib import Path
from collections import Counter
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
assert Path(b.data.filepath).resolve()==R/'Scenes/Belt.blend'
s=b.context.scene
options=json.loads((R/'Parts/Mid.json').read_text())
cams=json.loads((R/'Data/Cameras.json').read_text())
cost={r['id']:r['triangles']for r in json.loads((R/'Parts/Atlas.json').read_text())}
with b.data.libraries.load(str(R/'Parts/Mid.blend'),link=True,relative=True)as(source,loaded):
 loaded.meshes=[r['mesh']for r in options.values()]
lm={o.name:o for o in loaded.meshes}
assert all(not m.is_missing and all(t and not t.is_missing for t in m.materials)for m in lm.values())
objs=[];counts=Counter();seen=set()
for item in csv.DictReader((R/'Data/Placed.csv').open()):
 name='SM_P23_'+item['Mesh'];n=item['Object'];o=s.objects[n];m=o.data
 assert not o.library and m.name==name and n not in seen and len(m.loop_triangles)==cost[name]
 seen.add(n);counts[name]+=1
 assert (o.location-V([float(item[k])for k in ('X','Y','Z')])).length<.0001
 if name in options:
  md=options[name];lo=lm[md['mesh']]
  assert len(lo.loop_triangles)==md['lod1'] and len(lo.materials)==len(m.materials)
  objs.append((o,m,lo,md['base']-md['lod1'],max(o.dimensions)))
assert len(cost)==len(counts) and all(counts[n]==v['instances']for n,v in options.items())
full=sum(cost[n]*k for n,k in counts.items())
def assess(eye,lens,commit=False):
 # 36 mm wide film, horizontal angular size estimated by a width proxy.
 count=0;saved=0;per=Counter()
 for o,hi,lo,delta,width in objs:
  distance=(o.location-eye).length
  if distance>=9. and width*lens/(36*distance)<.064:
   count+=1;saved+=delta;per[hi.name]+=1
   if commit:o.data=lo
 return dict(swapped=count,baseTris=full-saved,avoided=saved,swapsByMesh=per)
report={k:assess(V(p),f)for k,(p,t,f,z)in cams.items()if p[2]<2}
assert all(0<t['swapped']<=len(objs) for t in report.values())
out=dict(meshes=len(counts),references=len(seen),eligible=len(objs),allBase=full,nearCutoffM=9,widthFraction=.064,eyes=report)
(R/'Checks/Budget.json').write_text(json.dumps(out,indent=1))
if '--' in sys.argv:
 key=sys.argv[sys.argv.index('--')+1]
 assert key in report and key.isalnum()
 p,t,f,z=cams[key];result=assess(V(p),f,True);assert result==report[key]
 b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/('Belt_'+key+'.blend')),compress=True)
print('BUDGET',len(seen),len(report),full,len(objs),min(t['baseTris']for t in report.values()),max(t['baseTris']for t in report.values()),flush=True)
