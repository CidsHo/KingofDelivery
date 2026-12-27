sect('11 | Portico and perimeter','Mall_Entry')
for x,u in [(-36,-8),(8,12)]:
 curtain(x,-51.938,u,-51.938)
 box('Spandrel',(x+u)*.5,-51.848,2.717,u-x,.067,5.434,'smoked')
 for i in range(abs(u-x)):
  box('Sun fins',x+i+.5,-52.05,2.677,.126,.216,5.327,'brass',.015)
 box('Perimeter reveal',(x+u)/2,-52.118,4.427,u-x,.043,.046,luminous('Mall_Sign'))
for x in (11.909,-35.909):
 curtain(x,-52,x,-11.5)
 curtain(x,-8.5,x,-2.11)
 gate(x,-10,90 if x>0 else -90,3,5.4,'Exits')
for l,r in [(-35.922,-14),(-10,11.92)]:curtain(l,-2.102,r,-2.102)
gate(-12,-2.092,180,4,5.4,'North')
for x in [-35.786,11.786]:
 box('Shadow line',x,-26,5.698,.56,48,.491,'brass',.036)
 box('Rim',x,-26,5.86,.75,48,.192,'cream',.041)
 box('Eave',x,-26,5.413,.491,48,.054,luminous('Mall_Sign'))
box('Rim',-12,-2.207,5.75,48,.593,.475,'cream',.028)
for l,d,r,t in [(-36,-46.6,12,-24),(-36,-24,-4.18,-11),(0.39,-24,12,-11),(-36,-11,12,-2)]:
 box('Roof',(l+r)*.5,(d+t)*.5,5.716,r-l,t-d,.395,'stone')
# The exposed edge of the first floor roof has drains, glass wash rails and anti-slip strips.
for x in (-32.99,9):
 for j in range(11):box('Drain cover',x,-49+4.5*j,5.917,.18,4.449,.016,'iron')
for y in (-48.1,-4):
 for j in range(11):box('Drain cover',-31.1+3.82*j,y,5.918,3.79,.172,.016,'iron')
for x in (-34.4,10):
 for y in (-34,-23,-37,-17):
  box('Cooling shroud',x,y,6.38,1.686,2.423,.923,'ash',.032)
  for j in range(12):box('Louvre',x-.712+j*.13,y,6.857,.073,2.157,.044,'steel',.004)
# The four shops occupy the edges of the original arcade. Close the voids beside them.
for x1,y1,x2,y2 in [(-36,-52,-24,-44),(-36,-44,-31.8,-36),(8,-52,12,-36)]:
 floor(x1,y1,x2,y2,'floor')
for x,y,u,v in [(-35.96,-44,-24,-44),(-24,-52,-24,-44),(8,-52,8,-44),(8,-36,12,-36),(-35.96,-36,-23.7,-36)]:
 wall(x,y,u,v,k='stone')
for x,y,u,v in [(8.41,-51.65,8.41,-36.4),(-35.49,-51.78,-35.49,-36.7)]:
 for i in range(6):
  cy=y+1.61+2.32*i
  for j in range(4):
   box('Back stock',x+1.3,cy,.283+j*.544,1.23,1.891,.533,'dust',.01)
   box('Tape',x+1.3,cy+(.37 if j%2 else -.37),.284+j*.544,1.24,.053,.542,'foam')
# Shop backs receive a narrow shadow gap.
for x,y,u,v in [(-5,-28.142,3,-28.142),(3.053,-36,3.053,-28.131),(-5,-28.206,-5,-19.981)]:
 wall(x,y,u,v,k='smoked')
box('Fascia',-1,-35.942,5.106,8,.162,.612,'smoked')
for x in (-20,-12):box('Fascia',x,-44.107,5.1,8,.203,.6,'smoked')
box('Fascia',-24.108,-40,5.1,.202,8,.6,'smoked')
sect('12 | Light court','Mall_Entry')
floor(3,-36,12,-28.2)
floor(-5,-28.2,12,-24)
floor(.39,-24,12,-11)
floor(-5,-24,-4.18,-11)
floor(-4.18,-24,.39,-11,roof=False)
floor(-36,-11,12,-2)
floor(-19,-16,-5,-11)
for x in (-3.05,-1.235):escalator(x,-23.08,6)
for x in (-4.04,.1):rail(x,-21.86,x,-11.238)
for y in (-22.14,-11.238):rail(-4.04,y,-3.68,y);rail(-.593,y,.11,y)
lift(2.036,-21.312,5.4,1,open=True)
sign('Lifts',3.272,-21.434,3.742,0,2.215)
blade('Esc',-2,-24.753)
blade('Tower',5.462,-35.552)
blade('North',5.21,-28.64)
blade('Fire',-16.9,-14.385,180)
for x in [8.064,10.822]:
 for y in [-29.201,-16]:
  cyl('Column',x,y,2.696,.349,5.392,'limestone',24)
  for z,h,k in [(.133,.265,'steel'),(4.81,.222,'brass'),(4.658,.029,luminous())]:
   cyl('Ring',x,y,z,.36,h,k,24)
for x,y,z in [(5.362,-33,5.41),(5.362,-28,5.41),(5.362,-24,5.41),(7.4,-19,5.41),(6.2,-12,5.41),(-1,-26,5.41),(-11.9,-13,5.41),(-17,-13,5.41)]:
 panel(x,y,3.46,.268,370,z-.071)
for x in [-31,-25,-19,-13,-7,-1,5,10]:
 panel(x,-6.73,3.31,.25,501,5.317)
 for y in (-8,-4):
  cyl('Downlight',x,y,5.373,.134,.062,'brass')
  cyl('Downlight',x,y,5.34,.099,.016,luminous())
for y in (-32,-18,-7):
 for x in (8.98,):
  bench(x,y,3.26,90)
  for j in (-1.99,1.99):pot(x,y+j,1.893)
for x in (-28,-21,-4,4):
 bench(x,-5.255,3.162)
 pot(x-1.988,-5.245,1.729)
# North reception island and returns
def desk(x,y):
 for z,w,d,h,k in [(.069,4.4,1.12,.138,'iron'),(.574,4.66,1.222,.872,'oak'),(1.041,4.73,1.281,.079,'limestone')]:
  box('Information counter',x,y,z,w,d,h,k,.024)
 for i in range(66):box('Oak flutes',x-2.275+i*.07,y-.626,.586,.025,.041,.807,'smoked',.005)
 box('Strip',x,y-.644,.984,4.48,.023,.024,luminous())
 for u in [-1.13,.833]:
  box('Foot',x+u,y,1.094,.346,.221,.024,'steel',.006)
  box('Stem',x+u,y,1.244,.071,.057,.285,'steel')
  box('Monitor',x+u,y,1.443,.612,.045,.38,'iron',.012)
  box('Screen',x+u,y+.025,1.443,.588,.011,.353,'screen')
  box('Keyboard',x+u,y+.346,1.103,.544,.177,.037,'ink',.011)
  for i in range(4):box('Brochures',x+u+.511,y-.112,1.089+.012*i,.176,.264,.012,'paper' if i<3 else 'sage',.001,.087*i)
  cyl('Staff seat',x+u,y+1.177,.647,.275,.124,'felt',24,None,.019)
  cyl('Piston',x+u,y+1.177,.322,.059,.618,'iron')
  cyl('Base',x+u,y+1.177,.024,.29,.044,'iron')
 sign('Help',x,y-.682,.55,0,1.493,'moss',.83)
desk(-12,-7.128)
# Keep a gap in the service core to the west. Office banks stack vertically behind the 1F landing.
wall(-19,-19.946,-19,-16,5.4,'smoked')
wall(-5,-19.98,-5,-16,5.4,'smoked')
for l,u in [(-19,-18.28),(-16.52,-5)]:wall(l,-16,u,-16,k='smoked')
gate(-17.4,-16,180,1.76,5.4,'Fire',True)
for i in range(33):box('Ribs',-16.144+.33*i,-15.91,2.673,.06,.132,5.346,'oak',.008)
sign('Tower',-11.94,-15.802,2.157,180,2.42)
for x in (-14.488,-9.488):pot(x,-15.31,1.927)
# Warm east cafe open to the light court.
sect('13 | Coffee bar','Mall_Shops')
for y in [-25.14,-21.924,-13.611]:
 for x in (8.989,):
  cyl('Pedestal',x,y,.35,.061,.7,'steel');cyl('Table base',x,y,.036,.391,.072,'iron')
  cyl('Honed table',x,y,.747,.64,.073,'limestone',36,None,.011)
  for q in (-1,1):
   cyl('Cafe seat',x+q*.946,y,.434,.254,.093,'fabric',20,None,.02)
   box('Cafe back',x+q*1.171,y,.696,.046,.455,.477,'smoked',.014)
   for i in (-.144,.144):
    for j in (-.147,.147):
     rod('Leg',(x+q*.946+i*1.213,y+j*1.209,.006),(x+q*.946+i,y+j,.427),.023,'bench')
  box('Tray',x,y,.806,.416,.292,.04,'oak',.01,.1)
  for i in [-1,1]:
   cyl('Paper cup',x+i*.108,y,.899,.037,.144,'paper',16,.046)
   cyl('Lid',x+i*.108,y,.982,.049,.023,'ink',16)
for z,d,h,k in [(.49,.772,.978,'moss'),(1.012,.891,.092,'stone')]:box('Brew bench',11.109,-23.886,z,d,7.492,h,k,.017)
for i in range(2):
 y=-24.28+i*1.821
 box('Espresso',11.09,y,1.311,.51,.862,.522,'chrome',.035)
 box('Group heads',10.887,y,1.31,.144,.802,.255,'black',.021)
 for j in (-1,0,1):
  cyl('Cup',10.81,y+.218*j,1.118,.052,.086,'cream')
  cyl('Hopper',11.089,y+.222*j,1.718,.106,.287,'glass')
  cyl('Beans',11.089,y+.222*j,1.681,.091,.213,'smoked')
for i in range(7):
 for j in range(5):cyl('Saucer',11.07,-27.127+i*.244,1.066+.014*j,.098,.016,'cream')
sign('Coffee',10.523,-25.006,2.815,-90,1.883,'ink')
for y in (-27,-24,-21):
 panel(10,y,1.985,.193,154,5.306)
