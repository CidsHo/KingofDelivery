import bpy as b,sys,os,math,csv
from mathutils import Vector
path=os.path.abspath(sys.argv[sys.argv.index('--')+1])
with b.data.libraries.load(path,link=False) as (src,dst):
 dst.objects=list(src.objects)
assets={o.name:o for o in dst.objects}
col=b.data.collections.new('08 C Delivery 036');b.context.scene.collection.children.link(col)
for row in csv.DictReader(open('B_SH003_v01_CheckC.csv')):
 o=assets['SM_KOD_CDL_'+row['C_v01']+'_v01']
 if o.users_collection:o=o.copy()
 col.objects.link(o);o.hide_render=False;o.hide_viewport=False;o.hide_set(False)
 o.location=Vector([float(row[k+'_cm']) for k in 'XYZ'])*.01;o.rotation_euler.z=math.radians(float(row['Z_deg']))
 b.context.view_layer.update()
 pts=[o.matrix_world@v.co*100 for v in o.data.vertices]
 print(o.name,[(min(a),max(a)) for a in zip(*pts)])
 assert all(min(t)>=lo-.001 and max(t)<=hi+.001 for t,lo,hi in zip(zip(*pts),(220,379,98),(280,429,143)))
b.context.scene.camera=b.data.objects['Eye | 2']
b.context.preferences.filepaths.save_version=0
for im in b.data.images:
 if im.name.startswith("T_CDL_") and im.packed_file:
  im.filepath="//Textures/"+im.name
  open(b.path.abspath(im.filepath),"wb").write(im.packed_file.data)
  im.unpack(method="REMOVE")
  im.filepath="//Textures/"+im.name
  assert os.path.isfile(b.path.abspath(im.filepath))
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('B_SH003_v01_CD.blend'))
