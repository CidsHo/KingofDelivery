import bpy as b,os,csv,math
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1];S=b.context.scene;O=b.data.objects
b.context.preferences.filepaths.save_version=0
if 'LobbyStudy' not in b.data.filepath:
 local='Spine' in b.data.filepath
 C=b.data.collections['P1 | Spine 200 x 800']
 rows=list(csv.reader(open(R/'Checks/Layout.csv',encoding='utf-8-sig')))
 if not any('Traffic' in o.name for o in C.objects):
  tile=next(o for o in C.objects if 'Tile' in o.name)
  me=tile.data.copy();me.name='SM_KOD_A12_Traffic_v01';mat=me.materials[0].copy();mat.name='A11 P0 Traffic';me.materials[0]=mat
  mat.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.55
  for x,y,r in [(100,300,180),(200,300,90),(100,700,180)]:
   o=tile.copy();o.data=me;o.name=me.name;C.objects.link(o);o.rotation_euler.z=math.radians(r);o.location=Vector((x,y,0))*.01+(Vector((0,0,0)) if local else Vector((-13,-36.1,46.8)))
   if not local:rows.append([o.name,me.name,C.name,x-1300,y-3610,0,r,''])
 if not local:
  with open(R/'Checks/Layout.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
  S.camera=O['P1 Front']
 for o in S.objects:
  if 'Blank' in o.name and o.name[-2:] in ('08','09','10'):o['scope']='P04 fitout only'
  if o.type=='MESH' and 'A11_' in o.name and '_Face_' in o.name:o['layer']='Hide this object for N01 base'
  if o.type=='MESH' and 'SM_KOD_A12_DoorLeaf' in o.name:o['note']='89.2 cm working width / source 90 cm'
 for c in list(b.data.collections):
  if not len(c.objects) and not len(c.children) and c.name.startswith('P1'):b.data.collections.remove(c)
 for sc in b.data.screens:
  for area in sc.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL'
b.data.orphans_purge(do_recursive=True)
assert all(os.path.isfile(b.path.abspath(i.filepath)) or i.packed_file for i in b.data.images if i.filepath),[(i.name,i.users) for i in b.data.images if not os.path.isfile(b.path.abspath(i.filepath))]
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
