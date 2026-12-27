import bpy as b
from mathutils import Vector
s=b.context.scene
for name,x,y,tx,ty,tz,lens in [('Arrive',5.54,17.38,5.95,12,1.18,19),('Exit',7,13.65,7,6.5,1,23)]:
 cam=b.data.cameras.new(name);cam.lens=lens;o=b.data.objects.new(name,cam);s.collection.objects.link(o);o.location=(x,y,1.53);o.rotation_euler=(Vector((tx,ty,tz))-o.location).to_track_quat('-Z','Y').to_euler()
