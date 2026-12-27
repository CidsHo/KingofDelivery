from pathlib import Path
import numpy as np,subprocess as sub,bpy as b,sys
import shutil,tempfile,os
temp=tempfile.TemporaryDirectory(prefix='P06-')
d=Path(temp.name)
root=Path(__file__).resolve().parent/'Views'
bin=os.environ.get('OIDN_BIN') or shutil.which('oidnDenoise')
if not bin:
 raise RuntimeError('Set OIDN_BIN to the absolute path of oidnDenoise (OIDN 2.3.3)')
s=b.context.scene
s.cycles.use_denoising=False;s.cycles.max_bounces=4
s.cycles.diffuse_bounces=2;s.cycles.max_bounces=3
s.render.use_compositing=True;s.use_nodes=True
s.view_layers[0].cycles.denoising_store_passes=True
tree=s.node_tree;rl=tree.nodes.get('Render Layers')
for tag,channel in [('img','Image'),('alb','Denoising Albedo'),('nrm','Denoising Normal')]:
 o=tree.nodes.new('CompositorNodeOutputFile')
 o.base_path=str(d);o.format.file_format='OPEN_EXR';o.format.color_depth='16';o.format.color_mode='RGB';o.file_slots[0].path=tag+'####'
 tree.links.new(rl.outputs[channel],o.inputs[0])
def finish(frame,k):
 cmd=[str(bin),'--threads','2']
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

import json
cfg=json.loads((root.parent/'Profile.json').read_text())
for a in sys.argv[sys.argv.index('--')+1:]:
 shot,state,size,samples=a.split(',')
 k=shot+'_'+state
 f=cfg['samples'].get(state,1290)
 ctrl=s.objects['CTRL A12_1207']
 ctrl['override']=0.0 if state=='Off' else -1.0
 ctrl.update_tag()
 s.frame_set(f);s.camera=s.objects['P06 '+shot];s.render.resolution_percentage=int(size);s.cycles.samples=int(samples)
 s.cycles.seed=41;s.cycles.use_animated_seed=False
 s.render.use_persistent_data=True
 print('CAM',s.camera.name,k,flush=True)
 b.ops.render.render()
 finish(f,k)
temp.cleanup()
