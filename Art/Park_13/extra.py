def add(s,camcol):
 import bpy as b
 from mathutils import Vector as V
 for name,p,t,lens,sy in [
 ('Terrace',(-97,-174,125),(-13,-18,23.6),44,.006),
 ('Vista',(62.0,-177.0,104),(-13,-23,28.5),38,.025),
 ('Store',(-22.69,-74.83,1.53),(-20.024,-80.24,1.975),27,.065),
 ('Tea036',(-20.493,-82.673,1.53),(-20.454,-83.964,1.193),22,0),
 ('Tea037',(-20.493,-82.673,1.53),(-20.454,-83.964,1.193),22,0),
 ('Lift',(-13.386,-23.554,1.53),(-13.507,-18.23,1.444),22,-.028),
 ('Cab',(-13.094,-17.948,1.53),(-13.87,-22.38,1.361),16,-.003),
 ('Gate',(-12.26,-28.599,1.53),(-12.22,-20.313,1.67),23,.067),
 ('Tower',(12.063,-75.548,1.53),(-11.951,-17.471,21.58),22,.21)
 ]:
  if 'P13 '+name in s.objects:continue
  d=b.data.cameras.new(name);d.lens=lens;d.clip_start=.03;d.clip_end=1300;d.shift_y=sy
  o=b.data.objects.new('P13 '+name,d);camcol.objects.link(o);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
