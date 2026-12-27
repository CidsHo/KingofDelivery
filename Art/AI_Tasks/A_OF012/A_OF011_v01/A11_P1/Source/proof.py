from pathlib import Path
import json,csv
from PIL import Image,ImageDraw,ImageFont
from itertools import combinations
R=Path(__file__).resolve().parents[1];B=json.loads((R/'Bindings.json').read_text())
fields=list(csv.DictReader(open(R/'Checks/Proof.csv',encoding='utf-8-sig')))
out=Image.new('RGB',(1980,1570),'#f5f4ee');d=ImageDraw.Draw(out)
def label(x,y,t,n=24):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',n,index=2),fill='#143c39')
label(60,30,'A11    /    门牌与导视校样     12F',40)
label(60,120,'无字底板   N01');label(526,120,'双语   B01');label(997,120,'中文');label(1462,120,'English')
def bounds(f):return tuple(int(float(f[t])) for t in ['Left','Top','Right','Bottom'])
def sign(k,lang):
 imgs=[Image.open(R/'Textures'/fn).convert('RGBA') for fn in B[k]['layers']]
 base=imgs[0]
 for fn,layer in zip(B[k]['layers'][1:],imgs[1:]):
  if lang=='N01' and '_Arrow_' not in fn:continue
  if lang in ('zh-CN','en') and '_Text_' in fn:
   for f in fields:
    if f['Panel']==k and f['Layer']=='Text' and f['Language']!=lang:ImageDraw.Draw(layer).rectangle(bounds(f),fill=(0,0,0,0))
  base.alpha_composite(layer)
 return base.convert('RGB')
for k in B:
 subset=[f for f in fields if f['Panel']==k]
 for a,b in combinations(subset,2):
  l,t,r,h=bounds(a);L,T,U,H=bounds(b)
  assert min(r,U)<=max(l,L) or min(h,H)<=max(t,T),(a,b)
 for f in subset:assert f['Bounds']=='OK'
for j,lang in enumerate(['N01','bi','zh-CN','en']):
 for k,y in [('Fork',182),('Turn',383),('Office',556),('Studio',774),('Meeting',992)]:
  p=sign(k,lang);p.thumbnail((440,200),Image.Resampling.LANCZOS);out.paste(p,(60+466*j,y))
label(60,1232,'房号灰度检查    /    100 px',26)
for j,k in enumerate(['Office','Studio','Meeting']):
 p=sign(k,'bi').convert('L').resize((100,45),Image.Resampling.LANCZOS);out.paste(p,(60+j*150,1310))
label(60,1435,'可变编号来自 Data.json。方向箭头独立于底板和文字。单语列用于检查缺字与占位，保留原有对齐。',23)
label(60,1490,'房号牌 33 × 15 cm     /     分叉 160 × 64 cm     /     东端 100 × 34 cm',22)
for x,k,w,h in [(600,'Level',342,114), (1010,'Bay08',210,103),(1260,'Bay09',210,103),(1510,'Bay10',210,103)]:
 out.paste(sign(k,'bi').resize((w,h),Image.Resampling.LANCZOS),(x,1250))
out.save(R/'Preview/A11_Proof_v01.png')
