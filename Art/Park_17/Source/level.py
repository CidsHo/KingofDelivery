"""Repair residual transverse roll on migrated inspection tracks in a previously assembled Park."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
assert Path(b.data.filepath).stem=='Park'
data=json.loads((R/'Data/Walks.json').read_text())
for key in data:
 o=s.objects[key];o.rotation_euler.y=0.;o['Walk_m']=0.;o.update_tag()
b.context.view_layer.update()
save('Park.blend')
