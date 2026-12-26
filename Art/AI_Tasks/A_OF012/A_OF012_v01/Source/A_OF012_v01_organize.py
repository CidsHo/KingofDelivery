import bpy as b,csv
from pathlib import Path
R=Path(__file__).resolve().parents[1]
S=b.context.scene
def group(parent,name,offset,items,asset=True):
 c=b.data.collections.new('A_OF012_v01_'+name);parent.children.link(c);c.instance_offset=[v/100 for v in offset]
 for o in items:
  c.objects.link(o);parent.objects.unlink(o)
 if asset:c.asset_mark();c.asset_data.description='OF_012 / '+name+' • 1 Blender unit = 1 m'
 return c
def find(s):return next(c for c in b.data.collections if c.name.startswith(s))
l=find('02 |')
for x,title in [(64,'Lift_A'),(356,'Lift_B')]:
 group(l,title,(x,796,0),[o for o in l.objects if ('Lift' in o.name or 'Sill' in o.name) and x-.1<=o.location.x*100<x+180],x==64)
group(l,'Buttons',(292,797,103),[o for o in l.objects if any('_'+k+'_' in o.name for k in ('CallPanel','Up','Down'))])
f=find('03 |')
for x,y,title in [(0,50,1205),(0,650,1203),(600,750,1204),(600,150,1206)]:
 group(f,'Entry_'+str(title),(x,y,0),[o for o in f.objects if ('Door' in o.name or 'Lever' in o.name) and abs(o.location.x*100-x)<6 and abs(o.location.y*100-y)<90],title==1206)
for o in S.objects:
 if o.type=='MESH' and o.name.startswith('SM_KOD_A12_') and 'Backdrop' not in o.name:
  o['Asset']=o.data.name;o['Units']='m'
for screen in b.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.shading.type='SOLID';v.shading.color_type='TEXTURE';v.overlay.show_overlays=False
   v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=9
for o in b.context.selected_objects:o.select_set(False)
b.context.view_layer.objects.active=b.data.objects['SM_KOD_A12_LiftFrame_v01']
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF012_v01.blend'))
with open(R/'A_OF012_v01_Parameters.csv','w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Material','BaseColor_linear','Metallic','Roughness','EmissionStrength'])
 for m in b.data.materials:
  if not m.name.startswith('M_A12_'):continue
  p=m.node_tree.nodes.get('Principled BSDF')
  def scalar(k):return 'Map' if p.inputs[k].is_linked else round(p.inputs[k].default_value,4)
  w.writerow([m.name,'Map' if p.inputs[0].is_linked else ' '.join(str(round(i,4)) for i in p.inputs[0].default_value[:3]),scalar('Metallic'),scalar('Roughness'),scalar('Emission Strength')])
