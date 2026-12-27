"""P09 indoor mall. Work from P05 Street to inherit its world, exposure and daylight controls."""
from pathlib import Path
import bpy as b,json,sys,math,random,csv,tempfile,shutil,subprocess
from mathutils import Vector as V
from math import sin,cos,pi,radians as rad
R=Path(__file__).resolve().parent
s=b.context.scene; assert Path(b.data.filepath).name=='P05_Street.blend'
b.context.preferences.filepaths.save_version=0
for c in list(s.collection.children):
 if c.name.startswith('P05 | 00'):continue
 for o in list(c.all_objects):
  if o.type=='LIGHT' and o.data.type=='SUN':s.collection.objects.link(o)
 s.collection.children.unlink(c)
b.data.orphans_purge(do_recursive=True)
def run(src):
 p=R/src;exec(compile(p.read_text(),str(p),'exec'),globals())
run('Core/kit.py')
run('Core/public.py')
run('Core/stores.py')
run('Core/deck.py')
for level in range(2,6):
 Z=6+4.8*(level-2)
 deck(level)
 flush()
s.name='A | 02-05 | P09';s['P09']='Mall | 4 upper decks'
s.frame_set(660)
s.render.resolution_x=1280;s.render.resolution_y=768;s.render.resolution_percentage=80
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.camera=s.objects['P09 L2_Main']
for tag,dct in [('Routes',paths),('Inventory',inventory)]:
 (R/(tag+'.json')).write_text(json.dumps(dct,indent=1,ensure_ascii=False)+'\n')
with (R/'Cameras.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Name X Y Z AimX AimY AimZ Lens Shift'.split());w.writerows(cameras)
b.context.view_layer.update()
b.data.orphans_purge(do_recursive=True)
b.ops.file.pack_all()
print('P09',len(s.objects),flush=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/P09_Mall.blend'),compress=True)
