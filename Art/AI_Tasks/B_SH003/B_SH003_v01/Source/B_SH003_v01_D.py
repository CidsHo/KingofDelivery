import bpy as b,os
b.context.preferences.filepaths.save_version=0
for key,f in [('Header','Shop_Header'),('Pickup','Pickup')]:
 node=next(n for n in b.data.materials['M_B03_'+key].node_tree.nodes if n.type=='TEX_IMAGE')
 node.image=b.data.images.load('//Textures/T_KOD_DSG_'+f+'_v01.png')
 node.image.colorspace_settings.name='sRGB'
 node.image.pack()
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('B_SH003_v01_D.blend'))
