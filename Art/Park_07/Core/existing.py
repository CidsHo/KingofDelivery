# P06 geometry retained at original full-open position
for name,angle in [('1206',90.),('1207',96.)]:
 if name=='1207':
  p=s.objects['Hinge 1207 | open 96']
 else:
  c=b.data.collections['05 | 1206 entry'];p=obj('P07 | Swing 1206',None,c)
  p.location=(4.621,-27.97,Z);p.rotation_euler.z=pi/2
  children=[o for o in c.objects if o.name.startswith(('walnut','steel','iron','sky')) and o.location.y>-27.99]
  assert len(children)==4,[o.name for o in children]
  M0=M.Rotation(-pi/2,4,'Z')@M.Translation(-p.location)
  for o in children:
   mt=o.matrix_basis.copy();o.parent=p;o.matrix_basis=M0@mt
 p['degree']=float(angle);p.id_properties_ui('degree').update(min=0,max=angle)
 dr=p.driver_add('rotation_euler',2).driver;t=dr.variables.new();t.name='a';t.type='SINGLE_PROP';t.targets[0].id=p;t.targets[0].data_path='["degree"]';dr.expression='a*0.0174532925199433'
