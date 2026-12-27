"""P15 libraries, review viewpoints and ground / station connections."""
from pathlib import Path
import bpy as b,sys,math,csv,json
from mathutils import Vector as V
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
s=b.context.scene
assert Path(b.data.filepath).parent in (R/'Scenes',R/'Inspect')
assert not s.objects.get('P15 Market Switches')
for key in ['Market','Motor','Sky']:
 c=b.data.collections.new('Level '+key);s.collection.children.link(c)
 with b.data.libraries.load(str(R/'Blocks'/(key+'.blend')),link=True,relative=True) as (a,d):d.collections=['KOD '+key]
 c.children.link(d.collections[0])
c=b.data.collections.new('P15 Inspection');s.collection.children.link(c)
def cam(key,at,aim,lens=20,shift=0.):
 d=b.data.cameras.new('P15 '+key);d.lens=lens;d.shift_y=shift;d.clip_start=.03;d.clip_end=1200
 o=b.data.objects.new(d.name,d);c.objects.link(o)
 o.location=at;o.rotation_euler=(V(aim)-V(at)).to_track_quat('-Z','Y').to_euler()
 return o
cam('Link',(-18.72,3.744,-4.59),(-18.83,-6.9,-4.309),21,.04)
cam('Fire',(-10.647,-44.72,-4.59),(-17.368,-44.004,-5.436),20,.025)
cam('Street',(-2.301,-5.769,1.53),(6.,-5.23,.732),20,.013)
cam('Door',(5.06,-29.42,48.33),(5.025,-25.61,48.054),21,.028)
cam('Handoff',(3.567,-26.74,48.33),(2.952,-27.69,47.66),20)
cam('Arrival',(-13.432,-21.449,48.33),(-11.34,-28.991,48.238),20,.046)
cam('Across',(-46.768,-65.16,1.53),(-40.346,-50.003,2.764),21,.095)
s.name='P15 '+Path(b.data.filepath).stem
s.camera=s.objects['P15 Link'];s.render.resolution_x=1440;s.render.resolution_y=864
s.frame_set(615)
print('P15',len(b.data.libraries),'libraries',len(s.objects),'objects',flush=True)
from joints import finish
finish(s)
