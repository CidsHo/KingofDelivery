from pathlib import Path
R=Path(__file__).resolve().parents[1]
exec((R/'Source/common.py').read_text())
s.name='P17 | A lobby'
root=b.data.collections.new('P17 Lobby');s.collection.children.link(root)
anchor=empty('OF_013 • park origin',root)
exclude=('06 Street seam','05 Daylight','91 | Photo','07 Detail views')
for c in list(s.collection.children):
 if c==root:continue
 if not any(k in c.name for k in exclude):root.children.link(c)
 s.collection.children.unlink(c)
s.camera=None
for o in list(s.collection.objects):s.collection.objects.unlink(o)
for o in list(root.all_objects):
 if o.type=='CAMERA' or o.type=='LIGHT' and o.data.type=='SUN':b.data.objects.remove(o,do_unlink=True)
 elif o!=anchor and not o.parent:o.parent=anchor
anchor.location=(-19,-36,0)
s.frame_start=0;s.frame_end=1440
pub=b.data.objects['CTRL Public'];pub['Power']=1.
for frame,power in [(0,1.),(340,1.),(435,0.),(1005,0.),(1107,1.),(1440,1.)]:
 pub['Night']=power;pub.keyframe_insert(data_path='["Night"]',frame=frame)
for k in ['CTRL West','CTRL East','CTRL Centre','P13 lift Street']:
 b.data.objects[k]['Open']=1.;b.data.objects[k].update_tag()
s.frame_set(615);b.data.orphans_purge(do_recursive=True)
b.context.view_layer.update()
assert round(b.data.objects['P13 lift Street'].matrix_world.translation.x,2)==-13.46
s.view_settings.exposure=-.06
s.world.use_nodes=True
node=s.world.node_tree.nodes.get('Background');node.inputs['Color'].default_value=(.59,.777,1,1)
d=node.inputs['Strength'].driver_add('default_value').driver;v=d.variables.new();v.name='night';v.targets[0].id=pub;v.targets[0].data_path='["Night"]';d.expression='.45-.412*night'
zone='G';level=0
fit=group('P17 G Fit');fit.hide_render=True
load(C/'ShopKit.blend',['Fit_Walk','Fit_Bag',bag])
walker(-12.17,-29.71,1.75,pi,True);walker(-10.407,-28.365,1.62,0);walker(-13.501,-21.893,1.87,pi)
for shot in ('Gates','GatesFit'):camera(shot,(-12.227,-33.748,1.53),(-11.804,-26.02,1.435),24,.063)
camera('GateReader',(-12.386,-29.55,1.53),(-12.968,-28.355,1.086),43)
camera('Reception',(-10.27,-34.48,1.53),(-15.215,-28.483,1.564),24,.042)
camera('Bank',(-11.124,-26.166,1.53),(-12.72,-20.194,1.34),24,.056)
camera('Through',(-13.464,-18.643,1.53),(-12.456,-25.28,1.327),24,.013)
camera('GatesClosed',(-12.227,-33.748,1.53),(-11.804,-26.02,1.435),24,.063)
for i in b.data.images:
 if i.source=='FILE' and not i.packed_file:i.pack()
for f in b.data.fonts:
 if f.filepath and not f.filepath.startswith('<') and not f.packed_file:f.pack()
print('Lobby',len(s.objects),len(root.all_objects),[o.name for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN'],flush=True)
save('Lobby.blend','Gates')
