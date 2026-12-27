from pathlib import Path
exec((Path(__file__).parent/'Workshop.py').read_text())
for k in ['Inventory','ShelfCards','Wear','RearPanels']:prop(k)
for m in b.data.materials:
 if m.name.startswith('M_B03_C01_'):
  k=m.name.split('_')[-1]
  if k in ('Oak','Walnut'):oak(m,.82 if k=='Oak' else .42)
  if k in ('Clay','Chalk','Floor'):surface(m,45,.27,.35,.0012)
for ob in list(s.objects):
 if ob.name.startswith('SM_KOD_B03_C01_') and any(x in ob.name for x in ['_Plinth','_Table','_Pendant']):b.data.objects.remove(ob,do_unlink=True)
for ob in list(b.data.collections['09 Glass and packaging'].objects):b.data.objects.remove(ob,do_unlink=True)
for c in ['09 Glass and packaging']:
 b.data.collections.remove(b.data.collections[c])
for ob in list(b.data.collections['08 Original ceramics'].objects):
 if ob.location.y<7 and .6<ob.location.x<7.4:b.data.objects.remove(ob,do_unlink=True)
 else:
  for curve in ob.animation_data.drivers:
   d=curve.driver;v=d.variables.new();v.name='stock';v.targets[0].id=root;v.targets[0].data_path='["Inventory"]';d.expression='v>=0.5 or stock<0.5'
def glassflag(ob):
 for p in ['hide_viewport','hide_render']:
  d=ob.driver_add(p).driver
  for n,key in [('a','GlassSet'),('v','Inventory')]:
   v=d.variables.new();v.name=n;v.targets[0].id=root;v.targets[0].data_path='["'+key+'"]'
  d.expression='a<.5 or v<.5'
 return ob
def stock(k,x,y,z,rot=0,scale=1):return glassflag(put(k,x,y,z,rot,'Glassware',scale=scale))
# hand-finished glass with thickness at heel and rim
def hand(k,curve,n=64,fl=0,wv=.03):
 lat(k,0,0,0,[(r,max(0,h)) for r,h in cat(curve,2)],n,flute=fl,wave=wv,phase=.018)
hand('aqua',[(5.6,0),(6.9,.08),(7.54,.72),(7.66,2.2),(7.55,12.5),(7.18,15.6),(5.8,18),(3.4,19.8),(2.97,21.4),(3.25,24.7),(4.1,26),(4.13,26.4),(3.83,26.54),(3.7,26.22),(2.93,24.7),(2.63,21.2),(3,19.7),(5.53,17.75),(6.78,15.5),(7.1,12.5),(7.15,1.52),(6.74,.99),(5.3,.95)],80,.14)
tube('aqua',[(5.6,0,17.6),(9,0,19.3),(11.4,0,18.6),(12.4,0,15.4),(11,0,12.2),(7.2,0,9.1)],.73,7,14)
lat('oak',0,0,24.3,[(2.48,0),(2.72,.1),(2.87,2.1),(3.68,2.3),(4,2.44),(4.02,3.48),(3.83,3.78),(2.9,3.88)],56)
tor('brass',0,0,26.7,3.71,.105)
make('FlutedPitcher')
hand('amber',[(2.5,0),(3.8,.06),(4,.31),(4.5,9.8),(4.55,10.2),(4.5,10.4),(4.3,10.4),(4.22,10.12),(3.78,1.1),(3.55,.82),(3,.8)],64,.118)
tor('brass',0,0,10.28,4.46,.10);make('AmberCup')
hand('smoke',[(3.46,0),(4.24,.1),(4.35,.26),(4.05,.45),(1.55,.57),(.66,.97),(.45,2),(.4,8.2),(.85,9.48),(3.7,10.62),(4.83,12),(5.35,14.6),(4.89,17.6),(4.27,19.8),(4.1,19.8),(4.68,17.55),(5.09,14.55),(4.55,12.15),(3.56,10.95),(1.4,10.17)],48,0,.018)
tor('brass',0,0,19.8,4.19,.075);make('Tulip')
hand('pure',[(4.1,0),(5.35,.16),(5.5,.55),(5.8,1.7),(5.96,16),(5.6,17.5),(4,19.96),(2.4,21.5),(2,22.4),(2.1,28.5),(2.58,28.8),(2.57,29.6),(2.23,29.92),(1.86,29.58),(1.79,22.3),(2.1,21.3),(3.8,19.85),(5.25,17.3),(5.66,15.9),(5.51,1.55),(5.01,1.02),(3.6,.96)],48)
lat('kraft',0,0,28.05,[(1.6,0),(1.77,.1),(2.04,3),(2,3.2)],32);make('Bottle')
# salt-glazed pottery, thickened lip and foot, natural throwing drift
for k,gl in [('Moon','glaze'),('Blue','cobalt')]:
 hand(gl,[(4.8,0),(5.45,0),(5.65,.65),(6,.84),(7.45,1.2),(9.65,3.65),(10.68,6.75),(10.87,7.06),(10.73,7.28),(10.42,7.29),(10.2,7.04),(9.16,4.02),(7.02,1.77),(5.33,1.52),(3.5,1.46)],56,0,.083)
 tor('clay',0,0,.22,5.46,.17);tor('oxide' if gl=='glaze' else 'glaze',0,0,6.91,10.8,.1)
 make(k+'Bowl')
hand('celadon',[(3,0),(3.66,.05),(3.9,.38),(4.3,2.9),(4.8,8.5),(4.95,9),(4.85,9.24),(4.49,9.26),(4.36,9),(3.93,3),(3.4,1),(2.6,.82)],48,0,.069)
tube('celadon',[(4.34,0,7.8),(6.7,0,8.24),(7.86,0,6.6),(7.46,0,4.2),(5.39,0,2.75),(4,0,2.8)],.59,5,12)
tor('clay',0,0,.38,3.79,.15);make('HandledCup')
hand('glaze',[(5.8,0),(7,.12),(7.7,1.2),(8.12,4),(10.9,10),(11.44,15),(10,19),(6.93,21),(4.31,22),(4.11,25.5),(4.7,26.4),(4.57,27),(3.91,27),(3.5,26.5),(3.5,22.2),(6,20.67),(9.19,18.3),(10.73,15),(10.18,10),(7.23,4),(6.7,2),(5.4,1.1)],64,0,.115)
for h in [23,23.7,24.4]:tor('oxide',0,0,h,4.19,.116)
make('ThrownVase')
botanical('Olive',6,46,27,23,1.05)
# individually lidded gift packs with folded corners, cord, brass eyelet and a tuck tag
for k,body,lid,w,h in [('BoxTall','pine','linen',15,24),('BoxLow','kraft','ink',23,11),('BoxTea','paper','kraft',13,14)]:
 d=14
 box(body,-w/2,-7,0,w,d,h-2,.24)
 box(lid,-w/2-.22,-7.22,h-2,w+.44,d+.44,2,.25)
 box(body,-w/2-.18,-7.18,h-2.38,w+.36,d+.36,.25,.17)
 for t in [-1,1]:
  box('kraft' if body!='kraft' else 'linen',t*(w/2-.54),-7.025,.21,.18,.07,h-2.72)
 x=-w*.19
 for i in [0,.22]:
  tube('rope',[(x+i,-7.01,.06),(x+i,-7.1,h-2.8),(x+i,-7.33,h-1.82),(x+i,-7.33,h-.21),(x+i,-7.02,h+.12),(x+i,6.83,h+.12),(x+i,7.36,h-.27),(x+i,7.12,.1)],.096,2,7)
  tube('rope',[(-w/2,0,h-1),(-w/2-.29,0,h-.27),(-w/2+.01,0,h+.14),(w/2-.03,0,h+.17),(w/2+.28,0,h-.18),(w/2+.28,0,h-1)],.11,3,7)
 for side in [1,-1]:
  tube('linen',[(x,0,h+.32),(x+side*1.7,-.85,h+1.05),(x+side*2.6,0,h+1.33),(x+side*2.18,.81,h+.67),(x,0,h+.35),(x+side*1.55,2.88,h+.24)],.15,4,7)
 box('paper',x-1.68,-7.48,h-8.25,3.8,.12,6,.34,True)
 tor('brass',x,-7.52,h-2.92,.27,.07,'y',16)
 disc('pine',x+.18,-7.54,h-5.61,1.16,.09,'y')
 disc('yellow',x+.18,-7.6,h-5.29,.55,.08,'y')
 box('yellow',x+.09,-7.6,h-6.25,.21,.08,.71)
 make(k,.045)
woodtag()
cloth('Fold',28,23,12)
# Slender oak trays
lat('edge',0,0,0,[(12.6,0),(13.7,.09),(14,.38),(14,1.82),(13.91,2),(13.3,2.01),(13,.91),(12.84,.8)],64)
make('OakTray')
# joinery, independent front rail, shelf liner and side fittings
for z in (50,93,136,179):
 box('brass',4.6,-.48,z-2,110.8,.48,.47,.12,True)
 box('birch',5,0,z-3.9,110,.25,1.57)
 for x in (4.65,115.35):
  box('burnish',x-.5,3,z-5,1,30,1)
  for y in [6,32]:disc('brass',x-.5,y,z-6,.5,1.1,'x',12)
for x in (2,118):
 for z in [20,48,91,134,177,223]:screw(x,0,z,.46)
for x in (10,110):
 for z in (10,38):disc('burnish',x,-.7,z,.34,.6,'y',12)
make('Joinery',.042)
# Removable encapsulated rear board, visible on a free-standing unit
for z in (0,111):
 box('edge',.3,40,z,119.4,.65,110.8)
 for i in range(5):box('post',i*23.75+.76,40.65,z+1.1,23.52,.28,108.5)
 for x in (2,118):
  for h in [z+3,z+107]:disc('brass',x,40.93,h,.39,.067,'y',12)
box('edge',0,40,221.8,120,1,3.2)
make('Back',.045)
for x in [0,1]:
 for z in (25,112,194):disc('brass',x*.34-.36,7,z,.72,.42,'x',20)
for y in (1,35):box('edge',-.64,y,1,.66,3,223)
for z in (2,46,91,134,179,221):box('edge',-.64,4,z,.66,31,2.1)
make('EndGrain',.045)
# bay inserts vary in backing and reveal
for typ,k in enumerate(['denim','linen','pine']):
 for z in (50,93,136,179):
  box(k,4.25,36.26,z,111.5,.71,38.98 if z<179 else 41.97)
  if typ==2:
   for i in range(15):box('oak',5+i*7.4,35.9,z,.45,.34,38.98 if z<179 else 41.97)
 make('Insert'+str(typ),.03)
bays=sorted([o for o in s.objects if '_Bay120' in o.name],key=lambda o:o.name)
assert len(bays)==14
# Hand-arranged shelves. Dimensions and angles are preserved per instance.
styles=[
 [('BoxLow',19,20,4),('BoxLow',19,20,-3,12.505),('FlutedPitcher',51,20,-33),('AmberCup',69,11,9),('AmberCup',74,24,0),('BoxTall',97,21,-4)],
 [('Tulip',13,18,0),('Tulip',26,24,9),('Tulip',29,10,6),('Tulip',44,17,-8),('Bottle',72,24,0),('Bottle',89,19,8),('AmberCup',102,11,-5)],
 [('BlueBowl',19,18,7),('MoonBowl',19,18,0,3.4),('BlueBowl',19,18,4,6.8),('HandledCup',41,13,21),('HandledCup',57,18,68),('BoxTea',87,20,1),('BoxTea',103,21,-5),('BoxTea',94,20,1,15.505)],
 [('Rib',17,19,-8),('BoxTall',37,21,5),('BoxTall',55,21,-4),('BoxTall',72,22,1),('Tulip',96,12,0),('Tulip',103,25,5)],
 [('Bottle',13,21,2),('Bottle',27,24,6),('AmberCup',23,9,-4),('AmberCup',37,14,-6),('ThrownVase',64,21,-8),('MoonBowl',98,18,8),('MoonBowl',98,18,2,3.5)],
 [('BoxTea',16,19,-11),('BlueBowl',45,17,-12),('MoonBowl',45,17,5,3.6),('HandledCup',65,11,38),('FlutedPitcher',96,22,34)],
 [('BoxLow',20,21,-3),('BoxLow',48,21,-1),('BoxLow',34,21,2,12.505),('Bottle',74,24,0),('Bottle',89,22,0),('AmberCup',82,10,-5),('AmberCup',102,16,-3)],
 [('FlutedPitcher',18,21,152),('FlutedPitcher',39,19,-18),('Tulip',59,12,0),('Tulip',64,25,0),('BoxTea',91,22,6),('BoxTea',107,20,-5)]]
for j,o in enumerate(bays):
 x,y,z=o.location*100;deg=math.degrees(o.rotation_euler.z);a=radians(deg)
 def putbay(k,u,v,h,rot=0,flag=None,group='Joinery',scale=1):
  return put(k,x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),h,deg+rot,group,flag,scale)
 putbay('Joinery',0,0,0)
 putbay('Back',0,0,0,0,'RearPanels','Rear panels')
 if j in (0,6,7):putbay('EndGrain',0,0,0)
 if j in (5,12,13):putbay('EndGrain',120,40,0,180)
 putbay('Insert'+str([0,1,2,0,0,1,0,1,1,2,0,2,2,1][j]),0,0,0,0,'GlassSet','Backings')
 for row,h in enumerate([50,93,136,179]):
  num=([4,0,2,1] if j==1 else [(j*5+3)%8,(j*3+1)%8,(j*5+2)%8,(j*5+5)%8])[row]
  for q,p in enumerate(styles[num]):
   k,u,v,ang=p[:4]
   if k=='Rib':k='FlutedPitcher';ang=133
   if j not in [1,2] and (q+j*2+row)%11==0 and len(p)<5 and not any(len(w)>4 for w in styles[num]):continue
   glassflag(putbay(k,u,v,h+(p[4] if len(p)>4 else 0),ang+rng(-2,2),None,'Glassware'))
  for xx in ([21,82] if (row+j)%3 else [48]):
   putbay('CardStand',xx+rng(-5,5),.35,h,rng(-4,6),'ShelfCards','Shelf tickets')
 # reflected luminaire at each top rail illuminates front faces
 if j in [0,4,9]:
  # Small one-sided arrangements on top of the stock bays
  for u,w,rot in [(27,1,23),(83,.73,44)] if j==0 else [(63,.88,73)]:
   putbay('ThrownVase',u,15,225,rot,'Inventory','Accents',w)
   putbay('Olive',u,15,225+12*w,rot,'Inventory','Accents',w*.50)
 if j<6:
  for h in [89,132,175,221]:
   light('Recessed',(x+60,730,h-1.8),(x+60,757,h-32),1.02,.045,2.15,(1,.82,.6))
# Rounded oak display plinths
for h in [12,22,32]:
 lat('post',0,0,0,[(19,0),(20,.5),(20,h-1.8),(19,h-1.2)],64)
 lat('birch',0,0,h-1.2,[(19,0),(20.4,.11),(20.6,.6),(20.1,1.15),(19,1.2)],72)
 make('Riser'+str(h))
for x in (48,532):
 for i in range(3):
  h=[12,32,22][(i+(x==532))%3];u=x+[39,114,177][i];v=[182,174,180][i]
  put('Riser'+str(h),u,v,70);k=['FlutedPitcher','ThrownVase','BoxTall','HandledCup'][i+(x==532)]
  put(k,u,v,70+h,12-i*13,'Islands','Inventory')
  if k=='ThrownVase':put('Olive',u,v,70+h,0,'Islands','Inventory',.93)
 for i,k in enumerate(['BoxLow','CardStand','Tulip','Tulip','AmberCup','MoonBowl']):
  put(k,x+[30,52,78,94,136,176][i],132+(i%2)*6,70,rng(-15,16),'Islands','ShelfCards' if i==1 else 'Inventory')
for idx,(x,y) in enumerate([(228,397),(573,397)]):
 lat('edge',0,0,0,[(35,0),(36,.33),(36,2),(35,4),(33,6)],80)
 lat('post',0,0,6,[(32,0),(32.4,1),(32.4,71),(32,73)],80)
 for j in range(56):
  a=2*pi*j/56
  lat('oak',32.72*cos(a),32.72*sin(a),6,[(1.42,0),(1.64,.5),(1.64,72),(1.43,72.9)],12)
 tor('brass',0,0,8,34,.47,n=96)
 lat('edge',0,0,78.9,[(43,0),(62,1.22),(66,1.74),(67,2.25),(67,3.62)],112)
 lat('birch',0,0,82.52,[(66,0),(67.65,.15),(68,1.25),(67.8,2),(67.1,2.48)],112)
 if not idx:make('Tambour')
 else:reset()
 put('Tambour',x,y,0)
 def p(k,u,v,h=0,a=0):return put(k,x+u,y+v,85+h,a,'Tables','ShelfCards' if k=='CardStand' else 'Inventory')
 if idx:
  # Tea service: low ceramic stacks and an off-centre trio, no mirrored bouquet
  p('Riser22',26,22);p('BlueBowl',26,22,22.02);p('MoonBowl',26,22,25.56)
  p('Riser12',-19,28);p('BoxTea',-26,28,12.02,6);p('BoxTea',-10,28,12.02,-4)
  p('HandledCup',11,-16,0,-73);p('HandledCup',29,-28,0,-22)
  p('MoonBowl',-25,-18);p('MoonBowl',-25,-18,3.56);p('BlueBowl',-25,-18,7.12)
  p('CardStand',-11,-40,0,13);p('CardStand',44,-5,0,-27)
  p('BoxLow',-6,-2.8,0,-12)
  p('Fold',-60.35,-32.2,0,-61.93)
 else:
  p('OakTray',-22,-19);p('AmberCup',-27.5,-19,.815);p('AmberCup',-16.5,-19,.815)
  p('Riser12',-18,22);p('ThrownVase',-18,22,12.02);p('Olive',-18,22,12.02)
  p('BoxTall',17,33,0,14);p('BoxTea',34,22,0,-15)
  p('CardStand',18,-44,0,-7);p('CardStand',-40,-29,0,30)
  p('FlutedPitcher',18,-8,0,20);p('Tulip',30,-26);p('Tulip',41,-13)
  p('Fold',0,-68.35,0,0)
for j,k in enumerate(['BoxTea','BoxTall','BoxLow','CardStand']):put(k,[411,430,461,449][j],[611,609,594,577][j],98,rng(-10,10),'Till','ShelfCards' if j==3 else 'Inventory')
# Slatted pendant shades on spun metal caps
lat('linen',0,0,0,[(25,0),(25.5,.5),(25.2,2),(21,13),(13,21),(6,24),(5,25)],64)
M['lamp']=b.data.materials['M_B03_C01_LED']
lat('lamp',0,0,-.08,[(24,0),(24.5,.45)],64)
for j in range(7):tor('rope',0,0,j*.55,25.4-.08*j,.22,n=64)
lat('burnish',0,0,24,[(6,0),(6.5,1),(4,2),(2,5),(1,5.5)],40)
disc('iron',0,0,29,.3,78)
make('Shade')
for x,y in [(158,166),(642,166),(228,397),(573,397),(350,594),(450,594)]:put('Shade',x,y,235)
trace_mat();scuffs('FloorRub')
for x,y in [(368,42),(433,94),(448,554),(426,514),(213,314),(481,356),(263,681)]:put('FloorRub',x,y,.013,rng(0,174),'Wear','Wear',rng(.42,1.13))
for ob in s.objects:
 if ob.type=='LIGHT' and 'Back' in ob.name:
  for c in ob.data.animation_data.drivers:c.driver.expression='('+c.driver.expression+')*.48'
light('Side',(70,322,307),(460,434,99),1.6,.44,135,(.75,.91,1))
light('Highlight',(110,590,220),(200,748,135),.14,1.15,24,(1,.9,.72))
light('Rim',(317,679,172),(206,737,148),.12,1.4,14,(.74,.9,1))
camera('Ceramics',(464,252,151),(570,399,97),44)
camera('Study',(131,234,158),(222,403,106),42)
s.view_settings.exposure=-1.64
s.camera=s.objects['Bay detail']
save()
