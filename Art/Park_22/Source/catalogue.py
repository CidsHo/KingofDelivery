"""Blender Asset Browser shelf. Objects reference existing meshes, with unscaled transforms."""
import bpy as b,json,csv,math,os
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name='KOD Streetlife • P22'
b.context.preferences.filepaths.save_version=0
with b.data.libraries.load(str(R/'Parts/Streetlife.blend'),link=True,relative=False) as (src,dest):
 dest.meshes=[k for k in src.meshes if k.startswith('SM_KOD_')]
files=sorted(dest.meshes,key=lambda m:m.name)
assert len(files)==42
counts=json.loads((R/'Data/Elements.json').read_text())['stock']
groups={}
for k in ['01  Furniture','02  Transit','03  Street kiosks','04  Activities','05  Frontages']:
 c=b.data.collections.new(k)
 s.collection.children.link(c);groups[k]=c
def slot(name):
 if name.startswith(('Works','Neighbour')):return 4
 if name.startswith(('Pavilion','Shutter')):return 2
 if name.startswith(('Climber','Swing','Play court')):return 3
 if name.endswith('Gate') or name.startswith(('Bike','Transit','Fence','Lorry')):return 1
 return 0
cursor=[-18,-32,-41,-28,-144];rows=[0,13,27,52,100]
table=[]
for mesh in files:
 short=mesh.name[7:];idx=slot(short);group=list(groups)[idx];obj=b.data.objects.new(mesh.name,mesh)
 groups[group].objects.link(obj)
 coords=list(zip(*[tuple(v.co) for v in mesh.vertices]));lo=[min(a)for a in coords];hi=[max(a)for a in coords]
 sizes=[round(y-x,3)for x,y in zip(lo,hi)]
 obj.location=(cursor[idx]-lo[0],rows[idx]-lo[1],-lo[2]);cursor[idx]+=sizes[0]+[.84,1.93,2.49,4,6][idx]
 obj.asset_mark();obj.asset_data.description=f'KingofDelivery / {short} / {sizes[0]} × {sizes[1]} × {sizes[2]} m'
 for t in ('KOD','P22',group[4:]):obj.asset_data.tags.new(t)
 obj['reference_count']=counts.get(short,0)
 board=short.split()[-1] if short.startswith('Pavilion')else ''
 table.append([mesh.name,group,*sizes,len(mesh.polygons),counts.get(short,0),board])
for library in b.data.libraries:library.filepath='//Streetlife.blend'
s.frame_set(615);s.frame_end=1440;s.frame_start=0;s.unit_settings.system='METRIC'
s.world=b.data.worlds.new('P22 • gallery');s.world.color=(.47,.51,.55)
# Default opening view for direct browsing. Assets keep their original placement origins.
for scr in b.data.screens:
 for area in scr.areas:
  if area.type=='VIEW_3D':
   view=area.spaces.active;view.region_3d.view_distance=58
   view.region_3d.view_rotation=V((0,1,-.64)).to_track_quat('-Z','Y')
   view.region_3d.view_location=V((0,24,1.4));view.shading.color_type='MATERIAL';view.shading.show_cavity=True;view.clip_end=1200
with (R/'Parts/Index.csv').open('w',encoding='utf-8-sig')as f:
 w=csv.writer(f,lineterminator="\n");w.writerow(['Asset','Group','Width_m','Depth_m','Height_m','Polygons','Instances','Graphic']);w.writerows(table)
b.ops.wm.save_as_mainfile(filepath=str(R/'Parts/Catalogue.blend'),relative_remap=False,compress=True)
print('Library',len(table),'objects',sum(t[-2] for t in table),'placements')
