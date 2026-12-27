from pathlib import Path
from PIL import Image,ImageChops
import csv,xml.etree.ElementTree as ET
def read(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig')))
layers=read('Assets')
fields={(r['Asset'],r['Layer']):r for r in read('Binding')}
for n in sorted(set(r['Asset'] for r in layers)):
 stack=[r for r in layers if r['Asset']==n]
 root=ET.parse(stack[0]['Source']).getroot()
 assert len(root)==len(stack)
 for mode in ('Blank','Bilingual'):
  im=None
  for node,r in zip(root,stack):
   k=r['Layer'];assert node.get('id')==k
   f=fields.get((n,k))
   assert bool(f)==bool(node.findall('.//{*}text'))
   if f and mode=='Blank':continue
   p=Image.open(r['PNG']);assert p.info['icc_profile'] and p.size==(int(r['W_px']),int(r['H_px']))
   x,y,a,b=p.getbbox()
   if f:
    assert min(x,y,p.width-a,p.height-b)>0
    assert (a-x)*float(r['W_mm'])/p.width<=float(f['MaxWidth_mm']), (n,k)
   if k=='Base':assert p.getextrema()[3]==(255,255);im=p.copy()
   else:assert p.getextrema()[3][0]==0;im.alpha_composite(p)
  assert ImageChops.difference(im.convert('RGB'),Image.open(f'Proof/{n}_{mode}.png')).getbbox() is None
print('OK',len(layers),len(fields))
