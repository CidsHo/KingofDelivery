import zipfile
z=zipfile.ZipFile(__import__('pathlib').Path(__file__).resolve().parents[5]/'Park_01/P01_Modules.zip')
from pathlib import Path
import bpy as b
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene
b.context.preferences.filepaths.save_version=0
for n in ['T_Pantry_RME.png','T_Pantry_BaseColor.png']:(R/'Textures'/n).write_bytes(z.read('Pantry/Palette/'+n))
ma=D.materials['OF009 palette'];tree=ma.node_tree;n=tree.nodes;link=tree.links.new
if not n.get('Use UV2'):
 uv=n.new('ShaderNodeUVMap');uv.name='Use UV2';uv.uv_map='Palette';uv.location=(-1050,60)
 tex=next(t for t in n if t.type=='TEX_IMAGE');tex.location=(-800,350);link(uv.outputs[0],tex.inputs[0])
 rme=n.new('ShaderNodeTexImage');rme.location=(-800,0);rme.interpolation='Closest'
 rme.image=D.images.load(str(R/'Textures/T_Pantry_RME.png'));rme.image.colorspace_settings.name='Non-Color';rme.image.pack()
 link(uv.outputs[0],rme.inputs[0]);split=n.new('ShaderNodeSeparateColor');split.location=(-495,0);link(rme.outputs[0],split.inputs[0])
 shader=n['Principled BSDF'];link(split.outputs[0],shader.inputs['Roughness']);link(split.outputs[1],shader.inputs['Metallic']);link(tex.outputs[0],shader.inputs['Emission Color'])
 gain=n.new('ShaderNodeMath');gain.operation='MULTIPLY';gain.inputs[1].default_value=8;gain.location=(-285,-100);link(split.outputs[2],gain.inputs[0]);link(gain.outputs[0],shader.inputs['Emission Strength'])
# Rebind the archive palette at its installed path before packing.
old=D.images['T_Pantry_BaseColor.png']
new=D.images.load(str(R/'Textures/T_Pantry_BaseColor.png'))
old.user_remap(new);D.images.remove(old);new.name='T_Pantry_BaseColor.png';new.pack()
for im in D.images:
 if im.source!='FILE':continue
 fn=im.name
 if fn.startswith('T_A11'):im.filepath='//Textures/'+fn
 elif fn.startswith('T_Pantry'):im.filepath='//Textures/'+fn
 else:im.filepath='//../../A_OF012_v01/Textures/'+fn
 assert im.packed_file,fn
 data=(R/'Textures'/fn).read_bytes() if (R/'Textures'/fn).exists() else bytes(im.packed_file.data)
 im.pack(data=data,data_len=len(data))
 for pf in im.packed_files:pf.filepath=im.filepath
S.name='A11 | P1 • 12F + OF013'
S.render.filepath='//Preview/Test.png'
for name in ['Meeting','Office','Studio']:
 panel=D.objects['B01 '+name]
 panel['Function center (cm)']=145;panel['Status center (cm)']=134
for obj in D.collections['A11 | 08 FBX masters'].objects:
 if 'Panel' in obj.name and len(obj.data.materials)==1:
  obj.data.materials.append(D.materials['P04 green'])
  for p in obj.data.polygons:
   if p.normal.y<-.99:p.material_index=1
b.ops.wm.save_as_mainfile(filepath=str(R/'A_OF011_v01.blend'),relative_remap=False)
