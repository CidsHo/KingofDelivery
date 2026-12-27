import bpy as b,math,sys,json
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];A=R.parents[2];P=A/'Park_13/Orders'
S=b.context.scene;D=b.data;lod=sys.argv[-1];b.context.preferences.filepaths.save_version=0
for c in list(S.collection.children):
 if c.name.startswith(('P02','GUIDES')):S.collection.children.unlink(c)
src=P/'orders.py';p={'__name__':'orders','__file__':str(src)};exec(compile(src.read_text(),str(src),'exec'),p)
b.context.view_layer.update();shop,original=p['identify'](S)
with D.libraries.load(str(R/'CDL_Assets_v02.blend')) as (src,dst):dst.objects=[n for n in src.objects if '_'+lod+'_' in n]
objects={o.name.split('_')[3]:o for o in dst.objects}
for k,o in original.items():
 if k=='Register':continue
 master=objects[k.replace('2','')];o.data=master.data;o.modifiers.clear()
 if k=='Ticket':
  md=o.modifiers.new('Thermal paper','SOLIDIFY');md.thickness=.00009
for o in objects.values():D.objects.remove(o,do_unlink=True)
def duplicate(ticket):
 o=ticket.copy();o.animation_data_clear();return o
p['alternate_receipt']=duplicate
ctrl=p['apply']();ctrl['Floor09']=0;ctrl.id_properties_ui('Floor09').update(min=0,max=1)
def drive(socket,expr):
 d=socket.driver_add('default_value').driver;d.type='SCRIPTED'
 for n,key,root in [('order','Order',ctrl),('nine','Floor09',ctrl),('copyon','Text',shop),('digits','Data',shop)]:
  v=d.variables.new();v.name=n;v.type='SINGLE_PROP';v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]'
 d.expression=expr
for ma in {m for o in original.values() if o!=original['Register'] for m in o.data.materials}:
 N=ma.node_tree.nodes
 if 'B01_Text_Gate' in N:drive(N['B01_Text_Gate'].inputs[1],'copyon')
 if 'B01_Data_Gate' in N:
  for j,record in enumerate(json.loads((R/'Bindings.json').read_text())):
   order,room=record.split('_');node='B01_Data' if not j else record
   drive(N[node+'_Gate'].inputs[1],f'digits if order=={int(order)} and nine=={int(room.startswith("09"))} else 0.0')
for key,z in [('036',.3875),('037',0)]:
 parent=D.objects['P13 Pickup '+key]
 for j,x in enumerate([0] if key=='036' else [-.105,.105]):
  h=D.objects.new('Grip_CDL_'+key+'_'+str(j+1),None);parent.users_collection[0].objects.link(h);h.parent=parent;h.location=(x,0,z);h.empty_display_type='ARROWS';h.empty_display_size=.025
  h['purpose']='Bag midpoint' if key=='036' else 'Under tray support'
for o in S.objects:
 if 'P13_Role' in o and o['P13_Role'] not in ['Holder','Receipt']:o.name=o.data.name
def cam(n,eye,aim,lens):
 a=D.cameras.new(n);o=D.objects.new(n,a);S.collection.objects.link(o);a.lens=lens;a.clip_start=.01;o.location=eye;o.rotation_euler=(V(aim)-V(eye)).to_track_quat('-Z','Y').to_euler();return o
S.camera=cam('CDL | Pickup + display',(-20.74,-82.68,1.53),(-20.80,-83.932,1.16),29)
cam('CDL | 036 paper',(-20.403,-83.41,1.31),(-20.424,-83.769,1.159),66)
cam('CDL | 037 shoe',(-20.61,-83.51,1.31),(-20.615,-83.862,1.048),72)
cam('CDL | Stance',(-20.38,-83.30,1.53),(-20.47,-83.84,1.127),29)
S.render.engine='CYCLES';S.cycles.samples=6;S.cycles.use_denoising=False;S.cycles.max_bounces=4
S.render.use_compositing=False;S.render.resolution_x=1200;S.render.resolution_y=760;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
S.render.filepath='//Preview/CDL_shop.png'
S['CDL']='CTRL Orders > Order = 36 or 37 | Floor09 = 0 or 1 | S03 Controls > Text, Data, Sun'
D.orphans_purge(do_recursive=True)
if D.use_autopack:b.ops.file.autopack_toggle()
for i in D.images:
 if i.source=='FILE':
  if not i.packed_file:i.pack()
  if (R/'Layers'/i.name).exists():i.filepath='//Layers/'+i.name
  elif i.name.startswith('T_CDL_'):i.filepath='//../C_Delivery_v01/Textures/'+i.name.split('.png')[0]+'.png'
  elif i.name.startswith('B_SH003_v01_'):i.filepath='//../../B_SH003/B_SH003_v01/Textures/'+i.name
  elif i.name.startswith('P13 '):i.filepath='//../../../Park_13/Orders/Orders_037_Data.png'
  elif i.name.startswith(('B01_','N01_')):i.filepath='//../../B_SH003/B_SH003_v02/Layers/'+i.name[4:]+'.png'
  for f in i.packed_files:f.filepath=i.filepath
S.frame_set(600)
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False
b.ops.wm.save_as_mainfile(filepath=str(R/('CDL_S03_'+lod+'_v02.blend')),relative_remap=False)
