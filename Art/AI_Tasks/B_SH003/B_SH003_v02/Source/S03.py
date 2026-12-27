import bpy as b,os,math
from mathutils import Vector
s=b.context.scene
s.timeline_markers.clear()
b.context.preferences.filepaths.save_version=0
def empty(n,p):
 o=b.data.objects.new(n,None);s.collection.objects.link(o);o.location=p;o.empty_display_size=.2;return o
rig=empty('S03 | Controls',(0,0,0))
for k,v in dict(Interior=1,Sign=1,PickupScreen=1,Public=1,Sun=1,Text=1,Data=1,Open=1).items():
 rig[k]=float(v);rig.id_properties_ui(k).update(min=0,max=1)
def drive(o,prop,k,expr='v',idx=-1):
 d=o.driver_add(prop,idx).driver;v=d.variables.new();v.name='v';v.type='SINGLE_PROP';v.targets[0].id=rig;v.targets[0].data_path='["'+k+'"]';d.expression=expr
for i in b.data.images:
 if i.name.startswith('T_CDL_'):
  path='//Materials/'+i.name
  open('Materials/'+i.name,'wb').write(i.packed_file.data);i.unpack(method='REMOVE');i.filepath=path
 elif i.name.startswith(('B01_','N01_')):i.filepath_raw='//Layers/'+i.name[4:]+'.png'
for k in ['Text','Data']:drive(b.data.node_groups['B01 | Layer controls'].nodes['B01_'+k].outputs[0],'default_value',k)
for m in b.data.materials:
 if m.name in ['M_B03_LED','M_B03_Cool','M_B03_Orders','M_B03_Header','M_B03_Water','M_B03_Dial']:
  n=m.node_tree.nodes.get('Principled BSDF');i=n.inputs['Emission Strength']
  key='Interior'
  if m.name=='M_B03_Header':
   m.node_tree.links.new(n.inputs['Base Color'].links[0].from_socket,n.inputs['Emission Color']);i.default_value=.62;key='Sign'
  if m.name=='M_B03_Orders':
   key='PickupScreen'
   mix=m.node_tree.nodes.new('ShaderNodeMixRGB');mix.location=(-80,-600);mix.inputs[1].default_value=(.002,.004,.004,1)
   m.node_tree.links.new(n.inputs['Base Color'].links[0].from_socket,mix.inputs[2]);m.node_tree.links.new(mix.outputs[0],n.inputs['Base Color']);drive(mix.inputs[0],'default_value',key)
  drive(i,'default_value',key,str(i.default_value)+'*v')
for o in list(s.objects):
 if o.type=='LIGHT':
  key='Sun' if o.name in ['Street','Window'] else 'Interior'
  o.name='S03_'+key+'_'+o.name;drive(o.data,'energy',key,str(o.data.energy)+'*v')
drive(s.world.node_tree.nodes['Background'].inputs[1],'default_value','Sun','0.025+1.575*v')
for name,pos,power,color,key in [('Public',(3,-.47,3.15),65,(1,.79,.58),'Public'),('Sign',(3,5.56,2.6),7,(1,.85,.68),'Sign')]:
 d=b.data.lights.new('S03_'+name,'AREA');d.energy=power;d.shape='RECTANGLE';d.size=1.7;d.size_y=.25;d.color=color
 o=b.data.objects.new(d.name,d);s.collection.objects.link(o);o.location=pos
 if key=='Sign':o.rotation_euler.x=math.pi/2
 drive(d,'energy',key,str(power)+'*v')
# recess hinge pin tips and give the top rail 2 mm of clearance
for p in b.data.objects["SM_KOD_B03_EntryLeaf"].data.vertices:
 if p.co.x<0:p.co.x=.00025
 if p.co.z>2.139:p.co.z=2.138
for o in [x for x in s.objects if x.name.startswith('SM_KOD_B03_EntryLeaf')]:
 left=o.location.x<3
 pivot=empty('S03_Hinge_'+('L' if left else 'R'),(o.location.x,-.024,.01))
 o.parent=pivot;o.location=(0,-.026,0)
 drive(pivot,'rotation_euler','Open',('' if left else '-')+'1.57079632679*v',2)
# removable context beyond the shop
ctx=b.data.collections.new('P02 | Preview only');s.collection.children.link(ctx)
def box(k,x,y,z,w,d,h):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object;o.dimensions=(w,d,h);o.name='Study '+k;o.data.materials.append(b.data.materials['M_B03_'+k])
 for c in list(o.users_collection):c.objects.unlink(o)
 ctx.objects.link(o)
box('Tile',3,-1.6,-.06,26,3,.12);box('Joint',3,-7,-.13,26,8,.1)
for j in range(8):box('Paper',4.95,-3.65-j*.89,-.077,2.2,.42,.005)
box('Tile',3,-12,-.06,26,3,.12);box('Wall',3,-14,4,26,2,9)
for j in range(-6,7):
 box('Frame',j*2,-12.96,2,1.91,.08,3.96);box('Green',j*2,-12.89,1.93,1.8,.08,3.6)
for x in [-1.9,.35,2,6.45,8]:
 box('Frame',x,-2.8,.39,.105,.105,.78);box('Gold',x,-2.8,.7,.11,.11,.05)
cam=b.data.cameras.new('Exit');cam.lens=23;obj=b.data.objects.new('Exit',cam);s.collection.objects.link(obj);obj.location=(2.38,2.97,1.53);obj.rotation_euler=(Vector((3,-.2,1.18))-obj.location).to_track_quat('-Z','Y').to_euler()
for o in list(s.objects):
 if not o.parent and o!=rig:o.parent=rig
rig.location=(-18,-80,0);rig.rotation_euler.z=math.pi
s.camera=b.data.objects['Eye | 1'];s.render.filepath='//Preview/S03_'
b.ops.object.select_all(action='DESELECT');rig.select_set(True);b.context.view_layer.objects.active=rig
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('B_SH003_v02.blend'),relative_remap=False,compress=True)
