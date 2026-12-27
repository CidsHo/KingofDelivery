"""Optional text update, outside Blender. Rebuild the OFL display subset with fontTools."""
from fontTools import subset
from fontTools.ttLib import TTFont
from pathlib import Path
import sys
R=Path(__file__).resolve().parent
f=TTFont(sys.argv[1] if len(sys.argv)>1 else '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',fontNumber=2)
inp=(R/'Copy.json').read_text()+'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz '
s=subset.Subsetter()
s.populate(text=inp)
s.subset(f)
for rec in f['name'].names:
 if rec.nameID in [1,3,4,6]:
  rec.string=('KODServiceSC' if rec.nameID==6 else 'KOD Service SC').encode(rec.getEncoding())
f.save(str(R/'Service.otf'))
