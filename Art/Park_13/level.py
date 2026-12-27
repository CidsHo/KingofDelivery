"""Create a relocated, standalone active-floor copy. Never modify the original libraries.
blender -b -t 2 --factory-startup --disable-autoexec --python-exit-code 1 -P level.py -- 09 /tmp/A09
"""
from pathlib import Path
import bpy as b,json,sys,shutil
from mathutils import Vector as V
R=Path(__file__).resolve().parent
number,folder=sys.argv[sys.argv.index('--')+1:]
assert number.isdigit() and 6<=int(number)<=18 and int(number)!=12,'Use the original District for 12F'
n=int(number);key='%02d'%n
D=Path(b.path.abspath(folder)).resolve()
D.mkdir(parents=True,exist_ok=False)
for sub in ['Blocks','Scenes']:(D/sub).mkdir()
script=R/'Floors/variant.py'
ns={'__name__':'levelconfig','__file__':str(script)}
exec(compile(script.read_text(),str(script),'exec'),ns)
def donor(name):
 b.ops.wm.open_mainfile(filepath=str(R/f'Blocks/{name}.blend'),use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 return b.context.scene
def save(name):
 b.context.view_layer.update()
 b.data.orphans_purge(do_recursive=True)
 assert all(i.packed_file for i in b.data.images if i.source=='FILE')
 b.ops.wm.save_as_mainfile(filepath=str(D/f'Blocks/{name}.blend'),compress=False)
s=donor('Street')
z=round(25.2+(n-6)*3.6,3)
col=b.data.collections['P08 | Proxy | Office']
shell='A • '+key+'F • office'
old=[o for o in col.objects if o.name==shell or (-42.1<o.location.y<-41.99 and z-.001<=o.location.z<z+3.599)]
assert shell in [o.name for o in old] and len(old)>12
print('Clearing',len(old),'exterior pieces',flush=True)
b.data.batch_remove(old)
with b.data.libraries.load(str(R/'Blocks/Face.blend'),link=False) as (src,dst):
 dst.collections=['P08 | Proxy | 12']
reserve=dst.collections[0]
assert reserve and 'A • 12F • office' in reserve.objects
b.data.collections['KOD Street'].children.link(reserve)
# Retarget both static data overlays in the pickup store, retaining their original icon and text layers.
edits=ns['_Edits'](s)
targets=ns['_images'](s,edits,key,R/'Floors',b)
print('Ticket proof',targets,flush=True)
for order,suffix in [('036','06'),('037','07')]:
 assert any(i.endswith(key+suffix) for i in targets.values()),(order,suffix)
 s.objects['P13 Pickup '+order]['Order.DestinationRoomId']=key+suffix
save('Street')
s=donor('A')
report=ns['apply'](n)
print('Floor',report,flush=True)
original=b.data.collections['KOD A'];original.name='Active A '+key
s.collection.children.unlink(original)
container=b.data.collections.new('KOD A');s.collection.children.link(container)
o=b.data.objects.new('A '+key+'F',None);container.objects.link(o)
o.instance_type='COLLECTION';o.instance_collection=original;o.location.z=report['offset_m']
o.empty_display_size=.01
o['Z_m']=z
b.context.view_layer.update()
loc=[it.matrix_world.translation.z for it in b.context.evaluated_depsgraph_get().object_instances if it.object.name=='P13 lift A']
print('Lift',loc,z,flush=True)
assert len(loc)==1 and abs(loc[0]-z)<.001
save('A')
for tag in json.loads((R/'Sources.json').read_text()):
 if tag not in ('A','Street'):
  shutil.copyfile(R/f'Blocks/{tag}.blend',D/f'Blocks/{tag}.blend')
shutil.copyfile(R/'Scenes/District.blend',D/'Scenes/District.blend')
(D/'Configuration.json').write_text(json.dumps(dict(active=report,landing_z=z,pickup=targets),ensure_ascii=False,indent=2)+'\n')
