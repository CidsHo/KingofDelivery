from pathlib import Path
import bpy as b,csv
root=Path(__file__).resolve().parents[1]
S=b.context.scene
with open(root/'CDL_v01_layout.csv','w',encoding='utf-8-sig') as f:
 import math
 w=csv.writer(f);w.writerow(['Example','Asset','X_cm','Y_cm','Z_cm','Z_deg'])
 for c in S.collection.children:
  if c.name[:2] in ['02','03','04']:
   for o in c.objects:
    w.writerow([c.name,o.name.split('.')[0],*[round(i*100,4) for i in o.location],round(math.degrees(o.rotation_euler.z),4)])
masters=next(c for c in S.collection.children if c.name.startswith('01'))
for o in list(b.data.objects):
 if o.name not in masters.objects:b.data.objects.remove(o,do_unlink=True)
for c in list(b.data.collections):
 if c!=masters:b.data.collections.remove(c)
masters.hide_viewport=False;masters.hide_render=False
for o in list(masters.objects):
 c=b.data.collections.new(o.name);S.collection.children.link(c);masters.objects.unlink(o);c.objects.link(o)
 c.hide_viewport=c.hide_render='Bag' not in o.name
 o.asset_mark();o.asset_data.description='KingofDelivery • C v01 • origin at base • -Y front'
b.data.collections.remove(masters)
b.data.orphans_purge(do_recursive=True)
for im in b.data.images:
 if im.source=='FILE':im.pack()
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active;v.region_3d.view_perspective='ORTHO';v.region_3d.view_location=(0,0,.18);v.region_3d.view_distance=.7
  v.region_3d.view_rotation=(.79335,.60876,0,0);v.shading.color_type='TEXTURE'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'CDL_v01_Assets.blend'))
