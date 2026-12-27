"""Place joint backing 3 mm below finished stone along the gate and elevator approach."""
from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
assert Path(b.data.filepath).stem=='Lobby'
if not s.objects.get('P17 • stone joint bed'):
 col=b.data.collections['01 | Floor and inlays']
 m=b.data.materials.new('P17 joint mortar');m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(.067,.057,.047,1)
 p.inputs['Roughness'].default_value=.86
 d=b.data.meshes.new('P17 • joint bed')
 d.from_pydata([(x,y,z) for z in [-.012,-.003] for x,y in [(-14.93,-35.84),(-9.05,-35.84),(-9.05,-20.186),(-14.93,-20.186)]],[],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)])
 o=b.data.objects.new('P17 • stone joint bed',d);col.objects.link(o);d.materials.append(m)
 b.context.view_layer.update()
 save('Lobby.blend')
