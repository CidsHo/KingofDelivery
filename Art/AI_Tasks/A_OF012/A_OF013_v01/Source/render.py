import bpy as b,sys,os
S=b.context.scene;O=b.data.objects
S.render.resolution_percentage=int(os.getenv('SIZE',80));S.cycles.samples=int(os.getenv('SPP',6));S.render.use_persistent_data=True
for shot in sys.argv[sys.argv.index('--')+1:]:
 cam,mode=shot.split('_')
 for o,key,q in [(O['CTRL Public'],'Night',float(mode=='Night')),(O['P13 lift Street'],'Open',float(mode!='Closed'))]+[(O['CTRL '+k],'Open',{'Closed':0.,'Half':.5}.get(mode,1.)) for k in ['West','Centre','East']]:
  o[key]=q;o.update_tag()
 b.context.view_layer.update();S.camera=O['Seat.002' if cam=='Seat' else cam];S.render.filepath=os.getenv('OUT','/tmp/a13/')+shot+'.png'
 if cam=="Seat":
  from mathutils import Vector
  c=S.camera;c.location=(11.18,9.23,1.53);c.rotation_euler=(Vector((12.0,11.63,.60))-c.location).to_track_quat("-Z","Y").to_euler();c.data.lens=26
 b.ops.render.render(write_still=True)
