import bpy as b,csv,os,math
from mathutils import Vector
s=b.context.scene
v='B_SH003_v01'
def coords(seq):return [round(x*100,4) for x in seq]
def save(k,rows):
 with open(v+'_'+k+'.csv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
objs=sorted([o for o in s.objects if o.name.startswith('SM_KOD_B03_')],key=lambda o:o.name)
seen={};layout=[['模块','X_cm','Y_cm','Z_cm','RotZ_deg','集合']];cat=[['资产名','相对路径','X_cm','Y_cm','Z_cm','安装基准XYZ_cm','绕Z度','三角面','材质槽','材质名','可替换项','数量']]
b.ops.object.select_all(action='DESELECT')
for o in objs:
 key=o.name.split('.')[0];seen.setdefault(key,[]).append(o)
 layout.append([key,*coords(o.location),round(math.degrees(o.rotation_euler.z),2),o.users_collection[0].name])
 pts=[o.matrix_world@Vector(p) for p in o.bound_box]
 assert not all(max(t)>lo+.00001 and min(t)<hi-.00001 for t,lo,hi in zip(zip(*pts),(2.2,3.79,.98),(2.8,4.29,1.43))),o.name
assert all(abs(b.data.objects['Eye | '+str(j)].location.z-1.53)<1e-6 for j in (1,2))
assert [row[1:4] for row in layout if row[0].endswith('Top100')]==[[100,370,94],[200,370,94],[300,370,94]]
assert not any(not os.path.isfile(b.path.abspath(im.filepath)) for im in b.data.images if im.source=='FILE' and im.users)
save('Layout',layout)
for key,group in seen.items():
 o=group[0];mat=o.matrix_world.copy();pos=coords(o.location);rot=round(math.degrees(o.rotation_euler.z),2)
 o.location=(0,0,0);o.rotation_euler=(0,0,0);o.select_set(True);b.context.view_layer.objects.active=o;b.context.view_layer.update()
 file='FBX/'+key+'_'+v+'.fbx'
 mesh=o.evaluated_get(b.context.evaluated_depsgraph_get()).data
 assert mesh.uv_layers.active
 rep='D 临时图案' if key.endswith('Temp') else '素底' if key.endswith('Blank') else '铰链' if key.endswith('EntryLeaf') else '独立件'
 cat.append([key,file,*coords(o.dimensions),' / '.join(map(str,pos)),rot,len(mesh.loop_triangles),len(mesh.materials),','.join(m.name for m in mesh.materials),rep,len(group)])
 b.ops.export_scene.fbx(filepath=os.path.abspath(file),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',use_mesh_modifiers=True,mesh_smooth_type='FACE',use_triangles=True,path_mode='RELATIVE',bake_anim=False,add_leaf_bones=False)
 o.select_set(False);o.matrix_world=mat
save('Catalog',cat)
print('EXPORTED',len(cat)-1,len(layout)-1)
