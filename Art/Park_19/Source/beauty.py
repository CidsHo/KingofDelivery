"""Batch lighting proof. Restrict invisible adjacent blocks in memory, using P19 linked assets."""
import sys,os,json,shutil,tempfile,subprocess as sub,numpy as np,bpy as b
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'Views'
temp=tempfile.TemporaryDirectory();d=Path(temp.name)
bin=os.environ.get('OIDN_DENOISE') or shutil.which('oidnDenoise')
s=b.context.scene
from mathutils import Vector as V
for key,pos,aim,focal in json.loads((root.parent/'Data/Close.json').read_text()):
 o=s.objects.get('P19 '+key)
 if o:
  o.location=pos;o.rotation_euler=(V(aim)-V(pos)).to_track_quat('-Z','Y').to_euler();o.data.lens=focal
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
for key in sys.argv[sys.argv.index('--')+1:]:
 a=key in ('Ground','Gallery','Void','Core')
 m=key in ('Buns','Cold','Reader','Exit','Mart','Cafe','Bank','Joint','Lift','Stair','Train','Spine')
 for col in s.collection.children:
  col.hide_render=col.name not in (['KOD Street','KOD Mall','P19 additions'] if a else ['KOD Market','KOD Rail','P19 additions'] if m else ['KOD A','P19 additions'])
 for col in b.data.collections['P19 additions'].children:
  col.hide_render=col.name.split()[-1] not in (['Atrium'] if a else ['Station','Shops','Platform'] if m else ['A12'])
 s.view_settings.exposure=-.19 if not m else -.34
 s.cycles.samples=int(os.getenv('KOD_SAMPLES', 7 if not m else 5))
 s.camera=s.objects['P19 '+key];s.frame_set(615)
 print('CAMERA',key,flush=True);b.ops.render.render();finish(615,key)
