"""Optional offline lighting study. Open P18.blend first. Set OIDN_DENOISE to the OIDN executable to use it."""
import bpy as b, numpy as np,sys,os,subprocess,shutil,tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'Views'
denoise=os.environ.get('OIDN_DENOISE') or shutil.which('oidnDenoise')
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
for cfg in args or ['A01:0','A12:0','Concourse:0','Concourse:3','A12:3','Concourse:2']:
 key,k=cfg.split(':')
 s=b.data.scenes[key]
 b.context.window.scene=s
 s.frame_set(1+24*int(k))
 dest=out/('Light_'+key+'_'+k+'.png')
 s.render.resolution_x=960
 s.render.resolution_y=540
 s.cycles.samples=8
 s.render.image_settings.file_format='PNG'
 s.render.filepath=str(dest)
 if not denoise:
  b.ops.render.render(write_still=True)
  continue
 with tempfile.TemporaryDirectory() as tmp:
  d=Path(tmp)
  s.render.filepath=str(d/'frame.exr')
  s.render.image_settings.file_format='OPEN_EXR'
  s.render.image_settings.color_depth='32'
  b.ops.render.render(write_still=True)
  src=b.data.images.load(s.render.filepath)
  w,h=src.size[:]
  pix=np.empty(w*h*4,dtype='f')
  src.pixels.foreach_get(pix)
  p=pix.reshape(h,w,4)[:,:,:3]
  with (d/'input.pfm').open('wb') as f:
   f.write(f'PF\n{w} {h}\n-1.0\n'.encode())
   f.write(p.tobytes())
  subprocess.run([denoise,'--hdr',str(d/'input.pfm'),'-o',str(d/'output.pfm'),'--threads','4'],check=True)
  result=b.data.images.new('Denoised',width=w,height=h,float_buffer=True,alpha=True)
  p[:]=np.fromfile(d/'output.pfm',dtype='f',offset=(d/'output.pfm').stat().st_size-h*w*12).reshape(h,w,3)
  pix.reshape(h,w,4)[:,:,3]=1
  result.pixels.foreach_set(pix)
  s.render.image_settings.file_format='PNG'
  s.render.image_settings.color_depth='8'
  result.save_render(str(dest),scene=s)
  b.data.images.remove(src)
  b.data.images.remove(result)
