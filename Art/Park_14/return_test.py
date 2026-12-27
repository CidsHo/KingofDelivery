"""Re-open each static export with the Blender glTF importer. Check node counts, transforms and bounds."""
from pathlib import Path
import bpy as b,hashlib,csv,math,sys
from mathutils import Vector as V
R=Path(__file__).resolve().parent
dest=R/'Exchange'
rows=[]
for r in csv.DictReader((dest/'Map.csv').open()):
 b.ops.wm.read_factory_settings(use_empty=True)
 f=dest/r['File']
 assert hashlib.sha256(f.read_bytes()).hexdigest()==r['SHA256']
 assert b.ops.import_scene.gltf(filepath=str(f),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
 b.context.view_layer.update()
 ob=[o for o in b.context.scene.objects if o.type=='MESH']
 pos=[o.matrix_world@V(i) for o in ob for i in o.bound_box]
 limits=[fn(p[k] for p in pos) for fn in [min,max] for k in range(3)]
 ref=[float(r[k+mode+'_m']) for mode in ['min','max'] for k in 'XYZ']
 err=max(abs(a-c)*1000 for a,c in zip(limits,ref))
 assert all(math.isfinite(f) for f in limits)
 meshes={o.data for o in ob}
 assert len(ob)==int(r['Nodes'])
 assert len(meshes)==int(r['Meshes'])
 print('TEST',f.name,len(ob),len(meshes),err,flush=True)
 rows.append([f.name,len(ob),len(meshes),sum(len(m.loop_triangles) for m in meshes),sum(len(o.data.loop_triangles) for o in ob),round(err,4)])
with (R/'Checks/Exchange.csv').open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow(['File','Nodes','DistinctMeshes','MeshTriangles','InstancedTriangles','MaxBoxDelta_mm']);w.writerows(rows)
assert len(rows)==13 and max(r[-1] for r in rows)<.1
