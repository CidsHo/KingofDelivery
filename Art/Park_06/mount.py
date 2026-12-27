# Place the original rooms in the floor with the door plane at the corridor edge.
# Preserve the source leaves and trim. Converted local coords use +Y into the room.
roots={}
for label,source,anchor,yaw,key,part in [
 ('1207','Bilingual_01/Scenes/Meeting.blend',(-10.9,-31.45),-90,'A12_1207','meeting.py'),
 ('Pantry','Park_01/Pantry/OF_009.blend',(-13.1,-35.6),90,'A12_Pantry','pantry.py')]:
 print('LOAD',label,flush=True)
 with b.data.libraries.load(str(R.parent/source),link=False) as (src,dest):dest.scenes=[src.scenes[0]]
 sourceScene=dest.scenes[0]
 b.context.window.scene=sourceScene
 sourceScene.frame_set(1)
 piece(part)
 b.context.view_layer.update()
 b.context.window.scene=s
 mount=coll('20 | '+label);root=obj('P06 Parent '+label,None,mount)
 roots[label]=root;root.location=(*anchor,Z);root.rotation_euler.z=math.radians(yaw)
 root['Room']=label
 roomgroups=list(sourceScene.collection.children)
 for co in roomgroups:
  if co.name.startswith(('05 | Exterior','23 | Delivery','90 | Cameras','15 | Review')):continue
  mount.children.link(co)
  co.name='P06 '+label+' | '+co.name
 moving=('Door leaf','Vision frame','Translucent insert','Lock','Lever')
 used=set();hinge=None
 if label=='1207':
  hinge=obj('Hinge 1207 | open 96',None,mount)
  hinge.parent=root;hinge.location=(.703,.028,0);hinge.rotation_euler.z=math.radians(96)
 for o in list(mount.all_objects):
  if o==hinge or o==root:continue
  if o.type=='LIGHT':
   assert o.data.type!='SUN'
   power=o.data.energy
   if o.name.startswith('Ceiling light'):power=21 if label=='1207' else 34
   if o.name.startswith('Table light'):power=27
   o['P05']=key;bind(o.data,'energy',key,power,o.name)
  if o.type in ('MESH','CURVE','FONT'):
   for slot in o.material_slots:
    m=slot.material
    if not m or not m.use_nodes or m in used:continue
    used.add(m)
    for nd in m.node_tree.nodes:
     if nd.type!='BSDF_PRINCIPLED':continue
     socket=nd.inputs['Emission Strength']
     if socket.default_value>0 and not socket.is_linked:
      bind(socket,'default_value',key,socket.default_value,m.name)
  if label=='1207' and o.users_collection[0].name.startswith('P06 1207 | 04 |') and o.name.startswith(moving):
   matrix=o.matrix_basis.copy()
   o.parent=hinge;o.matrix_basis=M.Translation((-.703,.05,0))@matrix
  elif not o.parent:
   o.parent=root
 b.data.scenes.remove(sourceScene)
 b.context.view_layer.update()
 print('MOUNT',label,len(mount.all_objects),len(used),'mats',flush=True)
# Keyed fill lights model reflected light from the practical surfaces. No exterior test sky inside the plate.
G=coll('25 | Integrated bounce')
area('Conference return',(-7.93,-33.53,2.88),4.68,2.64,103,(1,.93,.84),zone='A12_1207')
area('Pantry return',(-14.34,-33.55,2.92),2.36,3.31,92,(1,.92,.79),zone='A12_Pantry')
area('Borrowed light',(-14.45,-35.84,1.69),1.83,1.33,39,(.80,.9,1),(0,1,-.1),zone='A12_Hall')
