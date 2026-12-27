"""Regenerate all GLBs, then assemble only the imported meshes in a clean scene."""
from pathlib import Path
import bpy as b,sys,json,hashlib,math
from mathutils import Vector
base=Path(__file__).resolve().parent
if '--import-only' not in sys.argv:
    src=base/'generate.py'
    exec(compile(src.read_text(),str(src),'exec'),{'__file__':str(src)})
mapping=json.loads((base/'Map.json').read_text())
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene
s.name='P13 | Distance proxies'
s.unit_settings.system='METRIC'
s.render.engine='CYCLES';s.cycles.samples=3;s.cycles.use_denoising=False;s.cycles.max_bounces=1
s.render.resolution_x=580;s.render.resolution_y=360;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
controls=b.data.collections.new('P13 | Preview only')
s.collection.children.link(controls)
def preview(name,data):
    ob=b.data.objects.new(name,data);controls.objects.link(ob)
    return ob
ctrl=preview('CTRL Proxy',None)
ctrl['Night']=0.;ctrl.id_properties_ui('Night').update(min=0.,max=1.,precision=3)
def drive(item,attr,expression):
    fc=item.driver_add(attr)
    d=fc.driver;d.type='SCRIPTED';d.expression=expression
    v=d.variables.new();v.type='SINGLE_PROP';v.name='n'
    v.targets[0].id=ctrl;v.targets[0].data_path='["Night"]'
    return d
categories={}
for cat in ('Park','Old','Row','Housing','Office'):
    c=b.data.collections.new('P13 | '+cat);s.collection.children.link(c);categories[cat]=c
objects={}
for k,record in mapping['lots'].items():
    p=base/record['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==record['sha256']
    result=b.ops.import_scene.gltf(filepath=str(p),merge_vertices=False,import_shading='NORMALS')
    assert result=={'FINISHED'}
    obj=s.objects[record['mesh']]
    mesh=obj.data
    assert obj.parent is None and obj.type=='MESH' and list(obj.location)==[0,0,0]
    assert abs(obj.scale.x-1)<.00001
    assert len(mesh.loop_triangles)==record['triangles']
    assert mesh.color_attributes and len(mesh.materials)==4
    assert [m.name.split('.')[0] for m in mesh.materials]==list(record['slot_triangles'])
    for i,m in enumerate(mesh.materials):
        original=b.data.materials[m.name.split('.')[0]]
        if original!=m:mesh.materials[i]=original
    if k=='A':print('P13 colors',mesh.color_attributes[0].name,mesh.color_attributes[0].domain,flush=True)
    obj.location=record['origin_m']
    obj.parent=ctrl;obj['Lot']=k
    cat=categories[{'H':'Housing','R':'Row','S':'Old','W':'Office'}.get(k[0],'Park')]
    for c in list(obj.users_collection):c.objects.unlink(obj)
    cat.objects.link(obj)
    objects[k]=obj
b.data.orphans_purge(do_recursive=True)
for m in b.data.materials:
    if not m.name.startswith('P13_'):continue
    bs=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    assert bs.inputs['Base Color'].is_linked
    if m.name in ('P13_Warm','P13_Cool'):
        bs.inputs['Emission Color'].default_value=(1.,.555,.243,1.) if m.name=='P13_Warm' else (.45,.748,1.,1.)
        drive(bs.inputs['Emission Strength'],'default_value','1.74*n' if m.name=='P13_Warm' else '1.11*n')
s.world=b.data.worlds.new('P13 sky')
s.world.use_nodes=True
world=s.world.node_tree.nodes['Background'];world.inputs[0].default_value=(.81,.904,1,1)
drive(world.inputs[1],'default_value','.734-.678*n')
sun=b.data.lights.new('P13 Sun','SUN');sun.color=(1,.879,.7);sun.angle=.148
drive(sun,'energy','2.46*(1-n)')
preview('P13 Sun',sun).rotation_euler=Vector((.348,.667,-.81)).to_track_quat('-Z','Y').to_euler()
for name,point,lens in [('Overview',(223,-383,227),37),('100m',(34,-124,59),51),('400m',(83,-400,131),53)]:
    cam=preview('P13 '+name,b.data.cameras.new('P13 '+name))
    cam.location=point
    cam.rotation_euler=(Vector((-11,-8,25))-Vector(point)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens;cam.data.clip_end=1200
    if name=='Overview':s.camera=cam
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=str(base/'Proxy.blend'),compress=True)
print('P13 imported',len(objects),len(b.data.materials),mapping['triangles'],flush=True)
