"""Relink only the changed block files. The 69 walk cameras remain in the master."""
import bpy as b,os,json
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1];s=b.context.scene
b.context.preferences.filepaths.save_version=0
assert s.name=='P22 Park';s.name='P23 Park'
rig=b.data.collections.new('P23 | Eye level');s.collection.children.link(rig)
for k,(p,t,l,h) in json.loads((R/'Data/Cameras.json').read_text()).items():
 c=b.data.cameras.new('P23 '+k);c.lens=l;c.shift_y=h;c.clip_start=.028;c.clip_end=2400;c.display_size=.128
 o=b.data.objects.new(c.name,c);rig.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
s.camera=s.objects['P23 West'];s.frame_set(615)
for lib in b.data.libraries:
 if lib.parent:continue
 p=Path(b.path.abspath(lib.filepath)).resolve()
 if p.stem in ['Ground','Edge','Belt','Row']:p=R/'Scenes'/p.name
 lib.filepath='//'+os.path.relpath(p,R/'Scenes')
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Park.blend'),relative_remap=False,compress=True)
