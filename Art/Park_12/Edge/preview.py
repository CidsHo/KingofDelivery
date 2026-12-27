"""Reuses Park 02 arcade linear EXR / Intel Open Image Denoise workflow."""
from pathlib import Path
import numpy as np,subprocess as sub,bpy as b,sys
import shutil,tempfile,os
temp=tempfile.TemporaryDirectory(prefix='P12_EDGE-')
d=Path(temp.name)
root=Path(os.environ.get("P12_EDGE_OUT",Path(b.data.filepath).parent))
bin=os.environ.get('OIDN_BIN') or shutil.which('oidnDenoise')
if not bin:
 raise RuntimeError('Set OIDN_BIN to the absolute path of oidnDenoise (OIDN 2.3.3)')
s=b.context.scene
s.use_nodes=True
s.view_layers[0].cycles.denoising_store_passes=True
tree=s.node_tree;rl=tree.nodes.get('Render Layers')
for tag,channel in [('img','Image'),('alb','Denoising Albedo'),('nrm','Denoising Normal')]:
 o=tree.nodes.new('CompositorNodeOutputFile')
 o.base_path=str(d);o.format.file_format='OPEN_EXR';o.format.color_depth='16';o.format.color_mode='RGB';o.file_slots[0].path=tag+'####'
 tree.links.new(rl.outputs[channel],o.inputs[0])
def finish(frame,k):
 cmd=[str(bin),'--threads','1']
 for tag,mode in [('img','--hdr'),('alb','--alb'),('nrm','--nrm')]:
  im=b.data.images.load(str(d/(tag+str(frame).zfill(4)+'.exr')))
  w,h=im.size
  pix=np.empty(w*h*4,dtype='f');im.pixels.foreach_get(pix)
  p=pix.reshape(h,w,4)[:,:,:3]
  if tag=='nrm':p[:]=np.clip(p,-1,1)
  file=d/(tag+'.pfm')
  with file.open('wb') as f:f.write(f'PF\n{w} {h}\n-1.0\n'.encode());f.write(p.tobytes())
  b.data.images.remove(im)
  cmd.extend([mode,str(file)])
 dst=d/'out.pfm'
 sub.run(cmd+['-o',str(dst)],check=True)
 out=b.data.images.new('Denoised',width=w,height=h,float_buffer=True,alpha=True)
 p[:]=np.fromfile(dst,dtype='f',offset=dst.stat().st_size-h*w*12).reshape(h,w,3)
 pix.reshape(h,w,4)[:,:,3]=1
 out.pixels.foreach_set(pix)
 out.save_render(str(root/(k+'.png')),scene=s)
 b.data.images.remove(out)

s.render.use_persistent_data=True
s.render.resolution_percentage=int(os.environ.get('P12_EDGE_PERCENT',85))
s.cycles.samples=int(os.environ.get('P12_EDGE_SAMPLES',3))



ctrl=s.objects['CTRL Edge']
for label,key,view,night in [('Home','H01','Inside',0.),('Office','W01','Inside',0.),('Balcony','H03','Facade',0.),('OfficesNight','W02','Facade',1.)]:
 if '--' in sys.argv and label not in sys.argv[sys.argv.index('--')+1:]:continue
 s.camera=s.objects['Edge '+key+' '+view]
 if view=='Facade':s.camera.data.lens=21.7
 for c in s.collection.children:
  if c.name.startswith('Edge | '):
   name=c.name.split(' | ')[1].split(' ')[0]
   if len(name)==3 and name[1:].isdigit() and name[0] in 'HW':c.hide_render=name!=key
 ctrl['Night']=night;ctrl.update_tag()
 b.context.view_layer.update()
 print('PREVIEW',label,flush=True)
 b.ops.render.render()
 finish(s.frame_current,label)
temp.cleanup()
