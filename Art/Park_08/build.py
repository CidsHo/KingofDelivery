"""Assemble ground floor on top of the street clock file. Blender 4.3.2."""
import bpy as b,math,random,json,csv,sys
from pathlib import Path
from math import sin,cos,pi,radians as rad
from mathutils import Vector as V
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath).name=='P05_Street.blend'
b.context.preferences.filepaths.save_version=0
def run(file):
 p=R/'Core'/file;exec(compile(p.read_bytes(),str(p),'exec'),globals())
run('kit.py')
run('base.py')
run('public.py')
run('court.py')
run('west.py')
run('views.py')
flush()
b.context.view_layer.update()
b.data.orphans_purge(do_recursive=True)
b.ops.file.pack_all()
s['P08']='ML01 / 036';s.frame_set(660)
s.render.resolution_x=1280;s.render.resolution_y=768;s.render.resolution_percentage=85
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
print('FULL GROUND',len(s.objects),flush=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/P08_Street.blend'),compress=True)
