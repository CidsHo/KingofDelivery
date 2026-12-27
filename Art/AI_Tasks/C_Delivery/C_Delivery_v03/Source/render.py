import bpy as b,sys,os
from pathlib import Path
S=b.context.scene;D=b.data
S.render.use_persistent_data=True
exec((Path(__file__).resolve().parent/"passes.py").read_text())
passes=prepare(S)
for param in sys.argv[sys.argv.index('--')+1:]:
    key,size,samples=param.split(',')
    for c in S.collection.children:
        if c.name.startswith(('02 |','03 |')):c.hide_render=c.hide_viewport=c.name.startswith('03 |')!=key.startswith('Old')
    pose=next(keydata for keydata in D.shape_keys if 'Grip • gather loops' in keydata.key_blocks)
    pose.key_blocks['Grip • gather loops'].value=float(key=='Grip')
    pose.key_blocks['Rest • lean to left'].value=float(key=='Rest')
    S.camera=D.objects[key.removeprefix('Old')]
    S.render.resolution_percentage=int(size);S.cycles.samples=int(samples)
    S.render.filepath=str(Path(os.environ['OUT'])/('CDL_v03_'+key+'.png'))
    clean(S,S.render.filepath,passes)
