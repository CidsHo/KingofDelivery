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
 files=members(R/'Parts')|members(R/'Graphics')|{R/n for n in ('Data/Type.json','Data/Stops.json','Data/Surfaces.json','Source/typeset.py','Credits.md','Kit.md')}
 files.add(R.parent/'Park_20/Credits.md')
else:
 files=members(R)
 Q=json.loads((R/'Checks/Links.json').read_text())
 assert not Q['missing'] and not Q['images'] and len(Q['libraries'])==19
 for link,status in Q['libraries']:
  f=(R/link).resolve()
  assert status and f.is_file(),f
  files.add(f)
 for link in json.loads((R/'Checks/Drivers.json').read_text()).get('externalImages',[]):
  f=(R/link).resolve()
  assert f.is_file() and R.parent in f.parents
  files.add(f)
 # Standalone reconstruction starts from P21 and the original P15 ground, also include upstream graphics.
 for filename in ['Park_15/Blocks/Ground.blend','Park_21/Scenes/Park.blend','Park_21/Data/Walks.json','Park_20/Credits.md']:
  files.add(R.parent/filename)
 for phase in ['Park_19','Park_20','Park_21']:files.update((R.parent/phase/'Graphics').glob('*.png'))
 for doc in ('Progress.md','ProductionStandards.md','District/Work.md'):files.add(R.parent/doc)
 assert all((R/n).exists() for n in ['Checks/Review.json','Review.html','Plan.svg','README.md','Build.md'])
manifest=[]
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_STORED) as z:
 for p in sorted(files):
  name='Art/'+p.relative_to(R.parent).as_posix()
  manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+name)
  z.write(p,name,compress_type=zipfile.ZIP_STORED if p.suffix in ('.blend','.mp4','.jpg','.png') else zipfile.ZIP_DEFLATED)
 z.writestr('SHA256SUMS.txt','\n'.join(manifest)+'\n')
with zipfile.ZipFile(archive)as z:
 for row in manifest:
  h,name=row.split('  ',1)
  assert hashlib.sha256(z.read(name)).hexdigest()==h
print('Verified',len(files),'files,',archive.stat().st_size,'bytes')
