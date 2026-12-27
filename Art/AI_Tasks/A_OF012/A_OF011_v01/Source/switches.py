import bpy as b,os,math,csv
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
S=b.context.scene;O=b.data.objects
b.context.preferences.filepaths.save_version=0
if 'P1 Original' in O:
 with b.data.libraries.load(os.environ.get('A12',str(R.parent/'A_OF012_v01/Source/A_OF012_v01.blend'))) as (a,d):d.objects=['Eye | 2']
 eye=d.objects[0];cam=O['P1 Original'];cam.rotation_euler=eye.rotation_euler;cam.data.lens=eye.data.lens;cam.location=eye.location+Vector((-15,-28,46.8))
 b.data.objects.remove(eye,do_unlink=True)
 rows=list(csv.reader(open(R/'Checks/Cameras.csv',encoding='utf-8-sig')))
 for row in rows[1:]:
  o=O[row[0]];row[2:5]=[round(100*v,4) for v in o.location]
  row[5:8]=[round(100*v,4) for v in o.location+o.rotation_euler.to_matrix()@Vector((0,0,-1))]
 with open(R/'Checks/Cameras.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
ctrl=b.data.objects.new('B01 | Layer controls',None);S.collection.objects.link(ctrl);ctrl.empty_display_size=.01
for t in ['Text','Data']:
 ctrl['B01_'+t]=1.;ctrl.id_properties_ui('B01_'+t).update(min=0.,max=1.)
for m in b.data.materials:
 if not m.name.startswith('A11 ') or not m.use_nodes:continue
 tr=m.node_tree
 for t in ['Text','Data']:
  u=tr.nodes.get('B01_'+t)
  if not u:continue
  n=tr.nodes.new('ShaderNodeMath');n.operation='MULTIPLY';n.location=(u.location.x-170,u.location.y+150)
  tr.links.new(u.inputs[0].links[0].from_socket,n.inputs[0]);tr.links.new(n.outputs[0],u.inputs[0])
  drv=n.inputs[1].driver_add('default_value').driver;v=drv.variables.new();v.name='flag';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["B01_'+t+'"]';drv.expression='flag'
b.data.orphans_purge(do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
