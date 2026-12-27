"""Add the two-order counter to the assembled working copy only."""
from pathlib import Path
import bpy as b
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath).stem=='Street' and s.get('P08')
p=R/'Orders/orders.py'
d={'__name__':'module','__file__':str(p)}
exec(compile(p.read_text(),str(p),'exec'),d)
control=d['apply']()
b.context.view_layer.update()
col=b.data.collections['KOD Street']
for k in list(s.collection.children):
 if k!=col:col.children.link(k);s.collection.children.unlink(k)
b.context.preferences.filepaths.save_version=0
b.ops.file.pack_all()
s.frame_set(660)
assert control['Order']==36
assert all(x.packed_file for x in b.data.images if x.source=='FILE')
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=False)
