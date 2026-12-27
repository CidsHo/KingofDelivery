"""Keep the combined bilingual B01 plaque. Mount clear of the jamb with a separate mechanical status strip."""
import bpy as b
from pathlib import Path
s=b.context.scene
assert s['P06_final'] and not s.get('P06_flush')
s['P06_flush']=True
c=next(c for c in b.data.collections if c.name=='P06 13 | Separate lettering')
rm=[o for o in c.objects if o.name.startswith('Meeting small backing') or (o.name.startswith('P06 label dir.meeting') and o.location.y< -30)]
assert len(rm)==2
for o in rm:b.data.objects.remove(o,do_unlink=True)
walls=[o for o in s.objects if o.name.startswith(('Sign plate','Room number')) and '1207' in o.users_collection[0].name and o.location.y<-.08]
assert len(walls)==2
for o in walls:o.location.x-=.180;o.location.y+=.054
def panel(name,x,y,z,w,d,h,key,edge=.001):
 me=b.data.meshes.new(name)
 me.from_pydata([(i*w/2,j*d/2,k*h/2) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 me.materials.append(b.data.materials[key])
 o=b.data.objects.new(name,me);c.objects.link(o);o.location=(-11-x,-31.73+y,46.80+z)
 md=o.modifiers.new('Radius','BEVEL');md.width=edge;md.segments=3
 return o
panel('Slider case',.007,0,1.34,.014,.22,.060,'P06 Basalt',.003)
panel('Free',.015,.049,1.34,.002,.092,.039,'P06 Celadon')
panel('Slider grip',.019,-.048,1.34,.010,.097,.043,'P06 Anodised champagne',.002)
for i in range(3):panel('Knurl',.0246,-.022-i*.006,1.34,.0012,.0025,.025,'P06 Basalt',.00045)
b.context.view_layer.update()
for o in walls:print('FLUSH',o.name,list(o.matrix_world.translation),flush=True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
