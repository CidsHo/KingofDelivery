sect('14 | West passage','Mall_Entry')
floor(-36,-36,-19,-11)
wall(-19,-36,-19,-20,k='smoked')
# Supply spine from the north to the freight lift. Goods cage, counter, transfer room.
for lx,rx in [(-35.91,-31.1),(-28.18,-25.5),(-23.74,-19)]:
 wall(lx,-29.5,rx,-29.5,5.4,'sand')
gate(-29.64,-29.5,180,2.92,5.4,'Receiving')
gate(-24.62,-29.5,180,1.76,5.4,'Staff',True)
wall(-25.627,-36,-25.627,-29.5)
wall(-26.37,-29.5,-26.37,-15.04,k='smoked')
for x in [-33.794,-27.277,-22.329]:
 panel(x,-32.736,2.226,.26,310,5.334)
 for z in [.18,.919,1.688,2.495]:
  box('Transit rack',x,-35.311,z,2.968,.962,.061,'steel')
  for i in range(4):
   if rng.random()<.81:
    a=x-1.089+.729*i;h=rng.uniform(.281,.649)
    box('Carton',a,-35.314,z+.032+h*.5,.664,.671,h,rng.choice(['stone','dust','oak']),.007)
    box('Band',a,-34.975,z+.032+h*.5,.064,.01,h,'foam')
    box('Label',a+.145,-34.971,z+.07+h*.5,.121,.008,.089,'paper')
 for i in (-1,1):
  for j in (-1,1):
   box('Upright',x+1.452*i,-35.317+j*.456,1.313,.053,.063,2.623,'iron',.003)
for x,y in [(-32.29,-31.4),(-28,-30.98),(-22.6,-32.44)]:
 for j in (-1,1):
  for i in (-1,1):rod('Caster',(x+i*.337-.027,y+j*.487,.094),(x+i*.337+.027,y+j*.487,.094),.086,'ink',16)
  rod('Trolley post',(x+j*.344,y-.511,.193),(x+j*.344,y-.511,1.015),.021,'steel')
 rod('Trolley handle',(x-.345,y-.511,1.015),(x+.345,y-.511,1.015),.029,'iron')
 box('Cart',x,y,.207,.831,1.133,.074,'sea',.011)
 box('Delivery tub',x,y,.54,.674,.818,.591,'sage',.014)
 box('Tub lid',x,y,.866,.704,.842,.058,'moss',.013)
for y in [-26.951,-19.177,-13.666]:
 panel(-31.369,y,3.072,.254,411,5.344)
 for j in range(4):
  box('Cart tracks',-31.178+j*.577,y,.0008,.016,1.6,.001,'stone',0,-.075)
lift(-33.632,-23.486,5.4,1,1)
sign('Ramp',-33.632,-23.659,3.674,0,1.811,'iron')
for j in (-1,1):box('Crash barrier',-33.632+j*1.397,-23.756,.365,.177,.636,.731,'honey',.025)
# Public toilet core. Accessible room with a wide side transfer, other side contains cubicles and sinks.
def washroom(left,top,right,bottom,h):
 w=right-left
 box('Door head',(left+right)/2,top,(h+2.71)/2,w,.147,h-2.71,'stucco')
 for l,r in [(left,left+.808),(left+2.97,left+4.274),(left+5.893,right)]:
  wall(l,top,r,top,2.71,'stone')
 sign('Wash',left+1.866,top+.126,3.139,180,1.923)
 sign('Family',left+5.107,top+.126,3.139,180,1.728)
 wall(left+3.693,top,left+3.693,bottom,h,'stone')
 for x in (left+1.098,left+2.809,left+5.45):
  box('Cistern',x,bottom+.294,.61,.979,.481,1.213,'enamel',.035)
  cyl('Bowl',x,bottom+.81,.225,.241,.45,'cream',32,.333,.016)
  cyl('Seat',x,bottom+.81,.473,.339,.04,'enamel',32,None,.009)
  cyl('Flush',x,bottom+.81,.495,.234,.009,'steel',32)
  box('Button',x,bottom+.504,.946,.201,.105,.137,'steel',.01)
  for j in [-1,1]:rod('Safety rail',(x+.519*j,bottom+.524,.817),(x+.519*j,bottom+1.312,.817),.026,'chrome')
  box('Paper bin',x-.549,bottom+1.43,.255,.299,.309,.508,'steel',.021)
 for x in [left+1.942,left+3.618]:wall(x,bottom,x,bottom+2.057,2.257,'sand',.058)
 for x in [left+.75,left+2.463,left+5.363]:
  box('Partition fin',x-.259,bottom+2.054,1.181,.726,.055,2.081,'oak',.004)
  box('Privacy leaf',x+.113,bottom+2.543,1.181,.957,.051,2.081,'oak',.005,pi*.5)
 box('Vanity',right-.389,top-2.815,.857,.704,3.133,.179,'enamel',.018)
 box('Looking glass',right-.119,top-2.815,1.671,.017,3.114,1.223,'chrome')
 for i in range(3):
  y=top-3.859+i*1.023
  cyl('Basin',right-.426,y,.969,.251,.043,'cream',24)
  cyl('Drain',right-.426,y,.995,.061,.008,'iron',20)
  rod('Tap',(right-.141,y,.914),(right-.141,y,1.198),.026,'chrome')
  rod('Tap',(right-.141,y,1.198),(right-.296,y,1.198),.021,'chrome')
 for x in (left+1.643,left+5.324):
  panel(x,top-2.421,2.407,.256,240,h-.075)
  panel(x,bottom+1.182,2.026,.261,230,h-.075)
washroom(-26.39,-21.486,-19,-29.492,5.4)
# Parcel wall, return bays, sorting bench, paper labels and visitor perch.
sect('15 | Collection','Mall_Entry')
for j in range(1,3):
 x=-25.06+j*2.408
 box('Locker bank',x,-20.85,1.202,2.382,.936,2.404,'iron',.013)
 for i in range(5):
  for t in range(6):
   u=x-.928+i*.464;v=.288+t*.373
   k='deep' if j==1 else 'sage' if j==0 else 'stone'
   box('Locker flap',u,-20.368,v,.447,.042,.351,k,.009)
   box('Tab',u+.151,-20.344,v,.07,.016,.026,'steel',.002)
   box('ID blank',u-.158,-20.345,v+.119,.074,.009,.037,'paper')
   if i==2 and t==3:
    box('Scanner',u,-20.306,v,.312,.084,.27,'ink',.016)
    box('Interface',u,-20.258,v,.244,.017,.203,'blue',.01)
 sign('Lockers' if j!=1 else 'Sort',x,-20.427,2.706,180,1.781)
 panel(x,-18.255,1.92,.19,214,5.332)
bench(-22.428,-15.306,3.617)
pot(-24.7,-15.3,1.649)
blade('Wash',-26.476,-12.222,180,3.157)
# Receiving lane with protective posts and high windows.
for i in range(9):
 y=-16.03-i*1.147
 box('Paint',-29.63,y,.002,.096,.749,.003,'honey')
for x in (-34.995,-31.321,-27.85):
 cyl('Bollard',x,-14.372,.58,.108,1.16,'steel')
 for z in [.718,1.029]:cyl('Stripe',x,-14.372,z,.113,.111,'honey')
