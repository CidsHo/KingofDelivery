"""Switch only the B1 source collection in a copy of a P15 review or full scene."""
from pathlib import Path
import bpy as b,os
R=Path(__file__).resolve().parent
s=b.context.scene
src=Path(b.data.filepath)
b.context.preferences.filepaths.save_version=0
if src.stem in ('Walk','Junction'):
 assert 'P15 Market Switches' in s.objects
 libs=list(b.data.libraries)
 assert len([l for l in libs if Path(l.filepath).name=='Market.blend'])==1
 for lib in libs:
  if lib.parent:continue
  old=Path(b.path.abspath(lib.filepath)).resolve()
  dst=R/'Scenes/B1.blend' if old.name=='Market.blend' else old
  assert dst.is_file()
  lib.filepath='//'+os.path.relpath(dst,R/'Scenes')
 dst=R/'Scenes'/('Route1206.blend' if src.stem=='Walk' else 'Junction16.blend')
 b.ops.wm.save_as_mainfile(filepath=str(dst),compress=True,relative_remap=False)
else:
 assert not any(lib.is_missing or not lib.filepath.startswith('//') for lib in b.data.libraries)
 assert not any(o.is_missing or (o.data and o.data.is_missing) for o in s.objects)
 assert not any(m.source=='FILE' and not m.packed_file for m in b.data.images)
 assert not any(Path(lib.filepath).name=='Market.blend' for lib in b.data.libraries)
 assert sum(o.name=='P15 Market Switches' for o in s.objects)==1
 assert sum(o.get('part')=='Bay120' for o in s.objects)==14
 routes=[o.name for o in s.objects if 'Walk_m' in o]
 assert routes
 print('APPROACH',src.stem,len(s.objects),routes,flush=True)
 for lib in b.data.libraries:print(lib.name,lib.filepath)
