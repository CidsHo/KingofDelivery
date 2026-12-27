"""Blender 4.3.2. Start on the packed P06 floor. Each add-on is applied once."""
from pathlib import Path
import bpy as b,sys,csv,math,json,random,os
from math import sin,cos,pi,radians as rad
from mathutils import Vector as V,Matrix as M
R=Path(__file__).resolve().parent
s=b.context.scene
assert s.get('P06_flush') and not s.get('P07')
b.context.preferences.filepaths.save_version=0
s['P07']='Tower A · 12F · east + north + shared workplaces'
s.frame_set(660);s.name='A12 | P07'
s.render.filepath='//P07.png'
def file(f,own=False):
 p=R/f;scope={'__file__':str(p),'__name__':'__main__'} if own else globals()
 print('START',f,flush=True)
 exec(compile(p.read_text(),str(p),'exec'),scope)
 print('FINISHED',f,flush=True)
if '--final' in sys.argv:
 for f in ('East/east.py','Pantry/pantry.py','Delivery/delivery.py'):file(f,True)
file('Core/toolkit.py')
file('Core/private.py')
file('Core/existing.py')
file('Core/plan.py')
file('Core/workspace.py')
file('Core/support.py')
flush()
file('Core/cameras.py')
s.frame_set(660)
b.context.view_layer.update()
b.data.orphans_purge(do_recursive=True)
assert all(i.packed_file for i in b.data.images if i.source=='FILE')
print('BUILT',len(s.objects),len(b.data.images),len(b.data.meshes),flush=True)
dest=R/'Scenes/P07_A12.blend' if '--final' in sys.argv else R/'Scenes/P07_Core.blend'
if '--temporary' in sys.argv:dest=Path('/workspace/scratch/p07/core.blend')
b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
