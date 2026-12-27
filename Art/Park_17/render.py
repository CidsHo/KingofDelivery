from pathlib import Path
import numpy as np,subprocess as sub,bpy as b,sys
import shutil,tempfile,os
temp=tempfile.TemporaryDirectory(prefix='P17-')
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
 for col in b.data.collections:
  if col.name in ['P17 G Fit','P17 A Fit']:col.hide_render=not shot.endswith('Fit')
 if 'CTRL Centre' in s.objects:
  for ctrl in ['CTRL Centre','CTRL East','CTRL West','P13 lift Street']:
   o=s.objects[ctrl];o['Open']=float(not shot.endswith('Closed'));o.update_tag()
 if 'SLIDE  •  0 free   1 busy' in s.objects:
  slide=s.objects['SLIDE  •  0 free   1 busy'];slide['Busy']=float(shot.endswith('Busy'));slide.update_tag()
 if 'CTRL 1206' in s.objects:
  for name in ('CTRL 1206','CTRL 1207'):
   o=s.objects[name];o['Open']=float(not shot.endswith('Closed'));o.update_tag()
  for c in b.data.collections:
   if c.name.startswith(('05   DisplayId','06   zh-CN','07   en','09   Free','09   Busy')):c.hide_render=shot.endswith('Blank')
 k=os.environ.get('SHOT_PREFIX','')+shot+'_'+state
 f={'Day':615,'Late':929,'Dusk':1086,'Night':1290}[state]
 if s.frame_current!=f:s.frame_set(f)
 base=shot.removesuffix('Blank').removesuffix('Closed') if shot not in ('GatesClosed',) else shot
 cam=next(n for n in ['P17 '+base,'P15 '+shot,'P15 Market '+shot,'P15 Motor '+shot,'P15 Sky '+shot,'P14 Rail '+shot] if n in s.objects)
 s.camera=s.objects[cam];s.render.resolution_percentage=int(size);s.cycles.samples=int(samples)
 s.cycles.seed=41;s.cycles.use_animated_seed=False
 s.render.use_persistent_data=True
 print('CAM',s.camera.name,k,flush=True)
 if 'FINISHED' not in b.ops.render.render():raise RuntimeError(k)
 finish(f,k)
temp.cleanup()
