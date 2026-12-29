"""Reload the exchange library and compare real near/mid geometry, curves and UV resources."""
import bpy as b,json,csv,math
from pathlib import Path
from collections import Counter
R=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((R/'Parts/Index.csv').open(encoding='utf-8-sig')))
near={o.name:o for o in b.context.scene.objects}
assert len(near)==len(rows)==45 and all(not m.is_missing for m in b.data.meshes)
assert all(l.filepath.startswith('//') and Path(b.path.abspath(l.filepath)).is_file() for l in b.data.libraries)
for r in rows:
 o=near[r['Asset']]
 assert len(o.data.loop_triangles)==int(r['Triangles']) and o.asset_data
 for i,n in enumerate(['Width_m','Depth_m','Height_m']):assert abs(o.dimensions[i]-float(r[n]))<.0001
def data(n):return json.loads((R/'Data'/(n+'.json')).read_text())
with b.data.libraries.load(str(R/'Parts/GroveMid.blend'),link=True)as(src,got):
 got.meshes=[n for n in src.meshes if n.endswith('_LOD1')]
paired={}
for m in got.meshes:
 k=m.name.removesuffix('_LOD1');n=near[k].data
 def bounds(mesh):
  z=[v.co.z for v in mesh.vertices]
  return min(z),max(z)
 close,mid=bounds(n),bounds(m)
 # The first ring is generated about the tree collar in both versions.
 def collar(mesh,count):
  return [sum(mesh.vertices[i].co[d]for i in range(count))/count for d in range(3)]
 off=math.dist(collar(m,4),collar(n,6))
 assert off<.005 and abs(close[1]-mid[1])<.0001 and abs(close[0]-mid[0])<.011,(k,close,mid,off)
 similar=len(n.materials)==len(m.materials)
 assert similar and len(m.loop_triangles)<len(n.loop_triangles)*.4
 paired[k]={'base':len(n.loop_triangles),'mid':len(m.loop_triangles),'top_m':round(mid[1],4),'heightDelta_m':abs(close[1]-mid[1]),'baseRingOffset_m':round(off,6)}
assert len(paired)==20
treeids=Counter()
for file in ['Ground','Belt','Gardens','Street']:
 treeids.update(row[1]for row in json.loads((R/'Checks'/(file+'.json')).read_text())['trees'])
assert len(treeids)==20 and sum(treeids.values())==549
with b.data.libraries.load(str(R/'Parts/Glazing.blend'),link=True)as(src,got):
 got.materials=[n for n in src.materials if n.startswith('24 View ')]
mats=got.materials
assert len(mats)==24
glow=data('Occupancy')
for m in mats:
 t=m.node_tree;tex=next(n.image for n in t.nodes if n.type=='TEX_IMAGE')
 assert tex.packed_file and tuple(tex.size)==(2560,1152)
 fc=t.animation_data.action.fcurves[0]
 assert all(abs(fc.evaluate(f)-v)<.001 for f,v in glow[m.name])
 assert abs(fc.evaluate(0)-fc.evaluate(1440))<1e-5
out={'models':len(rows),'trees':sum(treeids.values()),'materials':len(mats),'triangleSum':{k:sum(p[k]for p in paired.values())for k in ['base','mid']},'treePairs':paired,'placements':treeids}
out['reduction']=round(1-out['triangleSum']['mid']/out['triangleSum']['base'],5)
print('COMPONENTS',out['models'],out['triangleSum'],out['reduction'])
(R/'Checks/Components.json').write_text(json.dumps(out,indent=1))
