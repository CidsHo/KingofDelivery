# Shared support rooms and switchback stairs. The free-standing sample shows one floor of rise.
sect('02 | Washroom','Core')
wall(-9,-20,-3,-20,'sage')
wall(-3,-20,-3,-16)
portal(-6,-16,180,3,3,'Wash','','sage','stucco')
room(-9,-20,-3,-16,'limestone',.45)
for x in [-8.24,-7.098,-5.956]:
 box('Stall panel',x-.568,-18.92,1.063,.038,1.86,1.89,'sage',.005)
 for y in [-19.572,-18.182]:cyl('Foot',x-.568,y,.066,.028,.129,'steel')
 box('WC cistern',x,-19.649,.527,.494,.313,.816,'enamel',.025)
 cyl('Porcelain',x,-19.166,.224,.154,.438,'enamel',32,.229,.009)
 cyl('Seat',x,-19.166,.468,.236,.045,'powder',32,None,.008)
 cyl('Hinge',x,-19.611,.944,.036,.023,'steel')
 box('Stall door',x,-17.991,1.063,1.078,.041,1.892,'latte',.005)
 box('Latch',x+.38,-17.96,1.19,.103,.034,.063,'iron',.004)
box('Stall panel',-5.392,-18.92,1.063,.038,1.86,1.89,'sage',.005)
box('Mirror',-3.085,-18.334,1.699,.041,2.63,1.19,'chrome',.008)
box('Wash trough',-3.449,-18.334,.807,.715,2.62,.176,'limestone',.013)
for y in [-17.605,-18.954]:
 cyl('Basin',-3.476,y,.926,.212,.092,'enamel',32,.239,.007)
 cyl('Drain',-3.476,y,.974,.021,.004,'steel')
 rod('Tap',(-3.199,y,.893),(-3.199,y,1.176),.017,'chrome')
 rod('Tap',(-3.199,y,1.167),(-3.416,y,1.167),.015,'chrome')
box('Wash strip',-3.164,-18.334,2.303,.085,2.65,.026,luminous())
panel(-7.47,-17.171,1.271,.234,58);panel(-4.36,-18.314,.241,1.448,66)
# Stair run lengths 2.79 m. 10 risers of 180 mm per flight.
def stairs(mx,my,south):
 sect('03 | Stair '+('S' if south else 'N'),'Core')
 if not south:
  portal(-16.5,-16,180,1.5,4.5,'Stairs','','sea')
  wall(-21,-20,-21,-16);wall(-21,-20,-15,-20)
 else:
  portal(-13,-37.95,90,2.15,1.85,'Stairs','','sea')
  wall(-19,-36.1,-13,-36.1);wall(-19,-40.1,-13,-40.1);wall(-19,-36.1,-19,-40.1)
 for x,w,z in [(mx+2.064,1.802,0),(mx-2.496,.984,1.8)]:
  box('Half landing',x,my,z-.089,w,3.91,.178,'stone')
 for first in [True,False]:
  y=my+(.84 if first else -.84)
  def xy(j):return (mx+1.163-.312*j if first else mx-1.957+.312*j,y,.18*j+(0 if first else 1.8))
  for j in range(1,11):
   x,t,z=xy(j)
   box('Tread',x+(.156 if first else -.156),t,z-.095,.312,1.563,.19,'ash',.002)
   box('Nosing',x+(.288 if first else -.288),t,z+.001,.042,1.53,.003,'iron')
   for d in [-1,1]:
    if j in (1,4,7,10):rod('Newel',(x,t+.723*d,z),(x,t+.723*d,z+.903),.021,'iron')
  for d in [-1,1]:
   p,q=xy(1),xy(10)
   rod('Handrail',(p[0],p[1]+d*.723,p[2]+.9),(q[0],q[1]+d*.723,q[2]+.9),.031,'bench',16)
   for hh in [.28,.62]:rod('Infill',(p[0],p[1]+d*.723,p[2]+hh),(q[0],q[1]+d*.723,q[2]+hh),.011,'steel')
 # Base landing and a guard at the lower turn
 for xx in [mx+1.22,mx+2.78]:rod('Guard',(xx,my-1.179,.01),(xx,my-1.179,1.05),.019,'iron')
 rod('Guard',(mx+1.22,my-1.179,1.05),(mx+2.78,my-1.179,1.05),.028,'bench')
 box('Stack soffit',mx,my,5.85,5.954,3.907,.168,'ash')
 panel(mx-.645,my,1.16,.241,155,5.729);panel(mx+2.238,my,.264,1.241,35,3.12)
stairs(-18,-18,False)
stairs(-16,-38.1,True)
sect('04 | Wayfinding','Core')
for x,a in [(-12,0)]:
 for sign in [-1,1]:
  x=-12+sign*2.473
  box('Hanging sign',x,-20.112,2.461,1.041,.068,.234,'deep',.006)
  letters('North','1201 / 1203' if sign<0 else '1202 / 1204',x,-20.147,2.478,.147,0)
for x in [-21.938,-2.062]:
 for i in [-1,1]:
  cyl('Sprinkler',x,-18.066+1.983*i,2.978,.04,.039,'steel')
box('Fire cabinet',-12.788,-15.86,.546,.871,.143,1.037,'red',.008)
box('Inspection glass',-12.785,-15.787,.69,.596,.012,.431,'ink',.006)
box('Latch',-12.428,-15.779,.645,.019,.05,.167,'steel',.003)
for i in range(3):box('Louvre',-12.773,-15.779,.263-i*.05,.455,.018,.017,'charcoal')
# Contrast strips at floor level, corner guards, service ducts
for x in [-22.883,-21.124,-2.873,-1.144]:
 box('Inlay',x,-18.027,.0043,.031,7.739,.0005,'brass')
for x in [-21,-15,-9,-3]:
 for y in [-19.956,-16.035]:
  box('Guard',x,y,.548,.142,.145,1.082,'steel',.004)
for x in [-19.6,-11.85,-4.26]:
 for j in range(10):box('Return vent',x+j*.052,-15.721,2.992,.027,.407,.009,'ash')
