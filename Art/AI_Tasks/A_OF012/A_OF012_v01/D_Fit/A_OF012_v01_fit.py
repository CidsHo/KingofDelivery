import bpy as b
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
for name,tex in [('Directory','Floor_12F'),('Room1206','Door_1206')]:
 mat=b.data.materials['M_A12_'+name]
 node=next(n for n in mat.node_tree.nodes if n.type=='TEX_IMAGE')
 node.image=b.data.images.load(str(R/('T_KOD_DSG_'+tex+'_v01.png')))
 node.image.colorspace_settings.name='sRGB'
s.camera=b.data.objects['Eye | 2']
b.ops.file.make_paths_relative()
b.ops.wm.save_as_mainfile(filepath=str(R/'A_OF012_v01_D_Fit.blend'),relative_remap=True)
s.cycles.samples=10
for n in (2,4):
 s.camera=b.data.objects['Eye | '+str(n)]
 s.render.filepath=str(R/('A_OF012_v01_D_Eye%d.png'%n))
 b.ops.render.render(write_still=True)
