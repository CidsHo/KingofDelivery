"""Relocated A09 world check."""
import bpy as b,sys,json
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
assert all(not o.is_missing for o in s.objects)
assert all(i.packed_file for i in b.data.images if i.source=='FILE')
assert len(b.data.libraries)==10
s.frame_set(660)
assert all(Path(b.path.abspath(lib.filepath)).resolve().parent==Path(b.data.filepath).parent.parent/'Blocks' for lib in b.data.libraries)
assert 'A • 12F • office' in s.objects and 'A • 09F • office' not in s.objects
assert 'A 09F' in s.objects
assert s.objects['P13 Pickup 036']['Order.DestinationRoomId']=='0906'
assert s.objects['P13 Pickup 037']['Order.DestinationRoomId']=='0907'
floor=[it.matrix_world.translation.z for it in b.context.evaluated_depsgraph_get().object_instances if it.object.name=='P13 lift A']
assert len(floor)==1 and abs(floor[0]-36)<.001,floor
src=R.parent/'Park_08/sweep.py';d={'__file__':str(src),'__name__':'qa'}
exec(compile(src.read_text(),str(src),'exec'),d)
cfg=json.loads((R/'Routes.json').read_text())
wanted={}
for key in ['A12-036','A12-037','A12-Tea','A12-Car','A01-Car','ML1-036']:
 v=cfg[key]
 if v['z']==46.8:v['z']=36
 wanted[key.replace('A12-','A09-')]=v
folder=R/'Checks/A09';folder.mkdir(exist_ok=True)
d['check'](wanted,folder)
print('RELATIVE A09',floor,len(s.objects),flush=True)
