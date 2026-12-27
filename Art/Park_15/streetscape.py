import bpy as b,sys
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
s.render.engine='CYCLES';s.view_settings.exposure=.07
for o in s.objects:
 if o.name.startswith('P15 Proxy') or str(o.get('Lot','')).startswith('R') or o.name.startswith('P15 Motor Entry'):o.hide_render=True
for k in ['A shell','Level Rail','Level Sky','Level Market']:s.view_layers[0].layer_collection.children[k].exclude=True
for tag in ['Row','Street','Props']:
 with b.data.libraries.load(str(R/'Blocks'/(tag+'.blend')),link=True,relative=True) as (a,d):d.collections=list(a.collections)
 sub={i for q in d.collections for i in q.children}
 for c in d.collections:
  if c not in sub:s.collection.children.link(c)
s.frame_set(615)
print('Entry objects',len(s.objects),flush=True)
from mathutils import Vector as V
c=s.collection
src=(R/'staging.py').read_text()
exec(src[src.index('def cam('):src.index("cam('Link'")])
cam('Gateway',(-34.08,-62.8,1.53),(-40.406,-50.733,2.087),22,.064)
