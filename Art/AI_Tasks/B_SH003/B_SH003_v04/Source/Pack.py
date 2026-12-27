"""S03 transport packs split by role, with individual FBX files inside."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import csv
src=Path('FBX/B_SH003_v04_S03_Modules.zip')
dst=src.with_name(src.name.replace('Modules','Equipment'))
catalog=Path('S03_Catalog.csv')
rows=list(csv.reader(catalog.open()))
equipment=('Press','Boiler','ServiceKit','Register','Printer','Magazine')
with ZipFile(src) as original,ZipFile(dst,'w',ZIP_DEFLATED,compresslevel=7) as eq,ZipFile(src.with_suffix('.tmp'),'w',ZIP_DEFLATED,compresslevel=7) as other:
 assert set(original.namelist())=={row[-1] for row in rows[1:]}
 for row in rows[1:]:
  target=eq if row[0].split('_')[-1] in equipment else other
  row[-2]=str(dst if target==eq else src)
  target.writestr(row[-1],original.read(row[-1]))
src.with_suffix('.tmp').replace(src)
with catalog.open('w') as f:csv.writer(f).writerows(rows)
