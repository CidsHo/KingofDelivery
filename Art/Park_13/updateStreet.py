"""If the ground team changes the curb cuts, refresh this block without touching P08."""
from pathlib import Path
import bpy as b
R=Path(__file__).resolve().parent
p=R.parent/'Park_12/Ground/Trim.py'
assert Path(b.data.filepath).name=='Street.blend'
b.context.preferences.filepaths.save_version=0
exec(compile(p.read_text(),str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=False)
