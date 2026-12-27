import bpy as b,csv,math
from pathlib import Path
from mathutils import Vector,Matrix
R=Path(__file__).resolve().parents[1]
S=b.context.scene;O=b.data.objects
for name in ['CTRL West','CTRL Centre','CTRL East','P13 lift Street']:
 o=O[name];o['Open']=0.;o.update_tag()
b.context.view_layer.update();dg=b.context.evaluated_depsgraph_get()
groups={};catalog=[];assembly=[];keys={}
def add(n,key,x,y,z,objs,yaw=0):
 assembly.append([n,key,x,y,z,yaw])
 if n not in groups:groups[n]=(Vector((x,y,z))*.01,objs)
def parts(n):return [o for o in S.objects if o.get('kit')==n]
for i,x in enumerate([468,614.5,785.5,932]):
 for kind,z in [('Pedestal',0),('Reader',97.35)]:
  add(kind,kind+str(i),x,780,z,parts(kind+str(i)))
 for j,y in enumerate((746.2,813.8)):
  pads=[o for o in parts('Pad'+str(i)) if abs((o.matrix_world@Vector(o.bound_box[0])).y-y/100)<.14]
  add('NFCPad','NFC%d_%d'%(i,j),x,y,97.1,pads,180*j)
for o in S.objects:
 if o.name.startswith('Hinge '):
  x,y,z=[round(t*100,4) for t in o.location];add(('Wide' if 'Centre' in o.name else 'Standard')+'Paddle_'+o.name[-1],o.name,x,y,z,list(o.children))
 if 'pair' in o:
  x,y,z=[round(t*100,4) for t in o.location];add('LiftLeaf',o.name,x,y,z,[o])
for side in (-1,1):add('Return','Jamb '+str(side),554+side*72.425,1603.5,0,parts('Liner'+str(side)))
add('Cab','Cab',554,1738,0,parts('Cab'));add('Bridge','Bridge',554,1599,0,parts('Bridge'))
for x,y in [(1033,576.1),(1218,576.1),(200,1161.8),(1200,1161.8)]:
 objs=parts('Bench'+str(x));base=next(o for o in objs if o.name.startswith('Bench base'))
 add('BenchLong' if y>800 else 'Bench',base.name,round(base.location.x*100,3),y,0,objs)
b.ops.object.select_all(action='DESELECT')
for short,(base,objs) in groups.items():
 name='SM_KOD_A13_'+short+'_v01';vs=[];fs=[];slots=[];inds=[];uvs=[]
 assert objs,short
 print('Making',name,flush=True);dg=b.context.evaluated_depsgraph_get()
 for o in objs:
  e=o.evaluated_get(dg);m=e.to_mesh();off=len(vs)
  vs.extend([e.matrix_world@v.co-base for v in m.vertices])
  for p in m.polygons:
   face=[i+off for i in p.vertices];fs.append(face);mat=m.materials[p.material_index].original
   if mat not in slots:slots.append(mat)
   inds.append(slots.index(mat))
   axis=max(range(3),key=lambda i:abs((e.matrix_world.to_3x3()@p.normal)[i]))
   for vi in face:
    v=vs[vi];uvs.append((v[1 if axis==0 else 0],v[1 if axis==2 else 2]))
  e.to_mesh_clear()
 mesh=b.data.meshes.new(name);mesh.from_pydata(vs,[],fs);mesh.update()
 for ma in slots:
  key='A13Slot_'+ma.name
  slot=b.data.materials.get(key) or b.data.materials.new(key)
  slot.diffuse_color=ma.diffuse_color;mesh.materials.append(slot)
 for p,i in zip(mesh.polygons,inds):p.material_index=i
 uv=mesh.uv_layers.new(name='UV0')
 for l,pt in zip(uv.data,uvs):l.uv=pt
 mesh.calc_loop_triangles();o=O.new(name,mesh);S.collection.objects.link(o);o.select_set(True);b.context.view_layer.objects.active=o;b.context.view_layer.update()
 dims=[round(v*100,4) for v in o.dimensions]
 catalog.append([name,*dims,len(mesh.loop_triangles),len(slots),' | '.join(m.name for m in slots),len(objs)])
 b.ops.export_scene.fbx(filepath=str(R/'FBX'/(name+'.fbx')),use_selection=True,object_types={'MESH'},apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',axis_forward='-Y',axis_up='Z',mesh_smooth_type='FACE',use_triangles=True,bake_anim=False,path_mode='RELATIVE')
 o.select_set(False);o.asset_mark()
b.data.libraries.write('/tmp/a13/Library.blend',{O["SM_KOD_A13_"+k+"_v01"] for k in groups},compress=True)
b.ops.wm.read_factory_settings(use_empty=True)
for a in catalog:
 b.ops.import_scene.fbx(filepath=str(R/'FBX'/(a[0]+'.fbx')),use_anim=False)
 o,=b.context.selected_objects;o.data.calc_loop_triangles()
 err=max(abs(t*100-v) for t,v in zip(o.dimensions,a[1:4]))
 a.extend([round(err,6),err<.002 and len(o.data.uv_layers)>0 and len(o.data.materials)==a[5] and len(o.data.loop_triangles)==a[4] and o.location.length<.00001])
 b.data.objects.remove(o,do_unlink=True)
for n,h,rows in [('Catalog','Asset X_cm Y_cm Z_cm Tris Slots Materials Sources Error_cm Pass',catalog),('Assembly','Asset Instance X_cm Y_cm Z_cm Yaw',assembly)]:
 with open(R/'Checks'/(n+'.csv'),'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h.split());w.writerows(rows)
print('PASS',sum(r[-1] for r in catalog),len(catalog))
