"""Run against B v03 without saving the shop. Reuse the C material and grip setup."""
from pathlib import Path
import bpy as b,sys
source=Path(__file__).resolve().parent
code=(source/'shop.py').read_text()
exec(code[:code.index('for c in list(S.collection.children)')])
shop=D.objects['S03 | Controls'];ctrl=D.objects['CTRL Orders']
original={o['P13_Role']:o for o in S.objects if 'P13_Role' in o and o['P13_Role'] not in ['Holder','Receipt']}
original['Register']=next(o for o in S.objects if o.name.startswith('SM_KOD_B03_Register'))
exec(code[code.index('with D.libraries.load'):code.index('def duplicate')])
receipt=next(o for o in S.objects if o.get('P13_Role')=='Receipt')
receipt.data=original['Ticket'].data
exec(code[code.index("ctrl['Floor09']=0"):code.index('def cam(')])
for part in [receipt,original["Ticket"]]:part.material_slots[0].link="DATA"
S.frame_set(600)
b.context.view_layer.update()
import tempfile
with tempfile.TemporaryDirectory() as tmp:
 path=str(Path(tmp)/'trial.blend')
 b.ops.wm.save_as_mainfile(filepath=path,relative_remap=True)
 b.ops.wm.open_mainfile(filepath=path)
 exec((source/'shopcheck.py').read_text().replace("Path(b.data.filepath).stem","('B03_'+lod)"))
