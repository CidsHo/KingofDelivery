"""Reuses Park 02 arcade linear EXR / Intel Open Image Denoise workflow."""
from pathlib import Path
import numpy as np,subprocess as sub,bpy as b,sys
import shutil,tempfile,os
temp=tempfile.TemporaryDirectory(prefix='P10_ROW-')
d=Path(temp.name)
root=Path(os.environ.get("P10_ROW_OUT",Path(b.data.filepath).parent))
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
s.render.resolution_percentage=int(os.environ.get('P10_ROW_PERCENT',76))
s.cycles.samples=int(os.environ.get('P10_ROW_SAMPLES',3))


import json
shots=json.loads((Path(__file__).parent/'Shots.json').read_text())
for kind,active in shots.items():
 if '--' in sys.argv and kind not in sys.argv[sys.argv.index('--')+1:]:continue
 s.camera=s.objects[active]
 if kind in ('coffee','flora'):
  # A shallow store's first row is beside the player. Look across its front displays.
  from mathutils import Vector
  s.camera.location=(-1.036,.803,1.53)
  s.camera.rotation_euler=(Vector((2.706,5.173,1.153))-s.camera.location).to_track_quat('-Z','Y').to_euler()
 for c in s.collection.children:
  if c.name.startswith('Row | R'):
   tag=c.name[6:9]
   if len(tag)==3 and tag[1:].isdigit():c.hide_render=tag!=active.split(' ')[1]
 b.context.view_layer.update()
 print('REVIEW',kind,active,flush=True)
 b.ops.render.render()
 finish(s.frame_current,kind)
temp.cleanup()
