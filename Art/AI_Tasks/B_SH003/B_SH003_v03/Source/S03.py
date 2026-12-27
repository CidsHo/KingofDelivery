# P13 implementation adapted to B01 kit PNGs instead of the meeting room library.
"""P13 S03 order selector for an existing B03-v02 installation, world metres.
Invoke apply() once after appending the shop. No automatic save, render, timeline or sun edits.
"""
import bpy as b,json,math
from mathutils import Vector as V,Matrix as M
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'Layers'
BASE=R.parents[1]/'Bilingual_01'
PICKUP=(-20.365,-83.84,.98)
STAND=(-20.38,-83.30,0.)
LABEL=(-20.619,-83.844,.992)
def identify(s):
 c=s.objects.get('S03 | Controls')
 assert c and 'PickupScreen' in c and 'Text' in c and 'Data' in c,'S03 | Controls not present'
 def nearest(prefix,center):
  candidates=[o for o in s.objects if o.parent==c and o.type=='MESH' and o.name.startswith(prefix)]
  p=V(center)
  hits=[o for o in candidates if (o.matrix_world.translation-p).length<.004]
  assert len(hits)==1,(prefix,[o.name for o in hits])
  return hits[0]
 return c,dict(Bag=nearest('SM_KOD_CDL_Bag',(-20.365,-84.04,.98)),
    Ticket=nearest('SM_KOD_CDL_Ticket',(-20.4255,-83.959564,1.103)),
    Tray=nearest('SM_KOD_CDL_Tray',(-20.65,-84,.98)),
    Cup=nearest('SM_KOD_CDL_Cup',(-20.59,-84,.9855)),
    Cup2=nearest('SM_KOD_CDL_Cup',(-20.71,-84,.9855)),
    Register=nearest('SM_KOD_B03_Register',(-21.2,-84,.98)))
def drive(item,prop,target,expression):
 d=item.driver_add(prop).driver;d.type='SCRIPTED'
 v=d.variables.new();v.name='number';v.type='SINGLE_PROP';v.targets[0].id=target;v.targets[0].data_path='["Order"]'
 d.expression=expression
def packed(path):
 im=b.data.images.load(str(path),check_existing=False)
 im.name='P13 '+path.stem;im.pack()
 return im
def attach(obj,parent,mat):
 obj.parent=parent;obj.matrix_parent_inverse=M.Identity(4);obj.matrix_basis=mat
def flag(obj,ctrl,code,role):
 obj['P13_Order']=int(code);obj['P13_Role']=role
 for prop in ('hide_render','hide_viewport'):
  drive(obj,prop,ctrl,'number != '+str(code))
def pick_material(obj,prefix):
 hits=[q.material for q in obj.material_slots if q.material and q.material.name.startswith(prefix)]
 assert len(hits)==1,(obj.name,prefix)
 return hits[0]
def swap_screen(register,ctrl):
 mat=pick_material(register,'M_B03_Orders')
 tree=mat.node_tree;N=tree.nodes;L=tree.links.new
 old=N['B01_Data']
 assert old.image.packed_file and 'Orders_Data' in old.image.name
 alt=N.new('ShaderNodeTexImage');alt.name='P13 Orders 037';alt.label='037 | Order.DisplayId'
 alt.image=packed(R/'Orders_037_Data.png')
 alt.location=old.location+V((0,-392))
 for link in old.inputs['Vector'].links:L(link.from_socket,alt.inputs['Vector'])
 # Switch both colour and alpha before the original S03 data gate. Retain all original LED drivers.
 for channel in ['Color','Alpha']:
  targets=[l.to_socket for l in old.outputs[channel].links]
  assert targets,channel
  sw=N.new('ShaderNodeMixRGB');sw.name='P13 Select '+channel
  sw.label='036 / 037 · '+channel
  sw.location=old.location+V((342,-195 if channel=='Alpha' else -37))
  L(old.outputs[channel],sw.inputs[1]);L(alt.outputs[channel],sw.inputs[2])
  for q in targets:L(sw.outputs[0],q)
  drive(sw.inputs[0],'default_value',ctrl,'1.0 if number==37 else 0.0')
def alternate_receipt(ticket):
 imgs=[packed(R/(k+'.png')) for k in ['Ticket_Alternate_Text','Ticket_Alternate_Data','Ticket_Meeting']]
 mat=ticket.active_material.copy();mat.name='P13 Ticket 037'
 for key,im in zip(['B01_Text','B01_Data','N01_Icon'],imgs):
  assert im and im.packed_file,im
  node=mat.node_tree.nodes[key];node.image=im;node.label=im.name
 o=ticket.copy();o.data=ticket.data.copy();o.active_material=mat;o.animation_data_clear()
 return o
def seat_receipt(alt):
 # Include the original receipt's Solidify stack in its stand contact.
 b.context.view_layer.update()
 q=alt.evaluated_get(b.context.evaluated_depsgraph_get())
 me=q.to_mesh()
 try:low=min((q.matrix_world@v.co).z for v in me.vertices)
 finally:q.to_mesh_clear()
 delta=LABEL[2]+.0000015-low
 alt.location.z+=delta
 print('P13 evaluated ticket seating, mm',round(1000*delta,6),flush=True)
 b.context.view_layer.update()
def apply():
 s=b.context.scene
 if 'CTRL Orders' in s.objects:
  assert s.objects['CTRL Orders'].get('P13_Version')==1
  return s.objects['CTRL Orders']
 b.context.view_layer.update()
 c,k=identify(s)
 catalog=records
 alt=alternate_receipt(k['Ticket'])
 col=b.data.collections.new('P13 | S03 pickup')
 s.collection.children.link(col)
 def add(n,mesh=None):
  o=b.data.objects.new(n,mesh);col.objects.link(o)
  if mesh is None:o.empty_display_size=.043
  return o
 ctrl=add('CTRL Orders')
 ctrl.parent=c;ctrl.matrix_parent_inverse=M.Identity(4)
 ctrl.matrix_basis=c.matrix_world.inverted()@M.Translation(V(PICKUP))@M.Rotation(math.pi,4,'Z')
 ctrl['Order']=36;ctrl.id_properties_ui('Order').update(min=36,max=37,description='036 bag / 037 tray')
 ctrl['P13_Version']=1
 ctrl['PickupForward_world']=[0.,1.,0.]
 ctrl['Stance_world']=list(STAND)
 swap_screen(k['Register'],ctrl)
 for num,parts in [(36,['Bag','Ticket']),(37,['Tray','Cup','Cup2'])]:
  point=add(f'P13 Pickup {num:03}')
  attach(point,ctrl,M.Identity(4));point['Order.DisplayId']=f'{num:03}'
  point['Order.DestinationRoomId']=catalog[f'{num:03}']['destination']
  point['FrontAxis']='-Y local, +Y world'
  origin=k[parts[0]].matrix_world.copy()
  for kind in parts:
   o=k[kind];local=origin.inverted()@o.matrix_world
   attach(o,point,local);flag(o,ctrl,num,kind)
 # 037 stays consistent with the tray used on the office floor. Its receipt stays on the counter.
 alt.name='P13 037 receipt';col.objects.link(alt)
 pose=M.Rotation(.31,4,'X')@M.Rotation(math.pi,4,'Z')
 z0=min((pose@v.co).z for v in alt.data.vertices)
 pose.translation=V(LABEL)-V((0,0,z0))
 attach(alt,ctrl,(M.Translation(V(PICKUP))@M.Rotation(math.pi,4,'Z')).inverted()@pose)
 seat_receipt(alt)
 flag(alt,ctrl,37,'Receipt')
 # Brushed-metal docket holder. Top edge exactly 12 mm above the counter.
 w,d,h=.10,.073,.012
 me=b.data.meshes.new('P13 Voucher shoe')
 me.from_pydata([(x*w/2,y*d/2,z*h) for z in (0,1) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 me.materials.append(pick_material(k['Register'],'M_B03_Steel'))
 shoe=add('P13 037 voucher shoe',me)
 attach(shoe,ctrl,M.Translation((PICKUP[0]-LABEL[0],PICKUP[1]-LABEL[1]+.011,0)))
 md=shoe.modifiers.new('Eased edges','BEVEL');md.width=.002;md.segments=2
 flag(shoe,ctrl,37,'Holder')
 ctrl.update_tag();b.context.view_layer.update()
 print('P13 S03 orders ready',flush=True)
 return ctrl
import sys,os
s=b.context.scene
src=json.loads(Path(sys.argv[-1]).read_text())
records={order['id']:dict(destination=src['rooms'][order['room']]['id'],layer=k) for k,order in src['orders'].items()}
Path('QA/Orders.json').write_text(json.dumps(records,indent=2))
for collection in list(b.data.collections):
 if collection.name.startswith(('P02','GUIDES')):
  for ob in list(collection.objects):
   if ob.type!='CAMERA':b.data.objects.remove(ob,do_unlink=True)
   elif ob.name not in s.collection.objects:s.collection.objects.link(ob)
  b.data.collections.remove(collection)
for ob in list(s.objects):
 if ob.type=='MESH' and ob.hide_render:b.data.objects.remove(ob,do_unlink=True)
ctrl=apply();ctrl['Order']=37;ctrl.update_tag();b.context.view_layer.update()
for im in b.data.images:
 if im.name.startswith('P13 '):im.filepath_raw='//Layers/'+Path(im.filepath).name
shoe=s.objects['P13 037 voucher shoe'];uv=shoe.data.uv_layers.new(name='UV0')
for f in shoe.data.polygons:
 for j,idx in enumerate(f.loop_indices):uv.data[idx].uv=[(0,0),(1,0),(1,1),(0,1)][j]
cam=b.data.cameras.new('Ticket view');cam.lens=31
ob=b.data.objects.new(cam.name,cam);s.collection.objects.link(ob);ob.location=(-20.86,-82.92,1.53)
ob.rotation_euler=(V((-20.90,-83.98,1.13))-ob.location).to_track_quat('-Z','Y').to_euler()
s.camera=s.objects['Eye | 2']
b.ops.object.select_all(action='DESELECT');ctrl.select_set(True);b.context.view_layer.objects.active=ctrl
s.render.filepath='//Preview/B_SH003_v03_'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('B_SH003_v03.blend'),compress=True,relative_remap=False)
