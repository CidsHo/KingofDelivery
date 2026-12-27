"""Render optional C04 stills. Supply OIDN_BIN, then -- Inside Wash (or Door)."""
import os,sys,shutil,subprocess,tempfile
from pathlib import Path
import bpy as b, numpy as np
s=b.context.scene
out=Path(os.environ.get('C04_OUT',Path(__file__).resolve().parent))
tool=os.environ.get('OIDN_BIN') or shutil.which('oidnDenoise')
assert tool,'Set OIDN_BIN to the path of oidnDenoise'
s.cycles.samples=int(os.environ.get('C04_SAMPLES',9));s.render.resolution_percentage=int(os.environ.get('C04_PERCENT',100))
s.use_nodes=True;s.view_layers[0].cycles.denoising_store_passes=True
t=s.node_tree
with tempfile.TemporaryDirectory() as scratch:
    def ppm(tag,key):
        exr=b.data.images.load(str(Path(scratch)/(tag+'0001.exr')))
        w,h=exr.size
        data=np.empty(w*h*4,dtype='f');exr.pixels.foreach_get(data);b.data.images.remove(exr)
        pix=data.reshape(h,w,4)[:,:,:3]
        if tag=='nr':np.clip(pix,-1,1,out=pix)
        file=Path(scratch)/(tag+'.pfm')
        file.write_bytes(f'PF\n{w} {h}\n-1.0\n'.encode()+pix.tobytes())
        return [key,file],w,h
    cols=[('rgb','Image','--hdr'),('ab','Denoising Albedo','--alb'),('nr','Denoising Normal','--nrm')]
    for tag,ch,mode in cols:
        f=t.nodes.new('CompositorNodeOutputFile');f.base_path=scratch;f.file_slots[0].path=tag+'####'
        f.format.file_format='OPEN_EXR';f.format.color_depth='16';f.format.color_mode='RGB'
        t.links.new(t.nodes['Render Layers'].outputs[ch],f.inputs[0])
    for name in sys.argv[sys.argv.index('--')+1:]:
        assert name in ['Inside','Door','Wash']
        s.camera=s.objects['C04 '+name]
        b.ops.render.render()
        cmd=[tool,'--threads','1']
        for tag,ch,mode in cols:
            part,w,h=ppm(tag,mode);cmd.extend(part)
        dst=Path(scratch)/'out.pfm'
        subprocess.run(cmd+['-o',dst],check=True)
        raw=np.ones((h,w,4),dtype='f');raw[:,:,:3]=np.frombuffer(dst.read_bytes()[-12*w*h:],dtype='f').reshape(h,w,3)
        im=b.data.images.new('clean',width=w,height=h,float_buffer=True,alpha=True)
        im.pixels.foreach_set(raw.ravel());im.save_render(str(out/(name+'.png')),scene=s);b.data.images.remove(im)
