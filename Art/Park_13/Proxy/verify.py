"""Run on reopened Proxy.blend. Compare GLB payloads with all 34 imported world meshes."""
from pathlib import Path
import bpy as b,csv,struct,json,hashlib,math,sys
from mathutils import Vector
here=Path(__file__).resolve().parent
catalog=json.loads((here/'Map.json').read_text())
s=b.context.scene
ctrl=s.objects['CTRL Proxy']
assert ctrl['Night']==0. and len(b.data.materials)==4
assert len([o for o in s.objects if o.type=='MESH'])==len(catalog['lots'])==34
def bounds(verts):
    return [f(axis) for f in (min,max) for axis in zip(*verts)]
records=[];total=0
for k,row in catalog['lots'].items():
    glb=(here/row['file']).read_bytes()
    magic,v,length,t,chunk=struct.unpack_from('<4sIII4s',glb)
    assert (magic,v,length,chunk)==(b'glTF',2,len(glb),b'JSON')
    assert hashlib.sha256(glb).hexdigest()==row['sha256']
    doc=json.loads(glb[20:20+t])
    assert len(doc['nodes'])==len(doc['meshes'])==1 and 'images' not in doc
    assert doc['nodes'][0]['name']==row['mesh'] and not set(doc['nodes'][0]).intersection({'matrix','rotation','translation','scale'})
    def read(i,fmt):
        a=doc['accessors'][i];view=doc['bufferViews'][a['bufferView']]
        n=28+t+view['byteOffset']
        return list(struct.iter_unpack('<'+fmt,glb[n:n+view['byteLength']]))
    pts=[];counts={};windows=0
    for p in doc['meshes'][0]['primitives']:
        a=p['attributes']
        coords=read(a['POSITION'],'fff')
        normals=read(a['NORMAL'],'fff')
        color=read(a['COLOR_0'],'BBBB')
        assert len(coords)==len(color)==len(normals)
        assert min(c[3] for c in color)==255 and doc['accessors'][a['COLOR_0']]['normalized']
        assert all(abs(sum(x*x for x in v)-1)<.0001 for v in normals)
        pts.extend((x,-z,y) for x,y,z in coords)
        faces=read(p['indices'],'HHH')
        assert all(max(v)<len(coords) and min(v)>=0 for v in faces)
        name=doc['materials'][p['material']]['name']
        counts[name]=len(faces)
        assert name in row['slot_triangles'] and counts[name]>0
    assert counts==row['slot_triangles']
    obj=s.objects[row['mesh']]
    assert obj.parent==ctrl and (obj.matrix_world.translation-Vector(row['origin_m'])).length<.00001
    assert obj.scale==Vector((1.,1.,1.)) and max(abs(t) for t in obj.rotation_euler)<.0001
    mesh=obj.data
    assert len(mesh.vertices)==len(pts) and len(mesh.color_attributes)>0
    assert len(mesh.loop_triangles)==row['triangles'] and all(f.area>1.e-8 for f in mesh.polygons)
    slots={m.name:0 for m in mesh.materials}
    for f in mesh.polygons:slots[mesh.materials[f.material_index].name]+=len(f.vertices)-2
    assert slots==counts
    before=bounds(pts)
    after=bounds([v.co for v in mesh.vertices])
    error=max(abs(a-bb) for a,bb in zip(before,after))
    assert error<.0001 and abs(after[2])<.0001 and after[5]>row['roof_m']
    world=bounds([obj.matrix_world@v.co for v in mesh.vertices])
    minx,miny,maxx,maxy=row['bounds_xy_m']
    assert world[0]<=minx+.001 and world[1]<=miny+.001 and world[3]>=maxx-.001 and world[4]>=maxy-.001
    assert world[0]>=minx-4 and world[1]>=miny-4 and world[3]<=maxx+4 and world[4]<=maxy+4
    records.append([k,len(glb),len(mesh.vertices),len(mesh.loop_triangles),len(mesh.materials),len(mesh.color_attributes),round(error,7),*[round(x,4) for x in world]])
    total+=len(mesh.loop_triangles)
assert total==catalog['triangles'] and total<100000
for night in (0.,.5,1.,0.):
    ctrl['Night']=night;ctrl.update_tag();b.context.view_layer.update()
    for name,gain in [('P13_Warm',1.74),('P13_Cool',1.11)]:
        bs=next(t for t in b.data.materials[name].node_tree.nodes if t.type=='BSDF_PRINCIPLED')
        assert abs(bs.inputs['Emission Strength'].default_value-night*gain)<.0001
    assert abs(s.objects['P13 Sun'].data.energy-2.46*(1-night))<.0001
with (here/'QA.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('lot bytes imported_vertices imported_triangles slots color_layers axis_bound_error_m xmin ymin zmin xmax ymax zmax'.split())
    w.writerows(records)
print('PASS P13',len(records),sum(r[1] for r in records),'bytes',total,'triangles',flush=True)
