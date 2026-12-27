"""Git review copy. Only locally packed bitmaps are resized. Never write over the production source."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
import tempfile,subprocess
assert Path(b.data.filepath).stem=='A'
with tempfile.TemporaryDirectory() as tmp:
 target=Path(tmp)/'small.jpg'
 for i in list(b.data.images):
  if i.library or not i.packed_file or i.source!='FILE' or i.packed_file.size<115000:continue
  old=Path(i.filepath).name
  if not old.lower().endswith(('.jpg','.jpeg')):continue
  subprocess.run(['convert','-','-thumbnail','448x448>','-sampling-factor','4:4:4','-quality','89',str(target)],input=i.packed_file.data,check=True)
  new=b.data.images.load(str(target),check_existing=False);new.colorspace_settings.name=i.colorspace_settings.name
  new.pack();new.filepath='//reduced/'+old
  i.user_remap(new);b.data.images.remove(i)
save('A_review.blend','Gallery')
