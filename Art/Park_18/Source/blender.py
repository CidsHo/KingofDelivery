"""Run from blender --background --factory-startup -P Source/blender.py.
Write one portable multi-scene .blend with metric placement, cameras and light rigs."""
import bpy, json, math
from mathutils import Vector
from pathlib import Path
R=Path(__file__).resolve().parents[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
report=[]
cams=json.loads((R/'Data/Cameras.json').read_text())
infos=json.loads((R/'Checks/GLB.json').read_text())+[json.loads((R/'Checks/Kit.json').read_text())]
def light(name,pos,aim,size,d,watts,color=(1,.924,.79),kind='AREA'):
    l=bpy.data.lights.new(name,kind)
    o=bpy.data.objects.new(name,l)
    s.collection.objects.link(o)
    o.location=pos
    o.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    l.color=color
    l.energy=watts
    if kind=='AREA':
        l.shape='RECTANGLE'
        l.size=size
        l.size_y=d
    else:l.angle=.15
    return o
def top(x,y,h,w,d,watts,rgb=(1,.895,.74)):
    light('Ceiling',(x,y,z+h),(x,y,z),w,d,watts,rgb)
def surf(m):
    if not m.use_nodes:return
    bs=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not bs:return
    k=m.name.split('.')[0]
    if k in ('glass','tint'):
        bs.inputs['Metallic'].default_value=.07
        bs.inputs['Roughness'].default_value=.09
    if k in ('lit','led','signal','stop'):
        bs.inputs['Emission Strength'].default_value=5 if k=='lit' else 2
    if k in ('alloy','timber','stone','gypsum','carpet'):
        tr=m.node_tree
        tex=next((n for n in tr.nodes if n.type=='TEX_IMAGE'),None)
        if tex:
            bump=tr.nodes.new('ShaderNodeBump')
            bump.location=bs.location+Vector((-240,-450))
            bump.inputs['Strength'].default_value=.28
            bump.inputs['Distance'].default_value=.005 if k=='carpet' else .0016
            tr.links.new(tex.outputs['Color'],bump.inputs['Height'])
            tr.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
for idx,info in enumerate(infos):
    key=info['name']
    if idx:bpy.ops.scene.new(type='NEW')
    s=bpy.context.scene
    s.name=key
    s.render.engine='CYCLES'
    s.cycles.use_denoising=False
    s.cycles.max_bounces=5
    s.cycles.transparent_max_bounces=10
    s.cycles.samples=20
    s.cycles.sample_clamp_indirect=4
    s.render.resolution_x=1280
    s.render.resolution_y=720
    s.render.resolution_percentage=100
    s.render.film_transparent=False
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.world=bpy.data.worlds.new('Sky '+key)
    s.world.use_nodes=True
    bg=s.world.node_tree.nodes.get('Background')
    bg.inputs[0].default_value=(.72,.844,1,1)
    bg.inputs[1].default_value=1.52 if key.startswith('A') else .32
    file=R/('Parts' if key=='Kit' else 'Scenes')/(key+'.glb')
    bpy.ops.import_scene.gltf(filepath=str(file),import_pack_images=True,merge_vertices=False)
    objs=[o for o in s.objects if o.type=='MESH']
    mesh=set(o.data for o in objs)
    cameras=[o for o in s.objects if o.type=='CAMERA']
    assert len(mesh)==info['meshes'] and len(objs)==info['meshNodes'] and len(cameras)==info['cameras'],(key,len(mesh),len(objs),len(cameras))
    for m in set(m for o in mesh for m in o.materials):surf(m)
    refs=cams.get(key,{}).get('local',[])
    z=cams.get(key,{}).get('z',0)
    for j,(name,eye,aim,f) in enumerate(refs):
        o=s.objects[name]
        assert abs(o.location.z-z-1.53)<.0001
        assert (o.matrix_world.to_quaternion()@Vector((0,0,-1))).dot((Vector(aim)-Vector(eye)).normalized())>.99999
        o.data.sensor_fit='HORIZONTAL'
        o.data.sensor_width=36
        o.data.lens=f
        s.timeline_markers.new(name,frame=1+24*j).camera=o
    s.camera=s.objects[refs[0][0]] if refs else cameras[0]
    s.frame_end=max(1,24*len(cameras))
    s.frame_set(1)
    if key=='A01':
        for x in [-19,-12,-5]:
            top(x,-28,8.31,5.8,13,954)
        top(-12,-22,4.25,12,1,602)
        light('South',(-12,-39,5),(-12,-28,3),17,7,1680,(.94,.964,1))
        light('East',(1,-27,5),(-12,-24,3),12,7,2170,(.77,.875,1))
        light('Sun',(1,-36,8),(-11,-30,0),0,0,3.15,(1,.84,.645),'SUN')
    elif key=='A12':
        for x in [-4.5,1.83]:
            for y in [-30.13,-23.92,-17.71]:top(x,y,2.69,4.5,1,98)
        top(-2.32,-37.35,2.68,5,2,175)
        top(-12,-30,3.13,3,16,620)
        light('East',(7,-27,z+2.1),(-3,-27,z+1.65),2.7,25,1640,(.815,.935,1))
        light('Sun',(9,-20,z+4),(0,-25,z),0,0,2.82,(1,.867,.664),'SUN')
    elif key=='Concourse':
        for y in [.27,3.76,6.3,9.4]:top(-19,y,3.84,19,.89,620,(.881,.952,1))
        for x in [-25.784,-11.598]:top(x,-2.39,3.1,6,3,405,(1,.79,.56) if x>-18 else (1,.951,.87))
        top(-18.71,-2.5,3.81,3,4,212)
    elif key=='Platform':
        for y in [8.38,11.46,13.33]:top(-18,y,3.5,17.9,.61,510,(.886,.935,1))
    else:top(10.5,5,6,23,15,2100)
    report.append(dict(scene=key,mesh_data=len(mesh),mesh_objects=len(objs),cameras=len(cameras),triangles=sum(len(o.data.polygons) for o in objs)))
bpy.context.window.scene=bpy.data.scenes['A01']
bpy.ops.file.pack_all()
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/'P18.blend'),compress=True)
bpy.ops.wm.open_mainfile(filepath=str(R/'Scenes'/'P18.blend'))
assert len(bpy.data.scenes)==5
for r in report:
    s=bpy.data.scenes[r['scene']]
    assert sum(o.type=='MESH' for o in s.objects)==r['mesh_objects']
    assert s.camera
assert all(i.packed_file for i in bpy.data.images if i.source=='FILE')
(R/'Checks'/'Blender.json').write_text(json.dumps(report,indent=2)+'\n')
print('READBACK PASS',report)
