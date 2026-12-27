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
 files=members(R/'Parts')|members(R/'Graphics')|{R/n for n in (
  'Data/Copy.json','Data/Type.json','Data/Stops.json','Data/Library.json','Data/Assets.json','Data/Placed.csv','Data/Counts.json','Checks/Shelf.json','Checks/Mid.json','Checks/Budget.json',
  'Source/print.py','Source/shelf.py','Source/Shelf.html.in','Source/studio.py','Source/check_shelf.py','Source/lod.py','Source/check_lod.py',
  'Credits.md','Kit.md','Shelf.html')}
 for n in ['Park_22/Data/Type.json','Park_22/Data/Stops.json','Park_22/Credits.md','Park_20/Credits.md']:
  files.add(R.parent/n)
else:
 files=members(R)
 Q=json.loads((R/'Checks/Links.json').read_text())
 assert not Q['missing'] and not Q['images'] and len(Q['libraries'])==21
 for link,status in Q['libraries']:
  f=(R/link).resolve()
  assert status and f.is_file(),f
  files.add(f)
 for link in json.loads((R/'Checks/Drivers.json').read_text()).get('externalImages',[]):
  f=(R/link).resolve()
  assert f.is_file() and R.parent in f.parents
  files.add(f)
 # Upstream project inputs allow a clean offline rebuild, including the old reference renders.
 for filename in ['Park_22/Scenes/Park.blend','Park_22/Scenes/Belt.blend','Park_22/Scenes/Ground.blend','Park_15/Blocks/Edge.blend','Park_15/Blocks/Row.blend','Park_21/Data/Walks.json','Park_20/Credits.md','Park_22/Credits.md','Park_22/Data/Type.json','Park_22/Data/Stops.json','Park_22/Data/Elements.json','Park_22/Data/Base.json','Park_22/Data/Cameras.json']:
  files.add(R.parent/filename)
 for n in ['Park_22/Materials/surfaces/brick_wall_005_*.jpg','Park_22/Views/*.png']:
  files.update(R.parent.glob(n))
 for phase in ['Park_19','Park_20','Park_21','Park_22']:files.update((R.parent/phase/'Graphics').glob('*.png'))
 for doc in ('Progress.md','ProductionStandards.md','District/Work.md'):files.add(R.parent/doc)
 assert all((R/n).exists() for n in ['Checks/Review.json','Review.html','Plan.svg','README.md','Build.md','Shelf.html','Street.jpg','Checks/Budget.json','Checks/Mid.json','Checks/Shelf.json'])
entries=[(p,'Art/'+p.relative_to(R.parent).as_posix()) for p in sorted(files)]
if not kit and '--with-cache' in sys.argv:
 import os
 cache=Path(os.environ.get('PH_ROOT',R/'Cache'))
 raw={k:f for t in json.loads((R/'Data/Library.json').read_text()).values()for k,f in t['files'].items()}
 for k,f in sorted(raw.items()):
  p=cache/k
  assert hashlib.md5(p.read_bytes()).hexdigest()==f['md5'] and p.stat().st_size==f['size']
  entries.append((p,'Art/Park_23/Cache/'+k))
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
