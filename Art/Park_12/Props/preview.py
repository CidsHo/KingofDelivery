"""Run on Props.blend. Set OIDN_BIN to oidnDenoise on PATH."""
import os,sys,shutil,subprocess,tempfile
from pathlib import Path
import bpy as b, numpy as np
from mathutils import Vector as V
s=b.context.scene
out=Path(os.environ.get('PROPS_OUT',Path(__file__).resolve().parent))
tool=os.environ.get('OIDN_BIN') or shutil.which('oidnDenoise')
assert tool,'Set OIDN_BIN to the path of oidnDenoise'
s.cycles.samples=int(os.environ.get('PROPS_SAMPLES',3));s.render.resolution_percentage=int(os.environ.get('PROPS_PERCENT',88))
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
    proof=[('Unloading','209 ',(58.82,49.61,3.316),(55.04,42.96,1.343),43),
           ('Waiting','202 ',(38.615,6.259,1.927),(36.02,11.811,1.039),42)]
    for name,group,a,c,mm in proof:
        for ob in s.objects:
            if ob.type=='MESH':ob.hide_render=not ob.parent['Placement'].startswith(group)
        cam=b.data.cameras.new(name);cam.lens=mm
        o=b.data.objects.new(name,cam);s.collection.objects.link(o)
        o.location=a;o.rotation_euler=(V(c)-V(a)).to_track_quat('-Z','Y').to_euler();s.camera=o
        fill=b.data.lights.new('Stand','AREA');fill.energy=948;fill.shape='DISK';fill.size=5.48
        src=b.data.objects.new(name+' Panel',fill);s.collection.objects.link(src)
        src.location=V(a)+V((1,-.41,3.7));src.rotation_euler=(V(c)-src.location).to_track_quat('-Z','Y').to_euler()
        b.ops.render.render()
        cmd=[tool,'--threads','1']
        for tag,ch,mode in cols:
            part,w,h=ppm(tag,mode);cmd.extend(part)
        dst=Path(scratch)/'out.pfm'
        subprocess.run(cmd+['-o',dst],check=True)
        raw=np.ones((h,w,4),dtype='f');raw[:,:,:3]=np.frombuffer(dst.read_bytes()[-12*w*h:],dtype='f').reshape(h,w,3)
        im=b.data.images.new('clean',width=w,height=h,float_buffer=True,alpha=True)
        im.pixels.foreach_set(raw.ravel());im.save_render(str(out/(name+'.png')),scene=s);b.data.images.remove(im)
        b.data.objects.remove(src,do_unlink=True)
