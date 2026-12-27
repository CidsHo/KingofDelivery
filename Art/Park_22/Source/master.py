"""Integrate in P21 without overwriting its camera work or depositing a duplicate of its blocks."""
import bpy as b,json,os
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];s=b.context.scene
assert s.name=='P21 Park'
b.context.preferences.filepaths.save_version=0
with b.data.libraries.load(str(R/'Scenes/Belt.blend'),link=True,relative=False)as (lib,d):
 d.collections=['P22 Neighbourhood']
s.collection.children.link(d.collections[0])
office=b.data.collections['P21 Office']
old=b.data.collections['P20 | City']
ct=b.data.collections.new('P22 | City')
office.children.unlink(old);office.children.link(ct)
relocated=[]
for o in old.objects:
 if o.name.startswith('Skyline') and o.location.x<220:
  new=b.data.objects.new('22 East • '+o.name,o.data)
  ct.objects.link(new);new.matrix_world=o.matrix_world
  y=min([(-160,-153),(-103,-101),(-55,-32),(-3,18),(63,93),(119,139)],key=lambda g:abs(g[0]-o.location.y))[1]
  new.location.x=201;new.location.y=y;new.rotation_euler.z=0
  relocated.append(dict(name=o.name,before=list(o.location),after=list(new.location)))
 else:ct.objects.link(o)
assert len(relocated)==6
(R/'Checks/East.json').write_text(json.dumps(relocated,indent=1))
s.name='P22 Park';s.frame_set(615);s.camera=s.objects.get('P22 District') or s.camera
for l in b.data.libraries:
 if l.parent:continue
 path=Path(b.path.abspath(l.filepath)).resolve()
 if path.name=='Ground.blend':path=R/'Scenes/Ground.blend'
 assert path.exists(),path
 l.filepath='//'+os.path.relpath(path,R/'Scenes')
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Park.blend'),relative_remap=False,compress=True)
print('MASTER',len(s.objects),len(b.data.libraries),flush=True)
