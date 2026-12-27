from pathlib import Path
import bpy as b,csv,math
R=Path(__file__).resolve().parents[1]
D=b.data;S=b.context.scene
masters=D.collections['A11 | 08 FBX masters'];masters.hide_viewport=False
b.context.view_layer.update()
b.ops.object.select_all(action='DESELECT')
results=[]
for o in list(masters.objects):
 o.select_set(True);b.context.view_layer.objects.active=o
 if 'Panel' in o.name and len(o.data.materials)==1:
  # Slot one is the unmirrored -Y print and can be rebound without changing geometry.
  o.data.materials.append(D.materials['P04 green'])
  for p in o.data.polygons:
   if p.normal.y<-.99:p.material_index=1
 me=o.evaluated_get(b.context.evaluated_depsgraph_get()).data
 rec=[o.name,*[round(x*100,4) for x in o.dimensions],len(me.loop_triangles),len(me.materials),len(me.uv_layers)]
 path=R/'FBX'/(o.name+'.fbx')
 b.ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_scale_options='FBX_SCALE_UNITS',use_triangles=True,bake_anim=False,path_mode='RELATIVE',use_custom_props=True)
 results.append(rec);o.select_set(False)
with open(R/'Catalog.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Asset X_cm Y_cm Z_cm Triangles Slots UV Origin File Reimport'.split())
 for rec in results:
  n=rec[0];b.ops.wm.read_factory_settings(use_empty=True)
  b.ops.import_scene.fbx(filepath=str(R/'FBX'/(n+'.fbx')),use_image_search=False);o,=b.context.scene.objects
  same=all(p.normal.length>.99 for p in o.data.polygons) and all(abs(x*100-y)<.01 for x,y in zip(o.dimensions,rec[1:4])) and o.location.length<.0001 and len(o.data.loop_triangles)==rec[4] and len(o.data.materials)==rec[5] and len(o.data.uv_layers)==rec[6]>0
  w.writerow([*rec,'Hinge' if 'Leaf' in n else 'Center','FBX/'+n+'.fbx','PASS' if same else 'FAIL'])
  assert same,(n,rec,tuple(o.dimensions),len(o.data.loop_triangles))
