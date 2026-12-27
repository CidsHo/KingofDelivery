"""Build an offline player-eye contact sheet from this directory, keeping each camera tied to the floor map."""
from pathlib import Path
import csv,json,base64,sys
root=Path(__file__).resolve().parent
def read(name):return (root/name).read_text(encoding='utf-8')
cameras={r['Shot']:list(map(float,list(r.values())[1:7])) for r in csv.DictReader(read('Cameras.csv').splitlines())}
routes=json.loads(read('Routes.json'))
photos={}
for shot in cameras:
 for state in ['Day','Night'] if shot in ('East','South') else ['Day']:
  key=shot+'_'+state
  img=root/'Views'/(key+'.jpg')
  if not img.exists():img=img.with_suffix('.png')
  mime='jpeg' if img.suffix=='.jpg' else 'png'
  photos[key]='data:image/'+mime+';base64,'+base64.b64encode(img.read_bytes()).decode()
data=dict(photos=photos,cameras=cameras,routes=routes['routes'])
assert len(cameras)==11 and len(photos)==13
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'P06_Review.html'
out.write_text(read('Review.template.html').replace('/*DATA*/',json.dumps(data,ensure_ascii=False)),encoding='utf-8')
print('Saved',out,out.stat().st_size)
