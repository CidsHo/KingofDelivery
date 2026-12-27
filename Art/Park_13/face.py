from pathlib import Path
import bpy as b
s=b.context.scene;R=Path(__file__).resolve().parent
b.context.preferences.filepaths.save_version=0
assert s.get('P08')
ret=b.data.collections.new('KOD Face')
for c in list(s.collection.children):
 if c.name.startswith(('P08 | Proxy | 12','P08 | Proxy | Retail')):ret.children.link(c)
 s.collection.children.unlink(c)
s.collection.children.link(ret)
s.camera=None
b.data.orphans_purge(do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'Blocks/Face.blend'),compress=False)
