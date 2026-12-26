import bpy as b
from pathlib import Path
R=Path(__file__).resolve().parents[1]
b.ops.file.pack_all()
assert len([i for i in b.data.images if i.packed_file])==27
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF012_v01_Packed.blend'),compress=True,copy=True)
