"""District layout. Start on P05 Street for the environment. Link prepared, self-contained sublevels."""
from pathlib import Path
from mathutils import Vector as V
import bpy as b,json,sys,csv
R=Path(__file__).resolve().parent
s=b.context.scene
assert Path(b.data.filepath).stem=='P05_Street'
b.context.preferences.filepaths.save_version=0
for c in list(s.collection.children):
 if c.name.startswith('P05 | 00'):continue
 for o in list(c.all_objects):
  if o.type=='LIGHT' and o.data.type=='SUN':s.collection.objects.link(o)
 s.collection.children.unlink(c)
s.camera=None
b.data.orphans_purge(do_recursive=True)
assert len([o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN'])==1
s.render.resolution_x=1280;s.render.resolution_y=768;s.render.resolution_percentage=80
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.frame_set(660)
tags=list(json.loads((R/'Sources.json').read_text()))
s.frame_start=0;s.frame_end=1440
s['KOD']='P13 / district'
street='--outside' in sys.argv
s.name='KOD District' if not street else 'KOD Street'
if street:tags=[i for i in tags if i not in ('A','Mall')]
def holder(name):
 c=b.data.collections.new(name);s.collection.children.link(c);return c
for tag in tags:
 print('LOAD',tag,flush=True)
 path=R/'Blocks'/(tag+'.blend')
 with b.data.libraries.load(str(path),link=True,relative=True) as (src,dst):dst.collections=['KOD '+tag]
 sub=dst.collections[0];assert sub is not None,tag
 c=holder('Level '+tag)
 # Link the collection directly. Nested instances still evaluate under the scene time.
 c.children.link(sub)
 if tag=='A':c['base']=46.8
 if tag=='Street':print('TRIM',sub.name,flush=True)
if street:
 # Only the outside review uses the closed facade. Never place it inside a tenant view.
 with b.data.libraries.load(str(R/'Blocks/Face.blend'),link=True,relative=True) as (src,dst):dst.collections=['KOD Face']
 holder('Level Face').children.link(dst.collections[0])
shots=[
 ('Cross',(-1.7,-76.56,1.53),(-8,-49,2.46),21,.152),
 ('S03',(-24.094,-75.891,1.53),(-18.118,-80.76,1.659),20,.082),
 ('Court',(-13.56,1.267,1.53),(23.401,17.018,3.217),21,.144),
 ('North',(-15.53,10.683,1.53),(-11.439,-2.399,2.778),20,.115),
 ('West',(-37.15,1.246,1.53),(-63.91,19.343,2.48),20,.163),
 ('Markets',(-56.233,-74.975,1.53),(-72.33,-80.762,1.718),21,.074),
 ('Arcade',(12.625,-76.28,1.53),(21.029,-80.829,1.627),20,.053),
 ('Residential',(-50.401,75.176,1.53),(-60.137,84.522,2.024),20,.196),
 ('Civic',(41.553,-22.695,1.53),(24.152,-13.082,2.586),24,.092),
 ('B',(29.109,6.713,1.53),(28.831,15.75,1.648),19,.093),
 ('C',(-60.421,11.453,1.53),(-61.437,19.967,1.764),19,.086),
 ('Corner',(36.604,-73.497,1.53),(-10.841,-39.16,9.512),22,.197),
 ('Campus',(179,-236,157),(-11,1,11),38,.01),
 ('South',(59,-181,94),(-10,-25,26),38,.012),
 ('Avenue',(-163.1,-136.627,86.64),(-44.939,7.712,7.1),32,.07),
 ('Plan',(-7,0,340),(-7,0,0),31,0)]
camcol=holder('Review')
with (R/'Cameras.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Name X Y Z AimX AimY AimZ Lens Shift'.split())
 for name,p,t,lens,sy in shots:
  d=b.data.cameras.new(name);d.lens=lens;d.clip_start=.03;d.clip_end=1300;d.shift_y=sy
  o=b.data.objects.new('P13 '+name,d);camcol.objects.link(o);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
  w.writerow([name,*p,*t,lens,sy])
  if name=='Plan':d.type='ORTHO';d.ortho_scale=475
exec((R/'extra.py').read_text())
add(s,camcol)
s.camera=s.objects['P13 South']
s.frame_set(660)
s.render.filepath='//District.png'
s.render.use_persistent_data=False
b.context.view_layer.update()
print('Ready',s.name,len(s.objects),[c.name for c in s.collection.children],flush=True)
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/('Street.blend' if street else 'District.blend')),compress=False,relative_remap=True)
