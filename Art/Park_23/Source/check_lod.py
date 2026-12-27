"""Reopen the middle-distance kit. Verify indices, material links, UV counts, bounds and draw estimates."""
import bpy as b,json,math
from pathlib import Path
R=Path(__file__).resolve().parents[1]
d=json.loads((R/'Parts/Mid.json').read_text());rows=json.loads((R/'Parts/Atlas.json').read_text())
s=b.context.scene
assert s.name=='P23 | Middle distance' and len(d)==len(s.objects)>0
for n,row in d.items():
 o=s.objects[row['mesh']];me=o.data
 assert o.asset_data and o['Source']==n and me.name==row['mesh'] and row['boundsMaxRatio']>=0 and row['boundsMaxRatio']<=.05
 assert len(me.uv_layers)==row['uv'] and len(me.loop_triangles)==row['lod1']
 assert len(me.materials)==row['materials'] and all(m and not m.is_missing for m in me.materials)
 assert not me.validate(verbose=False,clean_customdata=False),n
for lib in b.data.libraries:
 assert lib.filepath.startswith('//') and Path(b.path.abspath(lib.filepath,library=lib.parent)).exists()
assert not [i.name for i in b.data.images if i.is_missing or (i.source=='FILE' and i.filepath and not i.packed_file)]
count=json.loads((R/'Data/Counts.json').read_text())['references']
base=sum(t['triangles']*count[t['id'][7:]]for t in rows)
saved=sum((t['base']-t['lod1'])*t['instances']for t in d.values())
report=dict(variants=len(d),placements=sum(t['instances'] for t in d.values()),allBase=base,allWithMid=base-saved,baseTrisSaved=saved,maximumBoundsRatio=max(t['boundsMaxRatio']for t in d.values()),invalidMeshes=0,missingMaterials=0)
(R/'Checks/Mid.json').write_text(json.dumps(report,indent=1))
print('MID',report,flush=True)
