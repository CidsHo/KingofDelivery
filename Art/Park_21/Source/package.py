"""Package all directly and indirectly linked blocks. Run in the Art / project directory."""
import hashlib,json,zipfile,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
archive=Path(sys.argv[1]).resolve()
assert R not in archive.parents
Q=json.loads((R/'Checks/Park.json').read_text())
assert not Q['missing'] and len(Q['libraries'])==18
files={p.resolve()for p in R.rglob('*') if 'Cache' not in p.parts and p.is_file()and p.suffix not in ('.pyc','.tmp','.blend1')and '__pycache__'not in p.parts}
for _,link,status in Q['libraries']:
 f=(R/link).resolve()
 assert status and f.is_file(),f
 files.add(f)
# Standalone reconstruction uses the original upstream P20 blocks and tables.
for filename in ['Scenes/Street.blend','Scenes/Mall.blend','Scenes/Park.blend','Data/Walks.json','Credits.md','Views/Studio.png','Views/Studio_N.png','Views/East.png','Views/East_N.png']:
 files.add(R.parent/'Park_20'/filename)
for sub in ['C03','C04']:files.add(R.parent/'Park_08'/sub/(sub+'.blend'))
for phase in ['Park_19','Park_20']:files.update((R.parent/phase/'Graphics').glob('*.png'))
for doc in ('Progress.md','ProductionStandards.md','District/Work.md'):
 files.add(R.parent/doc)
assert all((R/n).exists() for n in ['Review.html','Plan.svg','README.md','Build.md'])
manifest=[]
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=2) as z:
 for p in sorted(files):
  name='Art/'+p.relative_to(R.parent).as_posix()
  manifest.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+name)
  z.write(p,name,compress_type=zipfile.ZIP_STORED if p.suffix in ('.blend','.mp4','.jpg') else zipfile.ZIP_DEFLATED)
 z.writestr('SHA256SUMS.txt','\n'.join(manifest)+'\n')
with zipfile.ZipFile(archive)as z:
 assert z.testzip() is None
 for row in manifest:
  h,name=row.split('  ',1)
  assert hashlib.sha256(z.read(name)).hexdigest()==h
print('Verified',len(files),'files,',archive.stat().st_size,'bytes')
