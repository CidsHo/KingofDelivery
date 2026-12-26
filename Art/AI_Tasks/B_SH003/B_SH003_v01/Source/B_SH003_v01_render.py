import bpy as b,sys,os
s=b.context.scene
s.cycles.use_denoising=False
r=sys.argv[sys.argv.index('--')+1:]
s.render.resolution_percentage=int(r[0]);s.cycles.samples=int(r[1])
for k in r[2:]:
 s.camera=b.data.objects[dict(Entry='Eye | 1',Pickup='Eye | 2',Bare='Eye | 2',Joint='Joint',Door='Door')[k]]
 for c in s.objects:
  if c.name.startswith('SM_KOD_B03_') and c.location.z>=.979 and c.location.y<4.4 and c.location.y>=3.7 and c.location.z<1.2:c.hide_render=k=='Bare'
 s.render.filepath=os.getcwd()+'/Preview/B_SH003_v01_'+k+'.png'
 b.ops.render.render(write_still=True)
