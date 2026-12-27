"""Export v04 modules, one local mesh per FBX, verify by re-import, compress for transport."""
from pathlib import Path
import bpy as b, csv, math, zipfile, os, tempfile
from mathutils import Matrix
s=b.context.scene;mode='C01' if 'C01 | Controls' in s.objects else 'S03'
b.ops.object.select_all(action='DESELECT')
obs=sorted([o for o in s.objects if o.type=='MESH' and o.users_collection[0].name.startswith('04 | ')],key=lambda o:o.name)
catalog={};archive='FBX/B_SH003_v04_'+mode+'_Modules.zip'
with open(mode+'_Layout.csv','w') as f:
 w=csv.writer(f);w.writerow(['Instance','Mesh','Group','X_cm','Y_cm','Z_cm','Yaw_deg','Scale','Controls','Default_on'])
 for o in obs:
  a=o.animation_data;dr=next((p.driver for p in a.drivers if p.data_path=='hide_render'),None) if a else None
  w.writerow([o.name,o.data.name,o.users_collection[0].name,*[round(i*100,4) for i in o.location],round(math.degrees(o.rotation_euler.z),4),round(o.scale.x,5),'+'.join(v.targets[0].data_path[2:-2] for v in dr.variables) if dr else '',int(not o.hide_render)])
with tempfile.TemporaryDirectory(dir='FBX') as d:
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=7) as files:
  for o in obs:
   name=o.data.name
   if name in catalog:continue
   tmp=o.copy();tmp.data=o.data.copy();tmp.animation_data_clear();tmp.hide_render=False;tmp.hide_viewport=False
   s.collection.objects.link(tmp);tmp.parent=None;tmp.matrix_world=Matrix.Identity(4)
   tmp.select_set(True);b.context.view_layer.objects.active=tmp;b.context.view_layer.update()
   me=tmp.evaluated_get(b.context.evaluated_depsgraph_get()).data
   path=name+'_v04.fbx'
   catalog[name]=[name,*(round(v*100,4) for v in tmp.dimensions),len(me.loop_triangles),len(me.uv_layers),len(me.materials),'/'.join(m.name for m in me.materials),sum(a.data==o.data for a in obs),archive,path]
   b.ops.export_scene.fbx(filepath=str(Path(d,path).absolute()),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',use_mesh_modifiers=True,mesh_smooth_type='FACE',use_triangles=True,path_mode='STRIP',bake_anim=False)
   files.write(Path(d,path),path)
   b.data.objects.remove(tmp,do_unlink=True)
 with open(mode+'_Catalog.csv','w') as f:
  w=csv.writer(f);w.writerow(['mesh','Xcm','Ycm','Zcm','tris','UV','slots','materials','instances','archive','file']);w.writerows(catalog.values())
 b.ops.wm.read_factory_settings(use_empty=True)
 with open('QA/'+mode+'_FBX.csv','w') as f:
  w=csv.writer(f);w.writerow(['mesh','max_error_cm','origin_error_cm','UV','triangles','normal_min_length','result'])
  for name,row in catalog.items():
   b.ops.import_scene.fbx(filepath=str(Path(d,row[-1]).absolute()),use_image_search=False)
   o,=[o for o in b.context.scene.objects if o.type=='MESH']
   e=max(abs(100*v-x) for v,x in zip(o.dimensions,row[1:4]));p=100*o.location.length;u=len(o.data.uv_layers);t=len(o.data.loop_triangles);n=min(a.normal.length for a in o.data.polygons)
   w.writerow([name,round(e,6),p,u,t,round(n,5),'PASS' if e<.01 and p<.001 and u and t==row[4] and n>.99 else 'CHECK'])
   b.data.objects.remove(o,do_unlink=True)
