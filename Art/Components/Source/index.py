"""Look up existing stock before creating a new prop. Rerun with any available Art roots."""
import hashlib,csv,argparse
from pathlib import Path
here=Path(__file__).resolve().parents[1]
def load(path):
 with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def build(extra):
 inputs={}
 for home in [here.parent]+extra:
  for folder in ['AI_Tasks','Park_01','OF_002','Rooms_02','KOD-01_Blockout']:
   for path in sorted((home/folder).rglob('*.fbx')):
    rel=path.relative_to(home).as_posix();sha=hashlib.sha256(path.read_bytes()).hexdigest()
    if rel in inputs and inputs[rel]!=sha:raise RuntimeError('Source versions disagree '+rel)
    inputs[rel]=sha
 linked={r['source']:r['id'] for r in load(here/'Registry.csv')}
 with (here/'Existing.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('name source sha256 master'.split())
  for name,sha in sorted(inputs.items()):w.writerow([Path(name).stem,name,sha,linked.get(name,'')])
 print(len(inputs),'sources',len(set(inputs.values())),'unique files')
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--scan',type=Path,nargs='*',default=None)
 parser.add_argument('search',nargs='?',default='')
 args=parser.parse_args()
 if args.scan is not None:build(args.scan)
 else:
  for fn,cols in [('Registry.csv',['id','version','library']),('Existing.csv',['name','source','master'])]:
   for row in load(here/fn):
    if args.search.lower() in ' '.join(row.get(c,'') for c in cols).lower():print(*[row[c] for c in cols],sep='  ')
