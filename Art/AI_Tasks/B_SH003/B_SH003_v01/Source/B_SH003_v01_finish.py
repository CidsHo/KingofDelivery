import bpy as b,numpy as np,sys,os,subprocess,tempfile
s=b.context.scene
args=sys.argv[sys.argv.index('--')+1:]
s.render.resolution_percentage=int(args[0]);s.cycles.samples=int(args[1]);s.cycles.use_denoising=False
s.view_layers[0].cycles.denoising_store_passes=True
s.use_nodes=True;t=s.node_tree;t.nodes.clear();rl=t.nodes.new('CompositorNodeRLayers');out=t.nodes.new('CompositorNodeOutputFile')
out.format.file_format='OPEN_EXR';out.format.color_mode='RGB';out.format.color_depth='32'
with tempfile.TemporaryDirectory() as d:
 out.base_path=d
 for i,key in enumerate(['Image','Denoising Albedo','Denoising Normal']):
  if i:out.file_slots.new(key)
  out.file_slots[i].path=str(i)+'_'
  t.links.new(rl.outputs[key],out.inputs[i])
 for k in args[2:]:
  s.camera=b.data.objects[dict(Entry='Eye | 1',Pickup='Eye | 2',Bare='Eye | 2',Joint='Joint',Door='Door')[k]]
  for c in s.objects:
   if c.name.startswith('SM_KOD_B03_') and c.location.z>=.979 and c.location.y<4.4 and c.location.y>=3.7 and c.location.z<1.2:c.hide_render=k=='Bare'
  b.ops.render.render()
  for j in range(3):
   im=b.data.images.load(d+'/'+str(j)+'_%04d.exr'%s.frame_current)
   w,h=im.size;v=np.empty(w*h*4,'f');im.pixels.foreach_get(v)
   with open(d+'/'+str(j)+'.pfm','wb') as f:
    f.write(('PF\n%d %d\n-1.0\n'%(w,h)).encode());v.reshape(h,w,4)[:,:,:3].tofile(f)
   b.data.images.remove(im)
  subprocess.run(['oidnDenoise','-d','cpu','--hdr','0.pfm','--alb','1.pfm','--nrm','2.pfm','-o','final.pfm'],cwd=d,check=True)
  with open(d+'/final.pfm','rb') as f:
   for j in range(3):f.readline()
   v=np.ones((h,w,4),'f');v[:,:,:3]=np.fromfile(f,'f').reshape(h,w,3)
  im=b.data.images.new('Final',w,h,float_buffer=True);im.pixels.foreach_set(v.ravel());im.save_render(os.getcwd()+'/Preview/B_SH003_v01_'+('CD_' if b.data.filepath.endswith('_CD.blend') else 'D_' if b.data.filepath.endswith('_D.blend') else '')+k+'.png',scene=s);b.data.images.remove(im)
