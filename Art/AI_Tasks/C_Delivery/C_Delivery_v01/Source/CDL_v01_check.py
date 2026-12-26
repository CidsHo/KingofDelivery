import bpy as b, csv, math
from mathutils.bvhtree import BVHTree
from pathlib import Path
root=Path(__file__).resolve().parents[1]
log=[]
def report(*args):
 line=' '.join(map(str,args));print(line);log.append(line)
def bounds(points):
 return [[round(f(p[i] for p in points)*100,4) for i in range(3)] for f in (min,max)]
def cloud(o):
 return [o.matrix_world@v.co for v in o.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices]
def tree(o):
 return BVHTree.FromPolygons(cloud(o),[list(p.vertices) for p in o.evaluated_get(b.context.evaluated_depsgraph_get()).data.polygons])
for im in b.data.images:
 if im.source=='FILE' and im.users>0:
  assert im.filepath.startswith('//') and Path(b.path.abspath(im.filepath)).is_file(),im.filepath
  report(im.filepath,im.colorspace_settings.name)
for c in b.context.scene.collection.children:
 if c.name[:2] in ['02','03','04']:
  c.hide_viewport=False;b.context.view_layer.update()
  obs=[o for o in c.objects if o.type=='MESH']
  lo,hi=bounds([v for o in obs for v in cloud(o)])
  report(c.name,lo,hi)
  assert all(x>=y-.01 for x,y in zip(lo,[220,379,98])) and all(x<=y+.01 for x,y in zip(hi,[280,429,143]))
  for o in obs:
   report(o.name,'cm',list(round(v*100,4) for v in o.location),'deg',round(math.degrees(o.rotation_euler.z),3),'bottom',bounds(cloud(o))[0][2])
   if 'Cup' in o.name:
    tray=next(x for x in obs if 'Tray' in x.name)
    pairs=tree(o).overlap(tree(tray))
    bad=[i for i,j in pairs if max(cloud_z for cloud_z in [o.data.vertices[v].co.z for v in o.data.polygons[i].vertices])>.001]
    report('Cup intersections above seat rim',len(bad));assert not bad
   if 'Ticket' in o.name:report('Receipt intersections',len(tree(o).overlap(tree(next(x for x in obs if 'Bag' in x.name)))))
for row in csv.DictReader(open(root/'CDL_v01_catalog.csv',encoding='utf-8-sig')):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.ops.import_scene.fbx(filepath=str(root/row['File']))
 o,=b.context.scene.objects
 lo,hi=bounds(cloud(o))
 report(o.name,lo,hi,len(o.data.loop_triangles),'UV',len(o.data.uv_layers),'slots',len(o.material_slots),'rotation',list(round(v,3) for v in o.rotation_euler))
 assert len(o.data.uv_layers)>0 and abs(lo[2])<.01 and o.location.length<.0001
 assert all(abs(h-l-float(row[k+'_cm']))<.01 for h,l,k in zip(hi,lo,'XYZ'))
 assert len(o.data.loop_triangles)==int(row['Tris'])
(root/'CDL_v01_QA.txt').write_text('\n'.join(log))
