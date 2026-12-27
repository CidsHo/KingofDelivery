import bpy as b,csv,os,math
from mathutils import Matrix
s=b.context.scene
mode='C01' if 'C01 | Controls' in b.data.objects else 'S03'
b.ops.object.select_all(action='DESELECT')
obs=[o for o in s.objects if o.type=='MESH' and ('C01_Bay120' in o.name or o.users_collection[0].name.startswith(('08 Original','09 Glass','06 Optional')) or o.name=='P13 037 voucher shoe')]
catalog={}
for o in sorted(obs,key=lambda o:o.name):
 name=o.name.split('.')[0].replace('P13 037 voucher shoe','SM_KOD_B03_VoucherShoe')
 if 'EntryLeaf' in name and o.parent.name.endswith('_R'):name=name+'R'
 if name in catalog:continue
 tmp=o.copy();tmp.data=o.data.copy();tmp.animation_data_clear();tmp.hide_render=False;tmp.hide_viewport=False;s.collection.objects.link(tmp);tmp.parent=None;tmp.matrix_world=Matrix.Identity(4)
 if 'EntryLeaf' in name:tmp.data.transform(Matrix.Translation((0,.026 if name.endswith('R') else -.026,0)))
 tmp.select_set(True);b.context.view_layer.objects.active=tmp;b.context.view_layer.update()
 me=tmp.evaluated_get(b.context.evaluated_depsgraph_get()).data
 path='FBX/'+name+'_v03.fbx'
 export='C01_Ware' not in name and 'C01_Bay120' not in name
 catalog[name]=[name,*(round(d*100,4) for d in tmp.dimensions),len(me.loop_triangles),len(me.uv_layers),len(me.materials),'/'.join(m.name for m in me.materials),1 if "EntryLeaf" in name else sum(a.data==o.data for a in obs),path if export else 'v02 geometry']
 if export:
  b.ops.export_scene.fbx(filepath=os.path.abspath(path),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',use_mesh_modifiers=True,mesh_smooth_type='FACE',use_triangles=True,path_mode='RELATIVE',bake_anim=False)
 b.data.objects.remove(tmp,do_unlink=True)
with open(mode+'_Catalog.csv','w') as f:
 w=csv.writer(f);w.writerow(['mesh','Xcm','Ycm','Zcm','tris','UV','slots','materials','instances','source']);w.writerows(catalog.values())
with open('QA/'+mode+'_FBX.csv','w') as f:
 w=csv.writer(f);w.writerow(['mesh','max_error_cm','origin_error_cm','UV','triangles','normal_min_length','result'])
 for name,row in catalog.items():
  if not row[-1].endswith('.fbx'):continue
  b.ops.wm.read_factory_settings(use_empty=True)
  b.ops.import_scene.fbx(filepath=os.path.abspath(row[-1]),use_image_search=False)
  o,=[o for o in b.context.scene.objects if o.type=='MESH']
  e=max(abs(100*d-v) for d,v in zip(o.dimensions,row[1:4]));p=100*o.location.length;u=len(o.data.uv_layers);t=len(o.data.loop_triangles);n=min(a.normal.length for a in o.data.polygons)
  w.writerow([name,round(e,6),p,u,t,round(n,5),'PASS' if e<.01 and p<.001 and u and t==row[4] and n>.99 else 'CHECK'])
