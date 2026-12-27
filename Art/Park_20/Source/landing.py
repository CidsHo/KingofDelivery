"""Read back final 3F closure and SW return on the linked map or the Mall layer."""
import bpy as b, json
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
s=b.context.scene;g=b.context.evaluated_depsgraph_get()
cap='P20 3F SW landing'
assert s.objects.get(cap)
def sample(x,y,z,Z):
 ok,p,n,i,o,m=s.ray_cast(g,V((x,y,z)),V((0,0,1)),distance=Z-z)
 return (o.name,round(p.z,3)) if ok else None
landing=[]
for i in range(12):
 for j in range(24):
  x=-28.28+.267*i;y=-37.13+.243*j
  hit=sample(x,y,10.508,10.802)
  landing.append(hit)
assert all(q and q[0]==cap for q in landing),str([q for q in landing if not q or q[0]!=cap][:4])
assert not [o for o in s.objects if o.instance_collection and o.name.startswith(('P09 | 201 ','P09 | 202 ','P09 | 203 ','P09 | 204 '))]
result=dict(scene=s.name,landingSamples=len(landing),base=landing[0][1],top=max(v.co.z for v in s.objects[cap].data.vertices),sheetMissing=0)
if s.name.endswith('Park'):
 result['objects']=len(s.objects)
 result['missing']=[o.name for o in b.data.objects if o.is_missing]
 assert not result['missing']
 result['roots']=[c.name for c in s.collection.children]
 assert len(b.data.libraries)==17
 print(result,flush=True)
(R/'Checks'/('LinkedLanding.json' if s.name.endswith('Park') else 'Landing.json')).write_text(json.dumps(result,ensure_ascii=False,indent=1))
