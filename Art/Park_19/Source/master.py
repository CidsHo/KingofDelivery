import bpy as b,os,sys,json,math
from pathlib import Path
R=Path(__file__).resolve().parents[1]
s=b.context.scene;full=Path(b.data.filepath).stem=='Park'
b.context.preferences.filepaths.save_version=0
def link(path,k):
 with b.data.libraries.load(str(path),link=True,relative=False)as(a,d):
  assert k in a.collections,(path,k);d.collections=[k]
 s.collection.children.link(d.collections[0])
if not full:
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene;s.world=b.data.worlds.new('Day');s.world.use_nodes=True
 s.world.node_tree.nodes['Background'].inputs[0].default_value=(.69,.815,.94,1)
 s.world.node_tree.nodes['Background'].inputs[1].default_value=1.05
 s.view_settings.look='AgX - Medium High Contrast'
 for k in ['A','B1','Rail','Street','Mall']:
  link(R/'Scenes'/(k+'.blend'),'KOD '+('Market' if k=='B1' else k))
else:assert s.name=='P17 Park'
link(R/'Scenes/Details.blend','P19 additions')
exec((R/'Source/routes.py').read_text())
s.name='P19 Park' if full else 'P19 Inspect'
for lib in b.data.libraries:
 if lib.parent:continue
 path=Path(b.path.abspath(lib.filepath)).resolve()
 if path.name in ['B1.blend','Street.blend','A.blend','Rail.blend','Mall.blend']:path=R/'Scenes'/path.name
 assert path.is_file(),path
 lib.filepath='//'+os.path.relpath(path,R/'Scenes')
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes'/('Park.blend' if full else 'Inspect.blend')),relative_remap=False,compress=True)
print('MASTER',s.name,len(s.objects),len(result),result['P15 Walk Metro']['metres'][-1])
