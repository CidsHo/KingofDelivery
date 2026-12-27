# Instance the street vendor's actual delivery props on the L12 handoff counter.
# Link walls, lights, ceiling and props as before. Replace only the stand-in bag.
from mathutils import Matrix
orig=b.data.collections['P20 additions']
office=b.data.collections.new('P21 Office')
s.collection.children.link(office);s.collection.children.unlink(orig)
for c in orig.children:
 if c.name!='P19 | A12':
  office.children.link(c);continue
 a12=b.data.collections.new('P21 | A12');office.children.link(a12)
 for c2 in c.children:a12.children.link(c2)
 for o in c.objects:
  if 'Parcel_57' not in o.name:a12.objects.link(o)
for o in orig.objects:office.objects.link(o)
b.context.view_layer.update()
assert not [o for o in s.objects if 'Parcel_57' in o.name]
T=Matrix.Translation((-8.453,-25.807,47.839))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Translation((20.365,83.84,-.98))
for k in ('Bag','Ticket'):
 base=s.objects.get('SM_KOD_CDL_'+k+'_v01')
 assert base,k
 prop=b.data.objects.new('P21 | 036 '+k,base.data);a12.objects.link(prop)
 prop.matrix_world=T@base.matrix_world
 for i,slot in enumerate(base.material_slots):
  if slot.link=='OBJECT':
   prop.material_slots[i].link='OBJECT';prop.material_slots[i].material=slot.material
print('S03 handoff',len(a12.objects),flush=True)
