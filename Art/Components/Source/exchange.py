"""One transport mesh per part. Source scene and linked library remain unmodified."""
from pathlib import Path
import bpy as b, csv
R=Path(__file__).resolve().parents[1]
out=R/'FBX';out.mkdir(exist_ok=True)
assert Path(b.data.filepath)==R/'ShopKit.blend'
byid={v['id']:v for v in csv.DictReader((R/'Registry.csv').open())}
def fname(k):return (k+'_'+byid[k]['version'] if byid[k]['source']=='KOD' else k)+'.fbx'
b.ops.object.select_all(action='DESELECT')
slots=[];uv={};pig={}
for k,v in byid.items():
 o=b.data.objects[k];me=o.data
 for i,slot in enumerate(me.materials):
  slots.append([k,i,slot.name,'/'.join(n.image.name for n in slot.node_tree.nodes if n.type=='TEX_IMAGE' and n.image)])
 uv[k]=len(me.uv_layers);pig[k]=len(me.color_attributes)
 if v['source']!='KOD':
  # The normalized vendor mesh has a metric bottom origin for all placements.
  # Relink the original maps for an FBX relative to this derivative directory.
  for m in me.materials:
   for n in m.node_tree.nodes:
    if n.type!='TEX_IMAGE' or not n.image:continue
    f=R.parent/Path(v['source']).parents[1]/'Layers'/Path(n.image.filepath).name
    if f.is_file():n.image.filepath=str(f)
 o.location=(0,0,0)
 o.select_set(True);b.context.view_layer.objects.active=o;b.context.view_layer.update()
 res=b.ops.export_scene.fbx(filepath=str(out/fname(k)),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',use_mesh_modifiers=True,mesh_smooth_type='OFF',use_triangles=True,colors_type='LINEAR',path_mode='RELATIVE',bake_anim=False)
 assert 'FINISHED' in res
 o.select_set(False)
def report(path,cols,data):
 with path.open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(cols.split());w.writerows(data)
report(R/'Slots.csv','id slot material images',slots)
b.ops.wm.read_factory_settings(use_empty=True)
rows=[]
for k,v in byid.items():
 b.ops.object.select_all(action='DESELECT')
 b.ops.import_scene.fbx(filepath=str(out/fname(k)),use_anim=False,colors_type='LINEAR')
 o,=b.context.selected_objects;o.data.calc_loop_triangles()
 error=max(abs(o.dimensions[i]-float(v[a])) for i,a in enumerate(['width_m','depth_m','height_m']))
 valid=(len(o.data.loop_triangles)==int(v['triangles']) and error<.00002 and len(o.data.materials)==int(v['slots']) and len(o.data.uv_layers)==uv[k] and len(o.data.color_attributes)==pig[k])
 row=[k,fname(k),round(1000*error,5),len(o.data.loop_triangles),len(o.data.materials),len(o.data.uv_layers),len(o.data.color_attributes),'pass' if valid else 'fail']
 if not valid:print('DIFFERENCE',row,flush=True)
 rows.append(row)
report(R/'FBX_Check.csv','id file dim_delta_mm triangles materials uv_sets color_sets status',rows)
assert all(r[-1]=='pass' for r in rows)
print('READBACK',len(rows),flush=True)
