# Fit 1205. Replace the P04 placeholder wall and plaque by the real B01 shell.
sect('05 | Private office','1205')
for o in list(b.data.collections['01 | Fixed lift hall'].objects):
 x,y,z=o.location
 if x < -14.85 or (x>-9.1 and o.dimensions.y>=7.9):b.data.objects.remove(o,do_unlink=True)
wall(-15.05,-24.78,-15.05,-22.04)
wall(-8.95,-28,-8.95,-22.03)
for y in [-22.038]:
 box('Portal upper',-15.05,y+.984,2.724,.108,1.974,.552,'stucco')
 box('Portal upper',-8.95,y+.984,2.724,.108,1.974,.552,'stucco')
 for x in [-15.05,-8.95]:
  box('Bronze edge',x,-21.05,2.445,.138,1.981,.036,'brass')
  for t in [-22.01,-20.074]:box('Portal post',x,t,1.223,.136,.089,2.446,'iron')
with b.data.libraries.load(str(R.parent/'Bilingual_01/Scenes/Office.blend'),link=False) as (src,dst):dst.scenes=[src.scenes[0]]
v=dst.scenes[0]
parent=obj('P07 Parent 1205');parent.location=(-15.10,-27.88,Z);parent.rotation_euler.z=pi/2
pivot=obj('P07 | Swing 1205');pivot.parent=parent;pivot.location=(.433,.027,0);pivot['degree']=91.
pivot.id_properties_ui('degree').update(min=0,max=91)
d=pivot.driver_add('rotation_euler',2).driver;t=d.variables.new();t.name='u';t.type='SINGLE_PROP';t.targets[0].id=pivot;t.targets[0].data_path='["degree"]';d.expression='u*0.01745329251994'
seen=set()
for c in list(v.collection.children):
 if c.name.startswith(('05 | Exterior','90 |','23 | Delivery')):continue
 group.children.link(c);c.name='P07 Private '+c.name
 for o in list(c.all_objects):
  if o.type in ('CAMERA','LIGHT') and (o.type=='CAMERA' or o.data.type=='SUN'):o.hide_render=o.hide_viewport=True;continue
  if o.type=='LIGHT':
   bind(o.data,'energy',unit,19 if o.name.startswith('Ceiling light') else o.data.energy,o.name);o['P05']='A12_1205'
  for slot in o.material_slots:
   m=slot.material
   if not m or m in seen or not m.use_nodes:continue
   seen.add(m)
   for node in m.node_tree.nodes:
    if node.type=='BSDF_PRINCIPLED':
     e=node.inputs['Emission Strength']
     if e.default_value and not e.is_linked:bind(e,'default_value',unit,e.default_value,m.name)
  if '04 | Door and room number' in c.name and o.name.startswith(('Door leaf','Vision frame','Translucent insert','Lock','Lever')):
   mat=o.matrix_basis.copy();o.parent=pivot;o.matrix_basis=M.Translation((-.433,.05,0))@mat
  elif not o.parent:o.parent=parent
b.data.scenes.remove(v)
area(-17.06,-26.23,2.778,76,2.44,1.52)
# Its side window looks onto the internal plant court, not a temporary sky card.
for x in [-16.1,-18.1]:
 box('Safety glass',x,-27.937,1.669,1.994,.012,1.448,'glass')
 box('Trough',x,-28.505,.452,1.998,.841,.898,'ink',.009)
 box('Trough rim',x,-28.496,.881,1.995,.819,.062,'smoked',.004)
 box('Plant bed',x,-28.49,.917,1.898,.71,.026,'coal')
 panel(x,-28.535,.88,.16,25)
wall(-19.2,-29,-15.1,-29,'sage')
wall(-15.05,-29,-15.05,-27.96)
wall(-19.14,-29,-19.14,-27.93,'sage')
box('Atrium soffit',-17.1,-28.496,3.039,4.1,1.032,.079,'stucco')
