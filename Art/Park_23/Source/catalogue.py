"""Asset Browser object shelf of reference meshes used in the district, in real metres."""
from pathlib import Path
import json,os,csv,bpy as b
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True);b.context.preferences.filepaths.save_version=0
s=b.context.scene;s.name='P23 | Street details'
counts=json.loads((R/'Data/Counts.json').read_text());assets=json.loads((R/'Data/Assets.json').read_text())
x={};catalog={}
def cats(n):
 if n in assets:
  if assets[n]['library']=='Planting':return '05 Planting'
  if n.startswith(('lemon','food','carrot','sweet','croissant','hamburger','banana','strawberry')):return '04 Produce'
  return '03 Equipment'
 if n.startswith(('Air slot','Supply','Notice','Intercom','Stud','Cover','Gully','Tactile','Timber','Condenser')):return '01 Street'
 return '02 Merchandise'
meshes=[]
for group in ['Fittings','Stock','Planting']:
 with b.data.libraries.load(str(R/'Parts'/(group+'.blend')),link=True,relative=False)as(available,load):
  load.meshes=[k for k in available.meshes if k.removeprefix('SM_P23_') in counts['references']]
 meshes.extend(load.meshes)
stats=[]
for m in sorted(meshes,key=lambda o:o.name):
 name=m.name.removeprefix('SM_P23_');g=cats(name)
 if g not in catalog:
  catalog[g]=b.data.collections.new('P23 | '+g);s.collection.children.link(catalog[g]);x[g]=0
 pos=list(zip(*[v.co for v in m.vertices]));lo=[min(q)for q in pos]
 span=[round(max(q)-min(q),4)for q in pos]
 src=assets.get(name,{}).get('source','KingofDelivery')
 o=b.data.objects.new(m.name,m);catalog[g].objects.link(o)
 nrow=int(g[:2]);u=x[g];x[g]+=span[0]+.173
 o.location=(u-lo[0],(nrow-1)*2.742-lo[1],-lo[2]);o.asset_mark();o.asset_data.description=f'{name} • {src} • {span} m'
 for tag in ('KOD','P23',g[3:]):o.asset_data.tags.new(tag)
 n=counts['references'][name];o['Placements']=n
 stats.append([m.name,g,*span,len(m.polygons),n,src])
for g,c in catalog.items():
 for o in c.objects:o.location.x-=x[g]/2
for lib in b.data.libraries:lib.filepath='//'+Path(lib.filepath).name
for scr in b.data.screens:
 for ar in scr.areas:
  if ar.type=='VIEW_3D':
   v=ar.spaces.active;v.shading.color_type='MATERIAL';v.shading.show_cavity=True
   v.region_3d.view_location=V((0,5.75,.61));v.region_3d.view_distance=16;v.region_3d.view_rotation=V((0,1,-.66)).to_track_quat('-Z','Y')
assert len(stats)==len(counts['references']) and sum(q[-2]for q in stats)==sum(counts['references'].values())
with (R/'Parts/Index.csv').open('w',encoding='utf-8-sig')as handle:
 w=csv.writer(handle,lineterminator='\n');w.writerow('Name Category Width_m Depth_m Height_m Faces Instances Source'.split());w.writerows(stats)
b.ops.wm.save_as_mainfile(filepath=str(R/'Parts/Catalogue.blend'),relative_remap=False,compress=True)
print('P23 Catalogue',len(stats),sum(q[-2] for q in stats),flush=True)
