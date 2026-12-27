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
  c=s.objects.get('C01 | Controls')
  if c:
   c['Closed']=float('Closed' in k);c['GlassSet']=float('Original' not in k);c.update_tag()
   s.camera=s.objects['Bay detail' if 'Bay' in k else 'Inside' if 'Inside' in k else 'Ceramics' if 'Ceramics' in k else 'Study' if 'Study' in k else 'Front']
  elif 'S03 | Controls' in s.objects:
   r=s.objects['S03 | Controls'];q=s.objects['CTRL Orders'];q['Order']=36 if '036' in k else 37
   r['Text']=r['Data']=float('Blank' not in k);r.update_tag();q.update_tag()
   s.camera=s.objects['Work' if 'Work' in k else 'Shelf' if 'Shelf' in k else 'Joint' if 'Joint' in k else 'Exit' if 'Exit' in k else 'Eye | 1' if 'Entry' in k else 'BackDoor' if 'BackDoor' in k else 'Eye | 2']
  else:s.camera=s.objects[k]
  b.context.view_layer.update()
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
  im=b.data.images.new('Final',w,h,float_buffer=True);im.pixels.foreach_set(v.ravel());im.save_render(os.getcwd()+'/Preview/B_SH003_v04_'+k+'.png',scene=s);b.data.images.remove(im)
