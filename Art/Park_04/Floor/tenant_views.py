"""Temporary 153 cm eye-level cut-ins within each bay. Run before render.py. No changes saved to the model."""
import bpy
from mathutils import Vector
s=bpy.context.scene
for f,x0 in ((61,-8.9),(91,-5.3)):
 s.frame_set(f)
 ob=s.camera
 ob.location=(x0+.72,-27.70,48.33)
 ob.rotation_euler=(Vector((x0+1.94,-24.44,47.99))-ob.location).to_track_quat('-Z','Y').to_euler()
 ob.data.lens=18
