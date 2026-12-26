import bpy as b,csv,sys
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
def read(k):
 with open(R/('A_OF012_v01_'+k+'.csv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f))
S=b.context.scene
views={o.name:(tuple(o.location),tuple(o.rotation_euler),o.data.lens,o.data.sensor_width,o.data.shift_x,o.data.shift_y) for o in S.objects if o.type=='CAMERA' and o.name in ['Eye | 1','Eye | 2']}
assert len(views)==2
assert all(Path(b.path.abspath(i.filepath)).exists() and i.filepath.startswith('//') for i in b.data.images if i.source=='FILE' and i.filepath)
for name,loc in [('LiftFrame',(64,796,0)),('LiftFrame.001',(356,796,0)),('CallPanel',(292,797,103)),('Directory',(5,238,92)),('Room1206',(600,191,145))]:
 o=S.objects['SM_KOD_A12_'+name.replace('.001','')+'_v01'+('.001' if '.001' in name else '')]
 assert (o.location*100-Vector(loc)).length<.001
b.ops.wm.open_mainfile(filepath=str(R/'Reference/Reference.blend'))
assert sum(o.type=='MESH' for o in b.context.scene.objects)==71
for name,info in views.items():
 o=b.context.scene.objects[name];assert info==(tuple(o.location),tuple(o.rotation_euler),o.data.lens,o.data.sensor_width,o.data.shift_x,o.data.shift_y)
b.ops.wm.read_factory_settings(use_empty=True)
report=['Asset,Error_cm,UV,Triangles,Slots,Origin_cm,Result']
for a in read('Catalog'):
 b.ops.import_scene.fbx(filepath=str(R/a['Path']),use_anim=False)
 o,=b.context.selected_objects
 err=max(abs(v*100-float(a[k])) for v,k in zip([*o.dimensions,*o.bound_box[0]],['X_cm','Y_cm','Z_cm','MinX_cm','MinY_cm','MinZ_cm']))
 mesh=o.data;mesh.calc_loop_triangles()
 passed=err<.005 and len(mesh.uv_layers)>0 and len(mesh.loop_triangles)==int(a['Tris']) and len(mesh.materials)==int(a['Slots']) and o.location.length<.00001
 report.append(f"{a['Asset']},{err:.6f},{mesh.uv_layers[0].name},{len(mesh.loop_triangles)},{len(mesh.materials)},{o.location.length*100:.5f},{'PASS' if passed else 'FAIL'}")
 b.data.objects.remove(o,do_unlink=True)
(R/'A_OF012_v01_QA.csv').write_text('\n'.join(report)+'\n')
print('FAILURES',sum('FAIL' in r for r in report))
