import bpy as b,csv,os
from mathutils import Matrix
from pathlib import Path
from math import degrees
R=Path(__file__).resolve().parents[1]
def write(k,rows):
 with open(R/('A_OF012_v01_'+k+'.csv'),'w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
A={};inst=[['Instance','Asset','X_cm','Y_cm','Z_cm','Yaw_deg']]
for o in b.context.scene.objects:
 if o.type!='MESH' or not o.name.startswith('SM_KOD_A12_') or 'Backdrop' in o.name:continue
 A.setdefault(o.data.name,o)
 inst.append([o.name,o.data.name,*[round(v*100,4) for v in o.location],round(degrees(o.rotation_euler.z),3)])
write('Layout',inst)
b.ops.object.select_all(action='DESELECT')
rows=[['Asset','Path','X_cm','Y_cm','Z_cm','MinX_cm','MinY_cm','MinZ_cm','Tris','Slots','Materials','Instances','UV']]
maps=[['Material','Texture','Space','Usage']]
for m in b.data.materials:
 if m.name.startswith('M_A12_'):
  for n in m.node_tree.nodes:
   if n.type=='TEX_IMAGE':
    im=n.image;path=Path(b.path.abspath(im.filepath));assert path.exists()
    maps.append([m.name,'Textures/'+path.name,im.colorspace_settings.name, 'Normal +Y' if '_N_' in path.name else 'Roughness' if '_R_' in path.name else 'Base Color + Emission' if '_LED_' in path.name else 'Base Color'])
write('Materials',maps)
for name,src in sorted(A.items()):
 obj=src.copy();b.context.scene.collection.objects.link(obj);obj.matrix_world=Matrix.Identity(4)
 obj.select_set(True);b.context.view_layer.objects.active=obj;b.context.view_layer.update()
 mesh=obj.evaluated_get(b.context.evaluated_depsgraph_get()).data
 mesh.calc_loop_triangles()
 file='FBX/'+name+'.fbx'
 rows.append([name,file,*[round(v*100,3) for v in obj.dimensions],*[round(v*100,3) for v in obj.bound_box[0]],len(mesh.loop_triangles),len(mesh.materials),' | '.join(m.name for m in mesh.materials),sum(row[1]==name for row in inst),'UV0'])
 # Name the exported node after its mesh, restoring the live instance afterwards.
 old=b.data.objects[name];old.name='TemporaryOriginal';obj.name=name
 b.ops.export_scene.fbx(filepath=str(R/file),use_selection=True,object_types={'MESH'},apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Y',axis_up='Z',mesh_smooth_type='FACE',use_triangles=True,use_mesh_modifiers=True,bake_anim=False,path_mode='RELATIVE',use_custom_props=False)
 b.data.objects.remove(obj,do_unlink=True);old.name=name
write('Catalog',rows)
print(len(rows)-1,len(inst)-1,len(maps)-1)
