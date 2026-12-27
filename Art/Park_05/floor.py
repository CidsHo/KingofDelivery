# Executed by rig.py after loading the 1206 fitted model.
assert Path(b.data.filepath).stem in ('A12_Fit','A12_Kit')
for o in list(s.objects):
 if o.type!='LIGHT' or o==sun:continue
 c=o.users_collection[0].name
 if c.startswith('04 | '):k='A12_12'+c[5:7];v=50
 elif c=='05 | 1206 entry':k='A12_1206';v=67
 elif o.name=='Daylight' or (o.name.startswith('Practical') and o.location.x>5.5):
  k='EastFill';v=185 if o.name=='Daylight' else 116
  for t,co in [(0,(.3,.48,1)),(420,(1,.71,.43)),(600,(.78,.90,1)),(1030,(.95,.87,1)),(1095,(1,.57,.38)),(1150,(.34,.46,1)),(1440,(.3,.48,1))]:
   insert(o.data,'color',t,co)
  linear(o.data)
 elif o.name.startswith('Practical'):k='A12_Hall';v=o.data.energy*.68
 else:k='A12_1206';v=4.4 if o.name.startswith('Task') else 9
 lamp(o,k,v)
 if k=='A12_1206' and not o.name.startswith('Task'):o.data.color=(1,.79,.56)
# Separate shared fixture materials by control group, including the frosted panels.
instances={}
for o in list(s.objects):
 if o.type!='MESH':continue
 if o.active_material and o.active_material.name=="P04 joint" and o.dimensions.x>200:o.location.z=-1.03
 if o.active_material and o.active_material.name=="P04 outside":o.hide_render=True;o.hide_viewport=True
 for slot in o.material_slots:
  m=slot.material
  if not m or m.name not in ('P04 glow','P04 led'):continue
  col=o.users_collection[0].name
  k='A12_12'+col[5:7] if col.startswith('04 | ') else 'A12_Hall'
  if col=='05 | 1206 entry':k='A12_1206'
  key=m.name,k
  if key not in instances:
   cp=m.copy();cp.name='P05 '+m.name+' '+k;instances[key]=cp;emission(cp,k,3.2 if m.name=='P04 glow' else 1.8)
  slot.link='OBJECT';slot.material=instances[key]
for m in b.data.materials:
 if m.name.startswith(('Frosted diffuser','Monitor_','Frost ')):
  v=3.25 if m.name=='Frosted diffuser' else .40
  emission(m,'A12_1206',v)
# East city context: actual P04 office footprints, plus secondary distant buildings.
for y0,n in [(-53,8),(13.5,12),(82,9)]:
 X=91.5 if n==8 else 121.5 if n==12 else 92.5
 for i in range(8):
  for j in range(n):
   m=pane()
   if m:box(X-.025,y0+i*3+1.5,j*3.9+2.18,.032,2.45,2.51,m)
for i in range(14):
 x=172+(i%4)*16;y=-233+i*30;h=rng.randrange(9,22)
 box(x,y,h*1.8,21,25,h*3.6,zinc)
 for j in range(h):
  m=pane()
  if m:
   for u in range(5):box(x-10.52,y+(u-2)*4.73,j*3.6+1.83,.025,3.83,1.82,m)
# Light on the wall near the board represents bounce from the practical panels.
area('A12_1206',(3.95,-25.85,49.46),53,2.93,(1,.805,.63),(0,.15,-1),3.7)
# 12F seen from the east. Keep the curtain wall open at the actual office window.
for z in [46.61,50.09]:
 box(6.016,-25.6,z,.26,13,.42,zinc)
 box(6.159,-25.6,z+.13,.048,13,.041,gold)
for y in [-30,-28,-22]:
 box(6.056,y,48.29,.18,.124,3.56,zinc);box(6.159,y,48.29,.032,.082,3.56,gold)
for y in [-31.5,-20.5]:box(6.017,y,48.29,.085,2.92,3.06,zinc)
shots={
'Studio':camera('Studio',(3.04,-27.28,48.33),(4.66,-24.28,48.01),19.6),
'East':camera('East',(-9.76,-29.73,48.33),(-5.38,-28.43,48.18),19),
'Window':camera('Window',(10.77,-26.71,48.42),(6.0,-25.79,48.28),22.5),
'Door':camera('Door',(2.75,-29.72,48.33),(5.14,-28.15,48.18),19)}
# Mid-distance streets below the 12F observer, visible between real P04 towers.
for i in range(12):
 y=-112+9.1*i;h=4.6+3.55*(i%3)
 box(44,y,h*.5,15,8.85,h,cream if i%2 else zinc)
 box(44,y,h+.14,15.4,9.1,.28,cream)
 box(43,y+1,h+.88,4.4,2.4,1.33,zinc)
 for u in range(4):
  m=pane() or zinc
  for j in range(1+i%3):box(36.45,y+(u-1.5)*2.02,2.45+j*3.55,.12,1.56,2.4,m)
for x in [26,75]:
 box(x,-37,.004,12,202,.02,zinc)
 for j in range(37):box(x,-133+5.45*j,.027,.14,1.96,.01,cream)
# Exterior vertical fins continue past the slab soffit. Preserve the 1206 opening.
for y in [-31,-29,-27,-25,-23,-21]:
 box(6.137,y,48.3,.15,.059,4.12,zinc)
 box(6.22,y,48.3,.03,.047,4.12,gold)
for z in [46.25,50.52]:
 box(5.901,-26,z,.18,14,.55,zinc)
area('City_AllNight',(8.8,-25,47.74),13,5,(.40,.58,1),(-1,0,.2),2.75)
