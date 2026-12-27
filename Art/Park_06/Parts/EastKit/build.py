"""Blender 4.3.2, run headless in a disposable process without a user file.
Use: blender --background -t 1 --factory-startup --python-exit-code 1 --python build.py
"""
from pathlib import Path
import bpy as b
from mathutils import Vector
import csv,json,struct

assert b.app.background and not b.data.filepath, 'Use --background --factory-startup in a fresh process'
here=Path(__file__).resolve().parent
anchors={'1208':(-790,-2800,4680),'1209':(-430,-2800,4680),'1210':(-70,-2800,4680)}
b.ops.wm.read_factory_settings(use_empty=True)
exec((here.parent/'east.py').read_text(),{'__name__':'__main__'})
rooms={c['bay']:list(c.objects) for c in b.data.collections if c.get('overlay')=='P06'}
assert len(rooms)==3 and sum(map(len,rooms.values()))==313
assert all(o.type=='MESH' and o.active_material.name.startswith('P06 East | ') for objs in rooms.values() for o in objs)
palette=sorted({o.active_material for objs in rooms.values() for o in objs},key=lambda m:m.name)
assert len(palette)<=32
def properties(m):
    p=m.node_tree.nodes.get('Principled BSDF').inputs
    return tuple(p['Base Color'].default_value[:3]),p['Roughness'].default_value,p['Metallic'].default_value,p['Base Color'].is_linked

def table(name,keys,rows):
    with (here/(name+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(keys.split()); w.writerows(rows)
rows=[]
for i,m in enumerate(palette):
    rgb,r,mt,tex=properties(m)
    rows.append([i,m.name,*[round(c,6) for c in rgb],round(r,4),round(mt,4),int(tex)])
table('Palette','Index Original LinearR LinearG LinearB Roughness Metallic DroppedNoise',rows)
# Eight texels of bleed on each side of every swatch. glTF roughness G and metallic B.
def image(name,orm):
    im=b.data.images.new(name,width=512,height=8,alpha=False,float_buffer=False)
    pix=[]
    for j in range(32):
        rgb,r,m,_=properties(palette[j%len(palette)])
        pix+=([1,r,m,1] if orm else [*(x*12.92 if x<=.0031308 else 1.055*x**(1/2.4)-.055 for x in rgb),1])*16
    im.colorspace_settings.name='Non-Color' if orm else 'sRGB'
    im.pixels.foreach_set(pix*8);im.update();im.pack()
    return im
mat=b.data.materials.new('P06_East_Palette');mat.use_nodes=True
n=mat.node_tree.nodes;l=mat.node_tree.links.new
bs=n.get('Principled BSDF')
for orm in (False,True):
    t=n.new('ShaderNodeTexImage');t.image=image('P06_East_'+('ORM' if orm else 'Color'),orm)
    t.interpolation='Closest';t.location=(-600,-270 if orm else 80)
    if orm:
        sep=n.new('ShaderNodeSeparateColor');sep.location=(-310,-240)
        l(t.outputs['Color'],sep.inputs[0])
        l(sep.outputs[1],bs.inputs['Roughness']);l(sep.outputs[2],bs.inputs['Metallic'])
    else:l(t.outputs['Color'],bs.inputs['Base Color'])
def bounds(points):
    return [f(p[i] for p in points) for f in (min,max) for i in range(3)]
def part(o):
    if o.name.split(' | ')[1].startswith(('Pull anchor','Kick plate','Bottom gasket','Glazing safety band')):return 'LeafTrim'
    if 'Scuff' in o.name and abs(o.location.y+28.0724)<.0001:return 'LeafTrim'
    return 'Fixed'
def stats(objs,g,offset):
    pts=[];triangles=0
    for o in objs:
        p=o.evaluated_get(g);me=p.data;me.calc_loop_triangles()
        triangles+=len(me.loop_triangles)
        pts.extend([p.matrix_world@v.co-offset for v in me.vertices])
    return bounds(pts),triangles
def merged(room,k,objs,g,off):
    vertices=[];faces=[];slots=[]
    for o in objs:
        p=o.evaluated_get(g)
        me=p.data
        base=len(vertices)
        vertices.extend(p.matrix_world@v.co-off for v in me.vertices)
        faces.extend([tuple(base+i for i in f.vertices) for f in me.polygons])
        slots.extend([palette.index(o.active_material)]*len(me.polygons))
    name='East_'+room+'_'+k
    me=b.data.meshes.new(name);me.from_pydata(vertices,[],faces);me.materials.append(mat)
    uv=me.uv_layers.new(name='Palette')
    for f,j in zip(me.polygons,slots):
        for i in f.loop_indices:uv.data[i].uv=((j+.5)/32,.5)
    ob=b.data.objects.new(name,me);b.context.scene.collection.objects.link(ob)
    return ob

g=b.context.evaluated_depsgraph_get()
stats0={r:stats(objs,g,Vector(anchors[r])*.01) for r,objs in rooms.items()}
# Reduce only the new in-memory copy's edge segments. The source overlay stays editable.
for objs in rooms.values():
    for o in objs:
        for mod in o.modifiers:
            assert mod.type=='BEVEL'
            mod.segments=1
b.context.view_layer.update()
meta={}
for room,objs in rooms.items():
    off=Vector(anchors[room])*.01
    b.ops.object.select_all(action='DESELECT')
    result=[merged(room,k,[o for o in objs if part(o)==k],g,off) for k in ('Fixed','LeafTrim')]
    b.context.view_layer.update()
    for o in result:o.select_set(True)
    expected,tris=stats(result,b.context.evaluated_depsgraph_get(),Vector())
    source,count0=stats0[room]
    name='East_'+room+'.glb'
    assert 'FINISHED' in b.ops.export_scene.gltf(filepath=str(here/name),use_selection=True,export_format='GLB',export_yup=True,export_animations=False,export_cameras=False,export_lights=False,export_image_format='AUTO')
    blob=(here/name).read_bytes()
    assert len(blob)<500000
    data=json.loads(blob[20:20+struct.unpack_from('<I',blob,12)[0]])
    assert len(data['nodes'])==len(data['meshes'])==2
    assert len(data['materials'])==1
    pbr=data['materials'][0]['pbrMetallicRoughness']
    assert {'baseColorTexture','metallicRoughnessTexture'}<=pbr.keys()
    assert len(data['images'])==2 and all('bufferView' in im for im in data['images'])
    assert all(len(m['primitives'])==1 for m in data['meshes'])
    meta[room]=(name,len(objs),count0,len(set(o.active_material for o in objs)),source,expected,tris,len(blob))
install=[];qa=[]
for room,(name,objects,count0,mats,source,expected,tris,size) in meta.items():
    b.ops.wm.read_factory_settings(use_empty=True)
    assert 'FINISHED' in b.ops.import_scene.gltf(filepath=str(here/name))
    b.context.view_layer.update()
    objs=list(b.context.scene.objects)
    assert len(objs)==2 and all(o.type=='MESH' and len(o.data.uv_layers)==1 and len(o.material_slots)==1 and o.location.length<.00001 for o in objs)
    assert all((o.matrix_world[j]-Vector([float(i==j) for i in range(4)])).length<1e-5 for j in range(4) for o in objs)
    assert len(set(o.active_material for o in objs))==1
    assert len([n for n in objs[0].active_material.node_tree.nodes if n.type=='TEX_IMAGE' and n.image is not None])>=2
    test,total=stats(objs,b.context.evaluated_depsgraph_get(),Vector())
    err=max(abs(x-y) for x,y in zip(expected,test))*1000
    reduction=max(abs(x-y) for x,y in zip(source,test))*1000
    assert err<.01 and total==tris
    dims=[round((test[i+3]-test[i])*100,3) for i in range(3)]
    install.append([room,name,*anchors[room],0,1,'+Y','+Z',*dims])
    qa.append([room,objects,count0,mats,2,total,1,2,size,round(err,6),round(reduction,6),*[round(x*100,4) for x in test]])
    print('OK',install[-1],qa[-1],flush=True)
table('Install','Room File X_cm Y_cm Z_cm Yaw_deg UniformScale LocalIn LocalUp Width_cm Depth_cm Height_cm',install)
table('Check','Room SourceObjects SourceTriangles SourceMaterials Meshes ImportedTriangles ImportedMaterials Primitives SizeBytes MaxBoundsRoundtrip_mm MaxBoundsVsOriginal_mm Xmin_cm Ymin_cm Zmin_cm Xmax_cm Ymax_cm Zmax_cm',qa)
