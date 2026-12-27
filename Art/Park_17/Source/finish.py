"""Align flush floor finishes above the P07 structural plate. Apply once before producing the reduced copy."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
src=Path(b.data.filepath)
assert src.stem in ['A','A_review']
from collections import Counter
log=Counter()
for o in s.objects:
 if o.type!='MESH' or o.name.split('.')[0] not in ('Tile','Carpet tile','Porcelain floor'):continue
 c=o.users_collection[0].name
 if not c.startswith(('01  Shell | 4 x 6 m','P06 1207 | 01','P06 Pantry | 01')):continue
 x,y,z,X,Y,Z=bounds(o)
 if abs(Z-46.8)>.0001:continue
 current=o.matrix_world.copy()
 current.translation.z+=.003
 o.matrix_world=current
 log[c]+=1
# Pair the stools to the east side, leaving the west end of the bar for handoff.
if s.get('P17_windowbar',0)<2:
 for k in ('P06 Pantry | 10 | Second stool','P06 Pantry | BarStool'):
  dx=.493 if 'Second' in k else .117
  for o in b.data.collections[k].objects:
   if o.type=='MESH' and s.get('P17_windowbar')==1:continue
   o.matrix_world=Matrix.Translation((dx,-.024,0))@o.matrix_world
   log[k]+=1
 s['P17_windowbar']=2
print('SLAB',dict(log),flush=True)
if log:
 b.context.view_layer.update()
 save(src.name)
