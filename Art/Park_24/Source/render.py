"""Cycles lighting proofs from P24 linked geometry, grouped by the visible sectors."""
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
 out.save_render(str(Path(os.getenv('KOD_OUTPUT',root))/(k+'.png')),scene=s)
 b.data.images.remove(out)
s.cycles.transparent_max_bounces=8;s.cycles.sample_clamp_indirect=4
s.render.use_persistent_data=True;s.render.engine='CYCLES'
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.resolution_x=960;s.render.resolution_y=540;s.render.resolution_percentage=100
s.render.use_persistent_data=True;s.cycles.max_bounces=4;s.cycles.sample_clamp_indirect=3
s.cycles.samples=int(os.getenv('SPP','6'))
s.render.resolution_percentage=int(os.getenv('SCALE','100'))
import json
cfg=json.loads((root.parent/'Data/Cameras.json').read_text())
wide=os.getenv('WIDE','0')=='1'
keep=['Level Street','Level Ground','Level Edge','Level Row','Level Props','Level Old','P21 Office','P22 Neighbourhood','Level B','Level C','Level Gardens']
west=os.getenv('KOD_WEST')=='1'
if west:keep=['Level Ground','Level Props','Level Edge','P22 Neighbourhood']
if wide:keep+=['P21 Retail','Level Street','Level Sky','Level Motor','Level Mall']
for co in s.collection.children:co.hide_render=co.name not in keep
for co in b.data.collections['P21 Office'].children:
 co.hide_render=co.name.split()[-1] not in ['City','Arrival','Forecourt','Tower','Atrium']
# Keep the higher floors in the linked scene, omit small interior clutter in distant buildings.
for co in b.data.collections:
 if co.name.startswith(('B 21 ','C 21 ','B 20 ','C 20 ','Edge | W01 Lobby','Edge | H07 Lobby')):co.hide_render=True
if not wide:
 for co in b.data.collections:
  if co.name.startswith('P14 Gardens 0') and not co.name.endswith('Controls'):co.hide_render=True
s.cycles.max_bounces=3;s.cycles.transparent_max_bounces=6;s.cycles.glossy_bounces=2;s.cycles.diffuse_bounces=1
s.render.resolution_x=1040;s.render.resolution_y=624
s.cycles.samples=int(os.getenv('SPP',5))
s.cycles.max_bounces=4;s.cycles.diffuse_bounces=1;s.cycles.transparent_max_bounces=10
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
assert not [o.name for o in b.data.objects if o.is_missing]
assert sum(o.name.startswith('P24 Clock ') for o in s.objects)==27
# Rooms are visible through glass but do not each need their own direct-light sample.
for m in b.data.materials:
 if m.name.startswith(('24 View ','Edge Occupied','P13 Evening windows','22 Occupied','20 Window')):
  m.cycles.emission_sampling='NONE'
s.cycles.max_bounces=3
s.cycles.glossy_bounces=1
keys=sys.argv[sys.argv.index('--')+1:]
# Eliminate remote sub-centimetre props and ground-level fill lights outside the selected views.
from mathutils import Vector
eyes=[Vector(cfg[n.split('_')[0]][0]) for n in keys]
for o in s.objects:
 if o.type not in ('MESH','LIGHT')or o.hide_render:continue
 if o.type=='LIGHT' and o.data.type=='SUN':continue
 pos=o.matrix_world.translation
 if not (abs(pos.x)+abs(pos.y)>1):continue
 dist=min((p-pos).length for p in eyes)
 if west and o.type=='MESH' and dist>72 and not o.name.startswith(('Neighbour ','P13 Outside','Edge Home','Edge Office')) and not o.animation_data:o.hide_render=True
 if o.type=='LIGHT':
  if dist>43:o.hide_render=True
 elif dist>26 and o.name.startswith(('P23 graphic','Lidded cup','Bottle ','Pinch pouch','periwinkle','weed_plant','Spine ','flower_','food_apple','office_note','grass_medium')):o.hide_render=True

def queue():
 for k in keys:yield k
 # Optional production queue for extra inspection stills.
 f=os.getenv('KOD_SHOTS')
 while f and Path(f).exists():
  names=Path(f).read_text().split()
  Path(f).unlink()
  for k in names:yield k
for name in queue():
 key=name.split('_')[0];frame=int(name.split('_')[1])
 p,t,lens,shift=cfg[key];s.frame_set(frame)
 s.camera=s.objects['P24 '+key]
 if key=='Plan':
  o=s.camera;ca=o.data;ca.type='ORTHO';ca.ortho_scale=464
 s.render.resolution_y=832 if key=='Plan' else (700 if key=='District' else 624)
 s.view_settings.exposure=(.428 if frame<900 else (1.12 if key=='West' else .44))
 print('CAMERA',name,flush=True);b.ops.render.render();finish(frame,name)
