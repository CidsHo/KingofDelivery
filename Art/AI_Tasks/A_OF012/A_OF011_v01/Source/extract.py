import bpy as b, csv, json,sys,os
from pathlib import Path
from mathutils import Matrix,Vector
R=Path(__file__).resolve().parents[1];S=b.context.scene;O=b.data.objects
b.context.preferences.filepaths.save_version=0
assert not [i.filepath for i in b.data.images if i.users and i.filepath and not i.packed_file and not Path(b.path.abspath(i.filepath)).exists()]
lights=[]
for st,value in [('Night',-1),('Off',0)]:
 ctrl=O['CTRL A12_1206'];ctrl['override']=value;ctrl.update_tag();S.frame_set(1290);b.context.view_layer.update()
 for r in csv.DictReader(open(R/'Source/Copy/Kit.csv',encoding='utf-8-sig')):
  if r['State']!=st or r['Zone'] not in ('A12_1206','A12_Hall'):continue
  typ,k=r['Object'].split('/')
  if typ=='light':v=O[k].data.energy
  else:
   n=next(n for n in b.data.materials[k].node_tree.nodes if n.type in ['BSDF_PRINCIPLED','EMISSION'])
   v=n.inputs['Emission Strength' if n.type=='BSDF_PRINCIPLED' else 'Strength'].default_value
  lights.append([st,r['Zone'],k,r['Intensity'],round(v,6),abs(v-float(r['Intensity']))<.001])
with open(R/'Checks/Light.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Mode','Zone','Object','P05','Measured','Pass']);w.writerows(lights)
print('MATCH',len(lights),sum(r[-1] for r in lights))
ctrl['override']=-1;ctrl.update_tag();S.frame_set(600)
for o in S.objects:
 if o.name.startswith('Pivot '):o['angle']=0.;o.update_tag()
b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
obs={};mob={};anchors={}
for i in dg.object_instances:
 o=i.object
 if o.type!='MESH' or o.hide_render:continue
 mat=i.matrix_world
 if not (-18<mat.translation.x<10 and -40<mat.translation.y<-18):continue
 if o.parent and o.parent.name.startswith('Pivot '):
  k=o.parent.name.split()[1];anchors[k]=[v*100 for v in o.parent.location];mob.setdefault(k,{})['Leaf' if 'Leaf' in o.name else 'Lever']=[[round(t*100,4) for t in (mat@Vector(v))[:2]] for v in o.bound_box];continue
 me=o.data
 if not me.vertices:continue
 # Connected components separate frame jambs and lintels
 par=list(range(len(me.vertices)))
 def root(x):
  while par[x]!=x:x=par[x]
  return x
 for e in me.edges:
  a,d=e.vertices;par[root(a)]=root(d)
 parts={}
 for v in me.vertices:parts.setdefault(root(v.index),[]).append(mat@v.co)
 for j,pts in parts.items():
  lo,hi=[[round(func(t)*100,4) for t in zip(*pts)] for func in (min,max)]
  if hi[2]>4681.4 and lo[2]<4890 and -1900<hi[0] and lo[0]<610 and hi[1]>-3630 and lo[1]<-2000:obs[o.name+'#'+str(j)+'@'+str(len(obs))]=lo+hi
(R/'Checks/Geometry.json').write_text(json.dumps([obs,mob,anchors]))
print('COUNT',len(obs),anchors)
b.ops.object.select_all(action='DESELECT')
assets={}
for o in S.objects:
 if o.type=='MESH' and o.data.name.startswith('SM_KOD_A11_') and o.data.name.endswith('_P1'):assets[o.data.name]=o
report=[]
for name,o in sorted(assets.items()):
 x=o.copy();S.collection.objects.link(x);x.matrix_world=Matrix.Identity(4);x.select_set(True);b.context.view_layer.objects.active=x;b.context.view_layer.update()
 me=x.evaluated_get(dg).data;me.calc_loop_triangles();dims=[round(t*100,4) for t in x.dimensions];count=len(me.loop_triangles);slots=len(me.materials)
 path=R/'FBX'/(name+'.fbx')
 first=O[name];first.name='before export';x.name=name
 b.ops.export_scene.fbx(filepath=str(path),use_selection=True,object_types={'MESH'},apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Y',axis_up='Z',mesh_smooth_type='FACE',use_triangles=True,use_mesh_modifiers=True,bake_anim=False,path_mode='RELATIVE')
 b.data.objects.remove(x,do_unlink=True);first.name=name
 b.ops.import_scene.fbx(filepath=str(path),use_anim=False)
 x,=b.context.selected_objects;x.data.calc_loop_triangles();err=max(abs(t*100-q) for t,q in zip(x.dimensions,dims))
 report.append([name,*dims,count,slots,round(err,6),x.location.length<1e-5 and err<.002 and len(x.data.uv_layers)>0 and len(x.data.loop_triangles)==count and len(x.data.materials)==slots]);b.data.objects.remove(x,do_unlink=True)
with open(R/'Checks/Catalog.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['Mesh','X_cm','Y_cm','Z_cm','Tris','Slots','Error_cm','Pass']);w.writerows(report)
print('FBX',len(assets))
# Keep editable spine and its P0 camera rig in a local space copy
for o in list(S.objects):
 keep=o.name.startswith('P0 ') or o.name in ['Pivot Pantry','Pivot Meeting'] or (o.parent and o.parent.name in ['Pivot Pantry','Pivot Meeting']) or o.name.startswith('SM_KOD_A11_Meeting_Face') or 'Base33_P1.001' in o.name
 if o.users_collection and o.users_collection[0].name in ['P1 | Spine 200 x 800','P1 | Detachable stop']:keep=True
 if o.name in ['tile.002','glow.004','glow.005','glow.006','iron.079','iron.080','iron.081','Practical.004','Practical.005','Practical.006']:keep=True
 if keep:
  if not o.parent:o.location+=Vector((13,36.1,-46.8))
  if o.type=='LIGHT':o.data.animation_data_clear();o.data.energy=26
 else:b.data.objects.remove(o,do_unlink=True)
S.timeline_markers.clear()
for n,num in zip(['South','North','Door','Approach'],[101,111,121,131]):S.timeline_markers.new(n,frame=num).camera=O['P0 '+n]
S.camera=O['P0 North'];S.frame_set(111)
S.world=b.data.worlds.new('Isolated study');S.world.color=(.32,.32,.33)
for m in b.data.materials:
 if m.node_tree:m.node_tree.animation_data_clear()
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF011_v01_Spine.blend'))
