"""blender -b -t 4 --python-exit-code 1 -P rail.py"""
import bpy as b
from mathutils import Vector
from pathlib import Path
import csv,os
root=Path(__file__).resolve().parent
b.ops.wm.open_mainfile(filepath=str(root/'../../../Park_14/Blocks/Rail.blend'),load_ui=False,use_scripts=False)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=5;s.cycles.max_bounces=3;s.cycles.seed=41
s.cycles.use_denoising=False
s.render.use_compositing=False;s.render.use_persistent_data=True
s.render.resolution_percentage=100;s.render.resolution_x=720;s.render.resolution_y=405
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
cam=b.data.objects.new('D Proof',b.data.cameras.new('D Proof'));s.collection.objects.link(cam)
s.camera=cam
shots=[('A',1290,(-16.6,3.9,1.53),(-10.94,3.9,2.59),26,'full six A'),('In',615,(-18.48,1.04,-4.59),(-18.48,5.34,-3.94),21,'via'),('Out',615,(-18.48,9.64,-4.59),(-18.48,5.34,-3.94),21,'exit'),('Platform',615,(-13.7,5.09,-10.71),(-18,5.09,-9.58),32,'south')]
labels=[o for o in s.objects if o.type=='FONT']
for o in labels:o.animation_data_clear()
def factor(o):
 k=o['Key']
 if k not in ('via','exit','south','north','full','six','A','B','C'):return 1
 if k=='full':return 1.32
 if k in ('six','A','B','C'):return 1.16
 return 1.33 if o['Lang']=='en' else 1.15
with open(root/'Review/RailCameras.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Shot','Minute','Camera_m','Aim_m','Lens_mm','Key'])
 for row in shots:w.writerow(row)
lamp=b.data.lights.new('D • entrance wash','AREA');lamp.shape='RECTANGLE';lamp.size=3;lamp.size_y=.64;lamp.color=(.94,.97,1)
wash=b.data.objects.new('D • entrance wash',lamp);s.collection.objects.link(wash)
wash.location=(-13.6,4.15,4.88);wash.rotation_euler=(Vector((-10.95,3.9,3.2))-wash.location).to_track_quat('-Z','Y').to_euler()
for n,frame,eye,target,lens,keys in shots:
 if os.environ.get("SHOT",n)!=n:continue
 s.world.node_tree.nodes["Background"].inputs["Strength"].default_value=.008 if frame==1290 else .58
 s.cycles.samples=12 if frame==1290 else 5
 s.frame_set(frame);cam.location=eye;cam.rotation_euler=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y').to_euler();cam.data.lens=lens
 for stage in ['Before','After','Off']:
  if os.getenv('PATCH') and stage=='Before':continue
  lamp.energy=165 if n=='A' and stage!='Before' else 0
  for o in labels:
   o.hide_render=stage=='Off'
   o.scale=(factor(o) if stage=='After' else 1,)*3
  s.render.filepath=str(root/f'Review/{n}_{stage}.png')
  b.ops.render.render(write_still=True)
