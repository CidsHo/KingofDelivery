"""Start with a P14 Inspect/Visit copy. Keep the detailed platform, streets, gardens and lifts plus a light tower envelope."""
from pathlib import Path
import bpy as b,sys
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath)==R/'Inspect/Junction.blend'
if '--build' in sys.argv:
 print('LOTS',[(o.name,o['Lot']) for o in s.objects if o.get('Lot')],flush=True)
 for o in list(s.objects):
  if o.get('Lot')=='A':b.data.objects.remove(o,do_unlink=True)
 c=b.data.collections.new('A shell');s.collection.children.link(c)
 for tag in ['Street','Face']:
  with b.data.libraries.load(str(R/'Blocks'/(tag+'.blend')),link=False,relative=True) as (a,d):
   d.objects=[k for k in a.objects if k.startswith(('A •','02A ·','02B ·','P08 Stone tile','P08 Screed','P08 Roof')) and (tag=='Street' or k.startswith('A •'))]
  for o in d.objects:
   if o.type=='MESH':
    o.parent=None
    c.objects.link(o)
 print('SHELL',len(c.objects),flush=True)
 # Lightweight street enclosure, four open passages. The interiors are in Scenes/Walk.
 def slab(x,y,z,a,h,l):
  b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object;o.name='P15 Proxy';o.dimensions=(a,h,l)
 for x in [-21.5,-1.6]:
  for y in [-27.7,-13.3]:slab(x,y,2.596,13.22,4.381,5.19)
 for x in [-29.16,4.93]:
  for y in [-38.77,-7.738]:slab(x,y,2.561,.827,.794,5.122)
 b.context.preferences.filepaths.save_version=0
 exec(compile((R/'add.py').read_text(),'add.py','exec'))
 for k in s.objects:
  if k.type=='CAMERA' and k.name.startswith('P15 Walk '):s.camera=k
 b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
else:
 import csv
 assert len(b.data.libraries)>=6 and all(q.filepath.startswith('//') and not q.is_missing for q in b.data.libraries)
 assert not any(o.is_missing for o in s.objects)
 assert all(v.packed_file for v in b.data.images if v.source=='FILE')
 assert all(v.packed_file for v in b.data.fonts if not v.filepath.startswith('<') and v.filepath)
 assert sum(o.type=='LIGHT' and o.data.type=='SUN' for o in s.objects)==1
 letters=[o for o in s.objects if o.name.startswith('P15 ') and o.type=='FONT']
 lex={r['Key']:r for r in csv.DictReader((R/'Type/Copy.csv').open())}
 for o in letters:assert o.data.body==lex[o['Key']][o['Lang']],o.name
 ctr=[s.objects['P15 '+q+' Switches'] for q in ['Market','Motor','Sky']]
 with (R/'Checks/Inspect.csv').open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['Minute','MarketNight','MotorNight','SkyNight','Service','Text','Visible'])
  for frame in [0,120,615,1086,1290,1440]:
   s.frame_set(frame)
   for v in [0.,1.]:
    for c in ctr:c['Text']=v;c.update_tag()
    b.context.view_layer.update()
    n=sum(not o.hide_render for o in letters)
    assert n==len(letters)*v,(n,v)
    w.writerow([frame,*[round(c['Night'],4) for c in ctr],round(ctr[0]['Service'],4),int(v),n])
 print('RELOAD',len(letters),'labels',len(s.objects),'objects')
