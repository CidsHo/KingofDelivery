from pathlib import Path
import numpy as np,subprocess as sub,bpy as b,sys
import shutil,tempfile,os
temp=tempfile.TemporaryDirectory(prefix='P14-')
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


if not s.use_nodes:raise ValueError()
s.cycles.max_bounces=3;s.cycles.diffuse_bounces=2
s.cycles.transparent_max_bounces=9
s.cycles.sample_clamp_indirect=7.5
s.cycles.use_adaptive_sampling=False
for a in sys.argv[sys.argv.index('--')+1:]:
 if a.startswith('--'):continue
 shot,state,size,samples=a.split(',')
 k=shot+'_'+state
 f={'Day':615,'Late':929,'Dusk':1086,'Night':1290}[state]
 if shot=='Terrace':
  f=954
  if not s.objects.get('P13 Terrace'):
   from mathutils import Vector as V
   o=b.data.objects.new('P13 Terrace',b.data.cameras.new('P13 Terrace'))
   s.collection.objects.link(o)
   o.data.lens=44;o.data.shift_y=.006;o.data.clip_end=1300
   o.location=(-97,-174,125);o.rotation_euler=(V((-13,-18,23.6))-o.location).to_track_quat('-Z','Y').to_euler()
 if shot=='Rill':
  from mathutils import Vector as V
  o=b.data.objects.new('P14 Pond study',b.data.cameras.new('P14 Pond study'))
  s.collection.objects.link(o)
  o.data.lens=21.7;o.data.shift_y=.012;o.data.clip_start=.025;o.data.clip_end=1000
  o.location=(23.05,-50.71,1.53);o.rotation_euler=(V((28.137,-39.68,.88))-o.location).to_track_quat('-Z','Y').to_euler()
 if shot=='Stairs':
  from mathutils import Vector as V
  o=b.data.objects.new('P14 Exit study',b.data.cameras.new('P14 Exit study'))
  s.collection.objects.link(o)
  o.data.lens=20.4;o.data.shift_y=.044;o.data.clip_start=.025;o.data.clip_end=1000
  o.location=(-39.04,3.13,-4.59);o.rotation_euler=(V((-49.1,4.1,-1.62))-o.location).to_track_quat('-Z','Y').to_euler()
 if shot=='Plan':
  s.objects['P14 Plan'].data.lens=30.
  s.objects['P14 Plan'].location.y=-4
 if s.frame_current!=f:s.frame_set(f)
 cam='P13 Terrace' if shot=='Terrace' else ('P14 Rail ' if 'P14 Rail '+shot in s.objects else 'P14 ')+shot
 if shot=='Rill':cam='P14 Pond study'
 if shot=='Stairs':cam='P14 Exit study'
 s.camera=s.objects[cam];s.render.resolution_percentage=int(size);s.cycles.samples=int(samples)
 s.cycles.seed=41;s.cycles.use_animated_seed=False
 s.render.use_persistent_data=True
 print('CAM',s.camera.name,k,flush=True)
 if 'FINISHED' not in b.ops.render.render():raise RuntimeError(k)
 finish(f,k)
temp.cleanup()
