import subprocess,tempfile,numpy as np
def prepare(scene):
    scene.render.use_compositing=True;scene.use_nodes=True
    scene.view_layers[0].cycles.denoising_store_passes=True
    tree=scene.node_tree;tree.nodes.clear()
    layer=tree.nodes.new('CompositorNodeRLayers')
    out=tree.nodes.new('CompositorNodeComposite')
    tree.links.new(layer.outputs['Image'],out.inputs[0])
    passes={}
    for k,source in [('color','Image'),('albedo','Denoising Albedo'),('normal','Denoising Normal')]:
        node=tree.nodes.new('CompositorNodeOutputFile')
        node.format.file_format='OPEN_EXR';node.format.color_mode='RGB';node.format.color_depth='16'
        node.file_slots[0].path=k+'####';tree.links.new(layer.outputs[source],node.inputs[0]);passes[k]=node
    return passes
def clean(scene,path,passes):
    with tempfile.TemporaryDirectory() as tmp:
        for node in passes.values():node.base_path=tmp
        b.ops.render.render()
        for k in passes:
            im=b.data.images.load(str(Path(tmp)/(k+str(scene.frame_current).zfill(4)+'.exr')))
            w,h=im.size;a=np.empty((h,w,4),dtype='f')
            im.pixels.foreach_get(a.reshape(-1));b.data.images.remove(im)
            if k=='normal':np.clip(a,-1,1,out=a)
            np.save(Path(tmp)/(k+'.npy'),a[:,:,:3].copy())
        subprocess.run(['python3',str(Path(__file__).resolve().parent/'finish.py'),tmp],check=True)
        im=b.data.images.new('Denoised',width=w,height=h,float_buffer=True,alpha=True)
        a[:,:,:3]=np.load(Path(tmp)/'result.npy');a[:,:,3]=1
        im.pixels.foreach_set(a.reshape(-1));im.save_render(str(path),scene=scene);b.data.images.remove(im)
        print('SAVED',path,flush=True)
