"""Export modular static fit-check files in glTF 2.0. No saved edits to Blender master geometry or materials."""
import bpy as b,sys,json,csv,struct,hashlib,math
from mathutils import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parent
out=R/'Exchange';out.mkdir(exist_ok=True)
rows=[];maptext=[]
def run(key):
 b.ops.wm.open_mainfile(filepath=str(R/'Blocks'/(key+'.blend')),load_ui=False,use_scripts=False)
 s=b.context.scene
 s.frame_set(615)
 meshes={};signs=[]
 for o in s.objects:
  if o.type=='FONT':
   maptext.append([o.name,o['Key'],o['Lang'],*[round(i*100,3) for i in o.location],*[round(i,7) for i in o.rotation_euler],round(o.data.size*100,5)])
   signs.append(o);continue
  if o.type!='MESH':continue
  category=o.users_collection[0].name[len('P15 '+key+' '):]
  group=category.split()[0]
  group=category.split()
  if key=='Rail':
   if group[0] in ['A','B','C','West','East']:label=group[0]
   else:label={'Concourse':'B1','Island':'B2','Static':'Train'}[group[0]]
   if o.name.endswith('Service soffits'):label='B2'
  elif group[0]=='Bay':label=group[1]+'_'+group[2]
  elif group[0] in ['Deck','Fire']:label=group[0]+group[1]
  elif group[0]=='Street':label='Stair'
  elif group[1]=='Ramp':label='Ramp'+group[2]
  else:label=group[0]+'_'+group[1]
  meshes.setdefault(label,[]).append(o)
 # Approximate flat PBR in the interchange copy only. Do not bake the clock, texture nodes or lettering.
 for m in b.data.materials:
  value=m.diffuse_color[:];rough=m.roughness;metal=m.metallic;alpha=1
  emit=(0.,0.,0.,1.);strength=0.
  if m.use_nodes:
   q=m.node_tree.nodes.get('Principled BSDF')
   if q:
    value=q.inputs['Base Color'].default_value[:]
    metal=q.inputs['Metallic'].default_value;rough=q.inputs['Roughness'].default_value
    emit=q.inputs['Emission Color'].default_value[:];strength=q.inputs['Emission Strength'].default_value
   if any(n.type=='BSDF_TRANSPARENT' for n in m.node_tree.nodes):alpha=.23 if 'Laminated' in m.name else .61
  m.use_nodes=True;nodes=m.node_tree.nodes;nodes.clear()
  q=nodes.new('ShaderNodeBsdfPrincipled')
  for a,d in [('Base Color',value),('Metallic',metal),('Roughness',rough),('Alpha',alpha),('Emission Color',emit),('Emission Strength',strength)]:q.inputs[a].default_value=d
  m.node_tree.links.new(q.outputs[0],nodes.new('ShaderNodeOutputMaterial').inputs[0])
  if alpha<1:m.surface_render_method='BLENDED'
 b.ops.object.select_all(action='DESELECT')
 b.context.view_layer.update()
 for tag,parts in sorted(meshes.items()):
  for o in parts:o.select_set(True)
  file=out/(key+'_'+tag+'.glb')
  pos=[o.matrix_world@V(i) for o in parts for i in o.bound_box]
  limits=[round(fn(p[k] for p in pos),5) for fn in [min,max] for k in range(3)]
  result=b.ops.export_scene.gltf(filepath=str(file),export_format='GLB',use_selection=True,export_cameras=False,export_lights=False,export_apply=True,export_yup=True,export_animations=False,export_extras=False,export_texcoords=False,export_normals=True,export_materials='EXPORT')
  assert 'FINISHED' in result
  bin=file.read_bytes()
  magic,v,count,length,kind=struct.unpack_from('<4sIII4s',bin)
  assert (magic,v,count,kind)==(b'glTF',2,len(bin),b'JSON')
  g=json.loads(bin[20:20+length])
  nn=sum('mesh' in n for n in g['nodes'])
  assert nn==len(parts),(nn,len(parts))
  rows.append([file.name,nn,len(g['meshes']),len(g['materials']),*limits,len(bin),hashlib.sha256(bin).hexdigest()])
  for o in parts:o.select_set(False)
for key in ['Market','Motor','Sky','Rail']:run(key)
for name,header,items in [('Map','File Nodes Meshes Materials Xmin_m Ymin_m Zmin_m Xmax_m Ymax_m Zmax_m Bytes SHA256',rows),('Text','Object Key Language X_cm Y_cm Z_cm RX_rad RY_rad RZ_rad Size_cm',maptext)]:
 with (out/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(items)
print('EXCHANGE',len(rows),len(maptext),flush=True)
