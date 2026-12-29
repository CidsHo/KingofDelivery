"""Rebuild complete or kit-only distribution with an exact file manifest."""
from pathlib import Path
import hashlib,json,zipfile,sys
R=Path(__file__).resolve().parents[1]
archive=Path(sys.argv[1]).resolve()
assert R not in archive.parents
kit='--kit' in sys.argv
def members(dir):
 return {p.resolve()for p in dir.rglob('*') if 'Cache' not in p.parts and p.is_file()and p.suffix not in ('.pyc','.tmp','.blend1')and '__pycache__'not in p.parts}
if kit:
 files=members(R/'Parts')|members(R/'Graphics')
 files.update(R/n for n in ('Data/Trading.csv','Data/Labels.json','Data/Occupancy.json','Data/Trees.json','Data/TreesMid.json','Checks/Components.json','Checks/Schedule.json','Data/Copy.json','Data/RoomLights.csv','Data/ShopEvents.csv','Source/events.py','Source/atlas.py','Source/glass.py','Source/geometry.py','Source/schedule.py','Source/grove.py','Source/signs.py','Views/Trees.png','Kit.md','Credits.md'))
else:
 files=members(R)
 Q=json.loads((R/'Checks/Links.json').read_text())
 assert not Q['missing'] and not Q['images'] and len(Q['libraries'])>=23
 for link,status in Q['libraries']:
  f=(R/link).resolve()
  assert status and f.is_file(),f
  files.add(f)
 for link in json.loads((R/'Checks/Drivers.json').read_text()).get('externalImages',[]):
  f=(R/link).resolve()
  assert f.is_file() and R.parent in f.parents
  files.add(f)
 # Rebuild input blocks are preserved at their own relative locations.
 for prefix,blocks in {'Park_15/Blocks':'B C Gardens Old','Park_20/Scenes':'Details','Park_21/Scenes':'Street','Park_23/Scenes':'Park Belt Edge Ground Row'}.items():
  for key in blocks.split():files.add(R.parent/prefix/(key+'.blend'))
 for n in ('Progress.md','ProductionStandards.md','District/Work.md','Park_20/Credits.md','Park_22/Credits.md','Park_23/Credits.md','Park_23/Data/Assets.json'):files.add(R.parent/n)
 for phase in ['Park_19','Park_20','Park_21','Park_22','Park_23']:files.update((R.parent/phase/'Graphics').glob('*.png'))
 files.update((R.parent/'Park_23/Views').glob('*.png'))
 assert all((R/n).exists()for n in ['Checks/Review.json','Review.html','README.md','Build.md','Hours.jpg','Checks/Hours.json','Parts/Index.csv'])
 assert not json.loads((R/'Checks/Hours.json').read_text())['issues']
entries=[(p,'Art/'+p.relative_to(R.parent).as_posix()) for p in sorted(files)]

if not kit:
 skill=Path('.agents/skills/kod-park-continuation')
 prefix=next(q for q in (R.parent.parent,R.parent) if (q/skill/'SKILL.md').is_file())
 entries.extend((file,file.relative_to(prefix).as_posix()) for file in sorted(members(prefix/skill)))
manifest=[]
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_STORED) as z:
 for p,name in entries:
  manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+name)
  z.write(p,name,compress_type=zipfile.ZIP_STORED if p.suffix in ('.blend','.mp4','.jpg','.png') else zipfile.ZIP_DEFLATED)
 z.writestr('SHA256SUMS.txt','\n'.join(manifest)+'\n')
with zipfile.ZipFile(archive)as z:
 for row in manifest:
  h,name=row.split('  ',1)
  assert hashlib.sha256(z.read(name)).hexdigest()==h
print('Verified',len(entries),'files,',archive.stat().st_size,'bytes')
