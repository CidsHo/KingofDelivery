from pathlib import Path
import bpy as b,csv,json,sys
base=Path('.')
rows=[]
for v in ['C01','S03']:
 for row in csv.DictReader((base/'QA'/f'{v}_FBX.csv').open()):
  f=base/'FBX'/(row['mesh']+'_v02.fbx')
  b.ops.wm.read_factory_settings(use_empty=True)
  b.ops.import_scene.fbx(filepath=str(f.resolve()))
  os=[o for o in b.context.scene.objects if o.type=='MESH']
  tri=sum(len(o.data.loop_triangles) for o in os);uv=min(len(o.data.uv_layers) for o in os)
  assert (len(os),tri,uv)==(1,int(row['triangles']),int(row['UV'])), (row,f,len(os),tri,uv)
  rows.append([v,f.name,tri,uv])
assert len(rows)==22
with open(Path(__file__).resolve().parent/'B_FBX.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(('Shop','FBX','Triangles','UV'));w.writerows(rows)
print('validated',len(rows))
