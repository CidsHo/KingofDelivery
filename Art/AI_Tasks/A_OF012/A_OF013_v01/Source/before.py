import bpy as b
from pathlib import Path
s=b.context.scene;s.render.engine='CYCLES';s.render.resolution_percentage=75;s.render.use_persistent_data=True
s.cycles.use_denoising=False;s.cycles.samples=5;s.cycles.max_bounces=5;s.cycles.sample_clamp_indirect=3;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.timeline_markers.clear()
for name in ('Entry','Lift'):
 s.camera=b.data.objects[name];s.render.filepath='/tmp/a13/full/'+name+'_Ref.png';b.ops.render.render(write_still=True)
