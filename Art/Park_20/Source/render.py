"""Batch lighting proof. Restrict invisible adjacent blocks in memory, using P19 linked assets."""
import sys,os,json,shutil,tempfile,subprocess as sub,numpy as np,bpy as b
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'Views'
temp=tempfile.TemporaryDirectory();d=Path(temp.name)
bin=os.environ.get('OIDN_DENOISE') or shutil.which('oidnDenoise')
s=b.context.scene
s.render.engine="CYCLES"
from mathutils import Vector as V
s.cycles.use_denoising=False;s.cycles.max_bounces=4
s.cycles.diffuse_bounces=2;s.cycles.max_bounces=3
s.render.use_compositing=True;s.use_nodes=True
s.view_layers[0].cycles.denoising_store_passes=True
tree=s.node_tree;tree.nodes.clear();rl=tree.nodes.new('CompositorNodeRLayers');node=tree.nodes.new('CompositorNodeComposite');tree.links.new(rl.outputs['Image'],node.inputs[0])
for tag,channel in [('img','Image'),('alb','Denoising Albedo'),('nrm','Denoising Normal')]:
 o=tree.nodes.new('CompositorNodeOutputFile')
 o.base_path=str(d);o.format.file_format='OPEN_EXR';o.format.color_depth='16';o.format.color_mode='RGB';o.file_slots[0].path=tag+'####'
 tree.links.new(rl.outputs[channel],o.inputs[0])
def finish(frame,k):
 cmd=[str(bin),'--threads','2']
 for tag,mode in [('img','--hdr'),('alb','--alb'),('nrm','--nrm')]:
  exr=d/(tag+str(frame).zfill(4)+'.exr')
  im=b.data.images.load(str(exr))
  w,h=im.size
  pix=np.empty(w*h*4,dtype='f');im.pixels.foreach_get(pix)
  p=pix.reshape(h,w,4)[:,:,:3]
  if tag=='nrm':p[:]=np.clip(p,-1,1)
  file=d/(tag+'.pfm')
  with file.open('wb') as f:f.write(f'PF\n{w} {h}\n-1.0\n'.encode());f.write(p.tobytes())
  b.data.images.remove(im);exr.unlink()
  cmd.extend([mode,str(file)])
 dst=d/'out.pfm'
 sub.run(cmd+['-o',str(dst)],check=True)
 out=b.data.images.new('Denoised',width=w,height=h,float_buffer=True,alpha=True)
 p[:]=np.fromfile(dst,dtype='f',offset=dst.stat().st_size-h*w*12).reshape(h,w,3)
 pix.reshape(h,w,4)[:,:,3]=1
 out.pixels.foreach_set(pix)
 out.save_render(str(root/(k+'.png')),scene=s)
 b.data.images.remove(out)
s.cycles.transparent_max_bounces=8;s.cycles.sample_clamp_indirect=4
s.render.use_persistent_data=True;s.render.engine='CYCLES'
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.resolution_x=960;s.render.resolution_y=540;s.render.resolution_percentage=100
s.render.use_persistent_data=True;s.cycles.max_bounces=4;s.cycles.sample_clamp_indirect=3
s.cycles.samples=int(os.getenv('SPP','6'))
s.render.resolution_percentage=int(os.getenv('SCALE','100'))
for name in sys.argv[sys.argv.index('--')+1:]:
 key=name.split('_')[0];frame=1290 if name.endswith('_N') else 615
 shop=key in ['Store','Bakery','Cold','Bar','Exit','Joint','Bank','Train']
 desk=key in ['East','Desk','Studio','Sky','Close','Proof']
 for col in b.data.collections['P20 additions'].children:
  col.hide_render=col.name.split()[-1] not in (['Shops','Station','Kiosk','Platform'] if shop else ['A12','Studio','City'] if desk else ['Atrium','Arrival','Forecourt','Tower','Context'])
 for col in s.collection.children:
  if col.name=='P20 additions':continue
  col.hide_render=col.name not in (['Level Street','Level Mall','Level Ground','Level Motor','Level Row','Level B','Level C'] if key in ['Portal','Fold','Lobby','Inside'] else ['Level Rail','Level Market'] if shop else ['Level A','Level Ground','Level Edge','Level B','Level C','Level Sky'] if desk else ['Level Street','Level Mall','Level Row','Level Ground','Level Motor','Level Edge','Level Gardens','Level B','Level C','Level Props','Level Old','Level Sky'])
 s.camera=s.objects['P20 '+key]
 s.render.resolution_y=770 if key in ('Street','Fold','Glass','Portal','Corner') else 570
 s.cycles.samples=int(os.getenv('SPP', 5 if key in ['Portal','Fold'] else 4))
 s.render.resolution_percentage=int(os.getenv('SCALE',94 if key in ['Portal','Fold'] else 80))
 s.cycles.max_bounces=3;s.cycles.glossy_bounces=2
 s.frame_set(frame);s.view_settings.exposure=(.12 if not shop else -.36)+(.23 if frame>900 else 0)
 print('CAMERA',name,flush=True);b.ops.render.render();finish(frame,name)
