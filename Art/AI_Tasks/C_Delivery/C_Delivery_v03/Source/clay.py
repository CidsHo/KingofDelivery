"""One neutral material on the moving parts, original camera and environment."""
import bpy as b
from pathlib import Path
S=b.context.scene;D=b.data
clay=D.materials.new('White clay');clay.use_nodes=True
p=clay.node_tree.nodes.get('Principled BSDF');p.inputs[0].default_value=(.545,.545,.545,1);p.inputs['Roughness'].default_value=.61
for c in S.collection.children:
    if c.name.startswith(('02 |','03 |')):
        for o in c.objects:
            if o.type=='MESH':
                for slot in o.material_slots:slot.material=clay
exec((Path(__file__).resolve().parent/'render.py').read_text().replace("'CDL_v03_'","'CDL_v03_Clay'"))
