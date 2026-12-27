"""Consistency check for the published comparison and modelling data."""
from pathlib import Path
import re,json,csv,math,collections,xml.etree.ElementTree as E
from PIL import Image
from review import catalog
R=Path(__file__).resolve().parents[1]
def read(n):return json.loads((R/(n+'.json')).read_text())
for name in ['README.md','Build.md','Credits.md','Kit.md']:
 for href in re.findall(r'\]\(([^)]+)\)',(R/name).read_text()):
  if not href.startswith('https://'):assert (R/href).is_file(),(name,href)
E.parse(R/'Plan.svg')
placed=list(csv.DictReader((R/'Data/Placed.csv').open()))
counts=read('Data/Counts')
assert collections.Counter(i['Mesh']for i in placed)==counts['references']
assert collections.Counter(i['Group']for i in placed)==counts['groups']
assert len(placed)==len(set(r['Object']for r in placed))==3445
index=list(csv.DictReader((R/'Parts/Index.csv').open(encoding='utf-8-sig')))
assert {r['Name'][7:]:int(r['Instances'])for r in index}==counts['references']
assert len(index)==87
for row in counts['graphicPlanes']:assert (R/'Graphics'/(row[0]+'.png')).is_file()
for folder in ['Graphics','Views']:
 for img in (R/folder).glob('*.png'):
  with Image.open(img)as im:im.verify()
tracks=read('Data/Tracks');walks=read('Data/Walks');clear=read('Checks/Sweep')
assert len(tracks)==len(clear['routes'])==69
for key,info in tracks.items():
 n=key.removeprefix('P22 Walk ');i=info['metres'].index(info['door']);p=info['path']
 assert p[i]==[-25,-37,0] and info['metres']==sorted(set(info['metres']))
 path=[q[:2]for q in p[:i+1]]
 assert path==(walks['prior']['path'] if n=='S03 counter'else walks['routes'][n]['path']+[[-25,-37]])
 assert clear['routes'][n]['margin_m']>=0
 assert clear['routes'][n]['at_m']<=info['door']+.001
assert len({tuple(t['path'][-1]) for t in tracks.values()})==1
driver=read('Checks/Drivers')
assert driver['checks']==276 and not any(driver[k]for k in ('misses','invalid','externalImages','missingObjects','wrongLinks'))
cams=read('Data/Cameras');old=read('../Park_22/Data/Cameras')
photos={p.stem for p in (R/'Views').glob('*.png')};shown={v[0]for v in catalog}
assert shown=={n for n in photos if not n.endswith('_N')}
assert {k[:-2]for k in photos if k.endswith('_N')}=={'West','Coffee','North','East'}
pairs=0
for k in shown:
 assert cams[k][0][2]==1.53
 if (R.parent/'Park_22/Views'/(k+'.png')).is_file():
  assert cams[k]==old[k];pairs+=1
assert all(t['photos']==len(shown) and t['pairs']==pairs and t['nights']==len(photos)-len(shown)for t in read('Checks/Review'))
print('Validated',len(shown),'eyes,',pairs,'version pairs,',len(photos)-len(shown),'night views,',len(tracks),'walks,',len(placed),'placements')
