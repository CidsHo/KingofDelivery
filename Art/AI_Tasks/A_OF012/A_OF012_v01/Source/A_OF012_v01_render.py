import bpy as b,sys
S=b.context.scene
pct,samples,*eyes=sys.argv[sys.argv.index('--')+1:]
S.render.resolution_percentage=int(pct);S.cycles.samples=int(samples)
for i in eyes:
 S.camera=b.data.objects['Eye | '+i]
 S.render.filepath=('//../Previews/A_OF012_v01_Eye' if pct=='100' else '/tmp/test')+i+'.png'
 b.ops.render.render(write_still=True)
