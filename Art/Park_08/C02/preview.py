"""Render store-only cameras. Requires OIDN_BIN when oidnDenoise 2.3.3 is not in PATH."""
from pathlib import Path
import bpy as b,numpy as np,subprocess,os,shutil,tempfile,sys
R=Path(__file__).resolve().parent
bin=os.environ.get('OIDN_BIN') or shutil.which('oidnDenoise')
if not bin:raise RuntimeError('Set OIDN_BIN')
s=b.context.scene;s.use_nodes=True
s.view_layers[0].cycles.denoising_store_passes=True
tree=s.node_tree;rl=tree.nodes.get('Render Layers')
s.render.use_persistent_data=True
s.cycles.samples=int(os.environ.get('P08_SAMPLES',6));s.render.resolution_percentage=int(os.environ.get('P08_PERCENT',100))
dest=Path(os.environ.get('P08_OUT',R))
shots=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['C02_Front','C02_Inside']
with tempfile.TemporaryDirectory() as tmp:
 d=Path(tmp)
 for tag,channel in [('hdr','Image'),('alb','Denoising Albedo'),('nrm','Denoising Normal')]:
  node=tree.nodes.new('CompositorNodeOutputFile')
  node.base_path=tmp;node.format.file_format='OPEN_EXR';node.format.color_depth='16';node.format.color_mode='RGB';node.file_slots[0].path=tag+'####'
  tree.links.new(rl.outputs[channel],node.inputs[0])
 for shot in shots:
  s.camera=s.objects[shot]
  b.ops.render.render()
  args=[str(bin),'--threads','1']
  for tag in ('hdr','alb','nrm'):
   im=b.data.images.load(str(d/(tag+'0001.exr')))
   w,h=im.size;pix=np.empty(w*h*4,dtype='f');im.pixels.foreach_get(pix)
   p=pix.reshape(h,w,4)[:,:,:3]
   if tag=='nrm':p[:]=np.clip(p,-1,1)
   f=d/(tag+'.pfm')
   f.write_bytes(f'PF\n{w} {h}\n-1.0\n'.encode()+p.tobytes())
   b.data.images.remove(im);args.extend(['--'+tag,str(f)])
  result=d/'out.pfm'
  subprocess.run(args+['-o',str(result)],check=True)
  out=b.data.images.new('Denoised',width=w,height=h,float_buffer=True,alpha=True)
  p[:]=np.fromfile(result,dtype='f',offset=result.stat().st_size-h*w*12).reshape(h,w,3)
  pix.reshape(h,w,4)[:,:,3]=1
  out.pixels.foreach_set(pix);out.save_render(str(dest/(shot+'.png')),scene=s)
  b.data.images.remove(out)
