"""Read-only model/mesh review run from Art/AI_Tasks/A_OF012/A_OF011_v01."""
from pathlib import Path
import bpy as b,csv,hashlib
def rows(file):
 with open(file,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
for folder in [Path(),Path('A11_P1')]:
 main=folder==Path()
 manifest=folder/('A_OF011_v01.sha256' if main else 'SHA256SUMS')
 for line in manifest.read_text().splitlines():
  sha,p=line.split('  ',1)
  assert hashlib.sha256((folder/p).read_bytes()).hexdigest()==sha,p
 files=sorted((folder/'Source' if main else folder).glob('*.blend'))
 assert len(files)==(3 if main else 2)
 for n in files:
  b.ops.wm.open_mainfile(filepath=str(n.resolve()),use_scripts=False)
  ims=[i for i in b.data.images if i.source=='FILE']
  missing=[i.name for i in ims if not i.packed_file and not Path(b.path.abspath(i.filepath)).exists()]
  assert not missing,missing
  print('RELOAD',n,len(ims),flush=True)
 catalog=rows(folder/('Checks/Catalog.csv' if main else 'Catalog.csv'))
 assert len(catalog)==(30 if main else 9)
 for row in catalog:
  b.ops.wm.read_factory_settings(use_empty=True)
  path=folder/('FBX/'+row['Mesh']+'.fbx' if main else row['File'])
  b.ops.import_scene.fbx(filepath=str(path.resolve()))
  ms=[i.data for i in b.context.scene.objects if i.type=='MESH']
  assert sum(len(m.loop_triangles) for m in ms)==int(row['Tris' if main else 'Triangles']),row
  assert sum(len(m.materials) for m in ms)==int(row['Slots']),row
  assert all(len(m.uv_layers) for m in ms),row
 sweep=rows(folder/'Checks/Sweep.csv')
 if main:
  assert len(sweep)==273 and all(float(t['LeafGap'])>0 and float(t['LeverGap'])>0 for t in sweep)
  tests=rows(folder/'Checks/Routes.csv')
  for door in ('Studio','Meeting','Pantry'):
   for angle in (0,45,90):
    sub=[t for t in tests if t['Door']==door and int(t['Angle'])==angle]
    assert sub and all(t['Result']=='PASS' for t in sub)==(angle==90)
 else:
  assert len(sweep)==546 and all(t['Hits']=='clear' for t in sweep)
  walk=rows(folder/'Checks/Path.csv')
  assert len(walk)==1848 and min(float(r['ExtraRadius_cm']) for r in walk)>0
 print('VERIFIED',folder,len(catalog),'FBX',len(sweep),'sweep rows',flush=True)
