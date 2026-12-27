"""Three public entrances, an unpaid south passage, ticket hall, paid island and static train."""
from pathlib import Path
TAG='Rail'
R=Path(__file__).resolve().parent
for script in ['kit.py','dimensions.py']:exec(compile((R/script).read_text(),script,'exec'))
rng=random.Random(142)
ruby=mat('Emergency','b44238',.31,.46)
alt=mat('Station bands','438781',.34,.37)
bronze=mat('Electropolished','cda464',.28,.61,-17)
trainblue=mat('Body enamel','e6e7de',.29,.51,9)
azure=mat('Seat','368d9e',.36,.38)
nightglass=mat('Glass smoked','22373e',.12,.41,glass=.42)
signlit=mat('Exterior letters','fcfffb',.34,0,0,('Night','.34+2.04*u'))
def tactile(a,c,d,e,z):
 # Bars and recessed bed
 a,c,d,e=map(float,(a,c,d,e));horiz=abs(a-d)>abs(c-e)
 x,y=(a+d)/2,(c+e)/2;n=math.dist((a,c),(d,e))
 box(x,y,z+.002,n if horiz else .304,.304 if horiz else n,.004,safety)
 for j in [-2,-1,0,1,2]:box(x if horiz else x+j*.055,y+j*.055 if horiz else y,z+.006,n if horiz else .024,.024 if horiz else n,.005,bronze)
def boll(x,y,z):
 post(x,y,z,.043,.118,steel);post(x,y,z+.043,.925,.061,zinc);post(x,y,z+.83,.08,.064,safety)
def landing(n,x,y,k,z):
 up=z==0
 y1=y-2.2;y2=y+2.2
 def X(t):return x+k*t
 group(n+' Steps and escalator')
 for a,d,drop in treads():
  q=X(.5*(a+d));r=z-drop
  box(q,y-.815,r-.127,d-a,2.722,.254,deep)
  box(q,y-.815,r-.023,d-a-.002,2.71,.046,cream)
  box(X(a+.041),y-.815,r+.001,.061,2.684,.002,safety if a in [0] or d-a>1 else steel)
  for j in range(2):box(X(a+.024+j*.027),y-.815,r+.0025,.005,2.69,.002,zinc)
 for i in range(36):
  d=.3833333333333333;q=X(d*(i+.5));zz=z-.17*(i+1)
  box(q,y+1.358,zz-.128,d,1.171,.255,steel)
  for j in range(13):box(q,y+1.358+(j-6)*.082,zz-.002,d-.008,.015,.01,zinc)
  box(X(d*i+.014),y+1.358,zz,.024,1.063,.01,safety)
 for side in [.649,2.058]:
  dy=y+side
  for xx,yy,begin,end in [(0,.67,0,0),(.67,13.13,0,6.12),(13.13,13.8,6.12,6.12)]:
   for dz,w,h,m in [(-.04,.213,.332,zinc),(.434,.06,.846,nightglass),(.852,.094,.064,black),(.129,.188,.024,glo)]:
    beam(X(xx),dy,z+dz-begin,X(yy),dy,z+dz-end,w,h,m)
  for t,r in [(.31,z),(13.49,z+L)]:
   tube((X(t),dy-.049,r+.48),(X(t),dy+.049,r+.48),.357,black,20)
   tube((X(t),dy-.052,r+.48),(X(t),dy+.052,r+.48),.287,zinc,20)
 for a,d,lo,hi in [(0,3.6,0,2.04),(3.6,5.1,2.04,2.04),(5.1,8.7,2.04,4.08),(8.7,10.2,4.08,4.08),(10.2,13.8,4.08,6.12)]:
  for j in [-2.045,.483]:
   tube((X(a),y+j,z+.85-lo),(X(d),y+j,z+.85-hi),.038,zinc)
   beam(X(a),y+j,z+.173-lo,X(d),y+j,z+.173-hi,.057,.112,zinc)
   for t in range(4):
    frac=t/4;post(X(a+(d-a)*frac),y+j,z-(lo+(hi-lo)*frac)-.115,.97,.023,zinc)
 if up:
  for dy in [y1-.079,y2+.079]:
   box(X(6.9),dy,L*.5,13.8,.155,-L,pearl)
   for j in range(15):box(X(j*.925+.32),dy+(.082 if dy<y else -.082),L*.5,.02,.013,-L,zinc)
   for a,d,lo,hi in [(0,3.6,0,2.04),(3.6,5.1,2.04,2.04),(5.1,8.7,2.04,4.08),(8.7,10.2,4.08,4.08),(10.2,13.8,4.08,6.12)]:
    beam(X(a),dy,z+1.2-lo,X(d),dy,z+1.2-hi,.19,.175,green)
  # The stair opens into the hall at its lower end.
  box(X(-.09),y,L*.5,.18,4.61,-L,ink)
  box(X(13.9),y,-1.45,.20,4.38,2.9,pearl)
  box(X(13.771),y,-2.85,.104,4.405,.184,green)
 else:
  # Keep both platform spill lanes clear alongside the central stairs.
  for dy in [y1+.015,y2-.015]:
   box(X(6.90),dy,P+3.06,13.8,.06,6.12,pearl)
   box(X(6.90),dy+(-.035 if dy<y else .035),P+1.63,13.8,.016,.23,green)
   box(X(6.90),dy,P+.117,13.8,.102,.234,steel)
  box(X(-.064),y,P+3.065,.128,4.38,6.13,pearl)
 for t in [4.17,8.84,12.35]:
  dz=z+1.76-t*.445
  light(X(t),y,dz,1.62,2.78,96)
 for t,h in [(-.6,z),(14.45,z+L)]:
  box(X(t),y,h+.002,.38,4,.004,safety)
  for j in range(4):
   for r in range(42):post(X(t+(j-1.5)*.092),y+(r-20.5)*.094,h+.004,.004,.016,bronze,6)
 flush('Flight '+n)
 if up:
  group(n+' Street pavilion')
  for side in [-1,1]:
   yy=y+side*2.29
   box(X(6.94),yy,.225,14.19,.276,.45,deep);box(X(6.94),yy,.47,14.175,.319,.073,zinc)
   for j in range(8):
    t=2.0*j
    box(X(t),yy,1.985,.115,.166,3.07,steel)
    if j<7:
     box(X(t+1),yy,1.88,1.895,.026,2.76,glass)
     box(X(t+1),yy,1.055,1.882,.034,.104,teal)
     box(X(t+1),yy,.982,1.892,.036,.023,pearl)
     box(X(t+1),yy,2.955,1.895,.057,.076,steel)
    if j%2==0:box(X(t),y,3.324,.102,4.77,.14,zinc)
   box(X(6.31),y+side*2.48,3.54,16.37,.188,.39,steel)
   box(X(6.31),y+side*2.581,3.502,16.28,.02,.072,brass)
   box(X(6.31),y+side*1.726,3.224,15.639,.056,.04,warm)
   for j in range(6):box(X(6.32),y+side*(1.869+j*.102),3.278,16.221,.066,.138,oak)
  box(X(6.31),y,3.503,16.37,4.83,.033,glass)
  for r in range(17):box(X(-1.61+r),y,3.531,.046,4.84,.085,steel)
  for i in [-1,0,1]:box(X(6.31),y+i*1.2,3.49,16.37,.056,.121,steel)
  box(X(13.983),y,1.843,.054,4.592,3.083,glass)
  box(X(13.96),y,.237,.164,4.572,.474,deep)
  for j in [-1,1]:box(X(13.955),y+j*.765,1.767,.09,.09,3.232,steel)
  box(X(14.431),y,3.54,.13,5.141,.39,steel)
  box(X(-1.79),y,3.181,.233,5.145,.95,ink)
  box(X(-1.919),y,2.761,.024,5.13,.063,teal)
  box(X(-1.919),y+1.972*k,3.206,.045,.818,.808,green)
  box(X(-1.919),y-1.972*k,3.206,.046,.818,.808,brass)
  pair('full',X(-1.937),y,3.244,(-k,0),.65,signlit)
  for side,key in [(1,'six'),(-1,n)]:textface(key,'en',X(-1.951),y+side*1.972*k,3.22,(-k,0),1.12,signlit)
  for i in [-1,1]:boll(X(-1.41),y+i*2.147,0)
  for t in [1,6,11]:light(X(t),y,3.184,2.8,2.51,133,mode='Night')
  # A street totem faces visitors approaching from the garden.
  x0,y0=X(-1.63),y-2.846 if n!='B' else y+2.846
  box(x0,y0,1.474,.251,.723,2.948,steel);box(x0,y0,2.544,.277,.741,.717,green)
  for j in [-1,1]:
   textface(n,'en',x0+.145*j,y0,2.575,(j,0),.865,signlit)
   for t in range(5):box(x0+.133*j,y0,1.36+.071*t,.014,.411-.043*(t%3),.023,brass)
  flush('Pavilion '+n,.011)
 else:
  for yy in [y1,y2]:
   box(X(6.97),yy,z+.55,13.94,.04,1.1,glass)
   tube((X(0),yy,z+1.122),(X(13.93),yy,z+1.122),.035,zinc)
   for j in range(11):post(X(1.386*j),yy,z,1.12,.03,zinc)
  box(X(13.875),y,z+.535,.058,4.452,1.07,glass);box(X(13.875),y,z+1.11,.087,4.51,.087,zinc)
  flush('Island stair enclosure '+n)
for fr in flights:landing(*fr)
def level(z,x1,x2,y1,y2,floorpieces,voids,spans):
 global ceil
 ceil=z+4.26
 group('Concourse' if z==L else 'Island')
 for x,y,a,c in floorpieces:box((x+a)/2,(y+c)/2,z-.16,a-x,c-y,.32,pave)
 # Slotted aluminium ceiling with lighting bays and access panels.
 for x,y,a,c in clips([(x1,y1,x2,y2)],voids):
  box((x+a)/2,(y+c)/2,ceil+.316,a-x,c-y,.27,black)
  count=max(1,int((c-y)/.157))
  for i in range(count):
   yy=y+(i+.5)*(c-y)/count
   box((x+a)/2,yy,ceil+.068,a-x,(c-y)/count*.674,.141,oak if i%14<3 else (pearl if i%5 else zinc))
  for j in range(1,math.ceil((a-x)/4.5)):box(x+j*4.5,(y+c)/2,ceil-.018,.032,c-y,.038,steel)
 for x in [x1,x2]:
  box(x,(y1+y2)/2,z+2.808,.21,y2-y1,5.62,deep)
 for xx in range(int(x1)+3,int(x2),6):
  for yy in spans:
   if any(a-2.8<xx<d+2.8 and u-.25<yy<v+.25 for a,u,d,v in voids):continue
   box(xx,yy,ceil-.087,5.913,.314,.152,steel)
   box(xx,yy,ceil-.179,5.697,.196,.041,glo)
   light(xx,yy,ceil-.243,5.28,1.123,371 if z==L else 304)
 flush('Slabs led lighting and grille')
def column(x,y,z):
 for zz,h,r,m in [(0,.235,.452,steel),(.235,1.02,.429,pearl),(1.255,.112,.434,zinc),(1.367,.52,.435,green),(1.887,2.205,.429,pearl),(4.09,.148,.543,brass)]:
  post(x,y,z+zz,h,r,m,32)
 for j in range(7):post(x,y,z+2.141+j*.24,.011,.436,zinc,32)
def bench(x,y,z):
 for r in [-1,1]:box(x+r*1.048,y,z+.211,.09,.473,.41,steel)
 for j in range(4):
  xx=x+(j-1.5)*.622
  box(xx,y,z+.462,.59,.55,.061,zinc)
  box(xx,y+.259,z+.69,.59,.052,.437,zinc)
  for i in range(5):box(xx,y+.229,z+.584+i*.057,.441,.013,.015,steel)
openings=[opening(f) for f in flights]
level(L,-58,27,-.3,15.15,clips([(-58,-.3,27,15.15)],openings[3:]),openings[:3],[.854,4.46,8.32,12.49])
for y,k in [(-.36,1),(15.26,-1)]:
 box(-15.5,y,L+2.827,85,.192,5.66,ink)
 for i in range(70):
  x=-57.39+i*1.213
  for dz,h,m in [(.163,.312,steel),(1.087,1.51,cream),(2.15,.598,alt if i%4 else green),(3.409,1.885,pearl)]:box(x,y+.12*k,L+dz,1.203,.082,h,m)
  if i%7==0:pair('park',x,y+k*.168,L+2.152,(0,k),.442)
  if i%3==0:box(x,y+.184*k,L+1.835,.736,.021,.016,brass)
 for zz in [1.832,2.458]:box(-15.5,y+.172*k,L+zz,84.91,.033,.024,zinc)
for x,y in [(-39.8,7.93),(-39.8,12.74),(-26.5,12.75),(-9,12.75),(6.2,7.93),(6.2,12.75),(-27.39,4.98),(-11.4,4.98)]:column(x,y,L)
for yy in [1.531,3.481]:
 for x1,x2 in ([(-41,-11.03)] if yy>2 else [(-42,8.85)]):box((x1+x2)/2,yy,L+.001,x2-x1,.082,.002,steel)
tactile(-41,2.35,-18.72,2.35,L)
tactile(-18.72,.833,10.32,.833,L)
tactile(5.93,.833,5.93,3.085,L)
tactile(10.32,.833,10.32,10.285,L)
tactile(-18.72,.84,-18.72,8.63,L)
tactile(-21.67,8.63,-14.23,8.63,L)
for x in [-47,-30,-6,12]:bench(x,14.26,L)
flush('Ticket hall finishes')
# Transparent perimeter of the paid area. A free public link remains on the south side.
def fence(x,y,x2,y2):
 d=math.dist((x,y),(x2,y2));n=math.ceil(d/1.36)
 beam(x,y,L+.537,x2,y2,L+.537,.038,1.015,glass)
 tube((x,y,L+1.07),(x2,y2,L+1.07),.037,zinc)
 for i in range(n+1):post(x+(x2-x)*i/n,y+(y2-y)*i/n,L,1.076,.036,steel)
for v in [(-38.3,5.34,-22.17,5.34),(-14.77,5.34,-10,5.34),(-10,5.34,-10,6.32),(-10,6.32,3.26,6.32),(3.26,6.32,3.26,14.98),(-38.3,5.34,-38.3,14.98)]:fence(*v)
# Five standard gates and one wide passage.
for i,x in enumerate([-22.17,-21.04,-19.91,-19.38,-18.06,-16.96,-15.86,-14.77]):
 box(x,5.34,L+.455,.241,1.51,.91,zinc)
 box(x,5.34,L+.962,.256,1.525,.119,ink)
 for j in [-1,1]:
  box(x,5.34+.774*j,L+.746,.175,.039,.261,ink)
  box(x,5.34+.799*j,L+.744,.08,.02,.074,red if i<2 else pin)
  box(x,5.34+.46*j,L+1.033,.16,.231,.029,green)
  post(x,5.34+.46*j,L+1.049,.009,.051,teal,20)
  box(x+j*.13,5.34,L+.51,.022,1.323,.592,steel)
 if i in [0,1]:box(x+.56,5.34,L+.634,.898,.065,.68,glass)
flush('Fare line',.016)
# Ticket machines, recessed keyboards and service desk.
for i in range(4):
 x=-32.91+i*1.237;y=.424
 box(x,y,L+1.09,1.208,1.074,2.18,zinc)
 box(x,y+.536,L+1.379,1.061,.047,1.24,ink)
 box(x,y+.564,L+1.493,.687,.018,.53,teal)
 for j in range(4):box(x-.113,y+.58,L+1.669-j*.067,.378-j*.055,.02,.022,lit)
 for j in range(3):box(x+.211,y+.58,L+1.605-j*.126,.156,.023,.09,green)
 box(x,y+.641,L+.973,.98,.306,.055,steel)
 box(x,y+.541,L+.531,.589,.034,.194,ink)
 box(x+.228,y+.597,L+1.128,.191,.074,.048,safety)
 for j in range(5):box(x-.367,y+.55,L+.26+.036*j,.16,.025,.013,black)
board('tix',-31.06,1.011,L+2.63,(0,1),4.873,.771,.55)
for x in [-36.71,7.81]:
 box(x,4.29,L+.531,2.437,1.713,1.062,steel)
 box(x,4.29,L+1.078,2.604,1.889,.062,cream)
 box(x,4.29,L+1.799,2.334,1.613,1.378,glass)
 for j in [-1,1]:
  for k in [-1,1]:box(x+j*1.168,4.29+.8*k,L+1.8,.057,.056,1.434,zinc)
  box(x+.72*j,4.29,L+1.346,.061,.481,.324,ink)
 box(x,4.29,L+2.762,2.632,1.921,.566,green)
 pair('counter',x,3.321,L+2.769,(0,-1),.435)
flush('Kiosk and service counter',.009)
board('via',-18.48,5.34,L+3.096,(0,-1),5.7,.926,.713)
board('exit',-18.48,5.34,L+3.096,(0,1),5.7,.926,.626)
for x,dx,n in [(-41.48,1,'C'),(6.01,-1,'A'),(10.93,-1,'B')]:
 board(n+'guide',x,3.672 if n!='B' else 10.962,L+2.836,(dx,0),3.82,.728,.453)
for x,dx in [(-22.11,1),(-13.88,-1)]:board('via',x,8.693,L+3.107,(dx,0),4.054,.744,.532)
for x in [-27,-10]:board('cross',x,1.181,L+2.98,(1,0),2.497,.611,.364)
flush('Bilingual wayfinding')
level(P,-77.95,45.95,2.73,12.28,[(-77.96,2.73,45.96,12.28)],openings[3:],[3.793,5.74,11.624])
# rail wells, structural walls, insulated cable trunking
for k in [-1,1]:
 y=7.5+k*6.51
 box(-16,y,P-1.635,126.2,3.91,.44,deep)
 box(-16,y,P+4.949,126,3.933,.37,ink)
 box(-16,7.5+k*8.26,P+1.958,126,.285,7.22,steel)
 for j in range(8):box(-16,7.5+k*8.052,P+.074+j*.54,126,.124,.058,zinc)
 for off in [-.7175,.7175]:
  box(-16,y+off,P-1.187,126,.134,.22,zinc)
  box(-16,y+off,P-1.076,126,.084,.028,rim if 'rim' in globals() else zinc)
 for j in range(180):box(-78.7+j*.70,y,P-1.351,.227,2.558,.141,steel)
 # Screen door glass with kick plates, lock heads, waist band, safety decals and station fascias
 edge=7.5+k*4.636
 # Each 20 m car has four door centres. Fixed panes are separate from the sliding pairs.
 for q in [-77,45]:
  box(q,edge,P+2.165,1.988,.26,4.33,steel)
  box(q,edge-.157*k,P+1.287,1.154,.072,2.265,zinc)
  box(q+.436,edge-.198*k,P+1.25,.054,.04,.47,brass)
 for j in range(24):
  x=-73.5+j*5
  box(x,edge,P+3.43,4.99,.272,1.805,pearl)
  box(x,edge-k*.15,P+2.746,4.988,.042,.419,green)
  box(x,edge,P+.111,4.988,.157,.222,steel)
  box(x,edge,P+2.408,4.99,.157,.231,ink)
  for i in [-1,1]:
   for off,w in [(.426,.832),(1.676,1.598)]:
    dx=x+i*off
    box(dx,edge,P+1.229,w,.032,2.118,glass)
    box(dx,edge,P+1.126,w,.045,.114,alt)
    box(dx,edge,P+1.035,w,.044,.019,pearl)
    for a in [-1,1]:box(dx+a*(w*.5-.014),edge,P+1.248,.035,.104,2.218,zinc)
   box(x+i*.126,edge-.068*k,P+1.448,.038,.013,.182,safety)
   box(x+i*.834,edge-.09*k,P+2.399,.078,.019,.097,gold)
   # Guide the queue to either side of the landing, leaving the middle clear.
   y0=edge-k*1.39
   box(x+1.13*i,y0,P+.002,.052,.669,.004,green)
   box(x+1.429*i,y0+.32*k,P+.002,.646,.058,.004,green)
   for a in [-1,1]:box(x+1.432*i+.094*a,y0-.149*k,P+.003,.292,.069,.005,green,-k*a*.732)
   box(x+.119*i,y0,P+.003,.37,.075,.005,safety,k*i*.81)
  box(x+2.496,edge,P+1.256,.103,.18,2.453,steel)
  box(x,edge-.095*k,P+2.411,.208,.047,.042,pin)
  if j%2==0:
   pair('park',x,edge-.15*k,P+3.529,(0,-k),.85,ink)
   pair('track',x+.421,edge-.047*k,P+1.322,(0,-k),.138,pearl)
  else:
   box(x,edge-.153*k,P+3.496,3.82,.027,.051,green)
   for q in range(9):tube((x+.441*(q-4),edge-.17*k,P+3.496),(x+.441*(q-4),edge-.203*k,P+3.496),.105 if q==4 else .072,ruby if q==4 else green,16)
   for dx,label in [(-1.42,'west'),(0,'park'),(1.42,'next')]:pair(label,x+k*dx,edge-.172*k,P+3.825,(0,-k),.303,ink)
 box(-16,edge-k*.388,P+.002,123,.24,.004,steel)
 tactile(-77,edge-k*.829,45,edge-k*.829,P)
 for j in range(61):
  x=-76+j*2;box(x,edge-k*.502,P+.006,.439,.13,.004,safety)
 flush('Platform screens '+str(k))
for x in [-70,-62,-54,-46,-39,-18,4,12,20,28,36]:
 column(x,7.46,P)
 if x not in [-39,-18,4]:
  bench(x+3.217,7.42,P)
  box(x+.416,7.466,P+1.295,.17,.613,1.094,ruby)
  box(x+.513,7.466,P+1.391,.052,.476,.578,ink)
 for k in [-1,1]:
  pair('park',x,7.46+.448*k,P+1.641,(0,k),.303)
for x in [-61,-40,-18,4,24,40]:
 for y,face,key in [(5.09,(1,0),'south'),(10.98,(-1,0),'north')]:
  board(key,x,y,P+3.185,face,2.63,.757,.501)
  board('exit',x,y,P+3.185,(-face[0],0),2.63,.757,.501)
flush('B2 seats fire kit and signs')
group('Static six car consist')
# A stopped train on the north side. Platform doors and train doors are shut.
for j in range(6):
 x=-66+20*j;y=14.01
 box(x,y,P-.213,19.78,2.941,.433,ink);box(x,y,P+.012,19.68,2.891,.101,pave)
 box(x,y,P+2.962,19.871,2.943,.292,trainblue)
 for dx in [-7.47,7.47]:
  box(x+dx,y,P-.627,3.89,1.832,.422,black)
  for ax in [dx-1.14,dx+1.14]:
   tube((x+ax,y-1.06,P-.677),(x+ax,y+1.06,P-.677),.089,steel,10)
   for side in [-.7175,.7175]:tube((x+ax,y+side-.071,P-.677),(x+ax,y+side+.071,P-.677),.357,steel,24)
 for k in [-1,1]:
  y1=y+k*1.434
  box(x,y1,P+.41,19.8,.084,.821,trainblue)
  box(x,y1,P+.751,19.8,.107,.218,green)
  box(x,y1,P+2.544,19.8,.084,.527,trainblue)
  for i in [-2,-1,0,1,2]:
   q=x+i*5;side=-1 if i==2 else 1
   for n in ([side] if abs(i)==2 else [-1,1]):
    box(q+n*.852,y1,P+1.546,1.474,.053,1.466,nightglass)
    box(q+n*1.632,y1,P+1.549,.112,.102,1.469,trainblue)
    box(q+n*.046,y1,P+1.544,.092,.094,1.469,trainblue)
  for tx in [-7.5,-2.5,2.5,7.5]:
   for i in [-1,1]:
    xx=x+tx+i*.394
    box(xx,y1+.067*k,P+1.193,.765,.04,2.365,zinc)
    box(xx,y1+.102*k,P+1.571,.602,.039,1.121,nightglass)
    box(xx,y1+.11*k,P+.751,.758,.039,.212,green)
  for a in [-5,0,5]:
   box(x+a,y+1.061*k,P+.536,2.89,.479,.087,azure)
   box(x+a,y+1.267*k,P+.848,2.89,.084,.643,azure)
   for i in [-1,1]:post(x+a+i*1.458,y+.847*k,P+.113,2.611,.029,zinc)
  box(x,y+.798*k,P+2.733,19.614,.213,.075,glo)
  box(x+k*9.832,y,P+1.476,.12,2.842,2.806,pearl)
 for a in [-7.5,-2.5,2.5,7.5]:light(x+a,y,P+2.622,4.2,.92,121,(.76,.894,1))
 box(x+9.981,y,P+1.496,.157,2.687,2.767,black)
 flush('Train '+str(j+1))
# Explicitly close the tunnel and suspended ceiling between screen bays.
for x in [-79.0,47.0]:
 for y in [.99,14.01]:box(x,y,P+1.78,.203,4.18,6.48,black)
for y in [2.72,12.28]:box(-16,y,P+5.13,124,.311,1.826,ink)
flush('Service soffits')
cams=[
 ('Concourse',(-16.12,1.074,L+1.53),(-19.223,6.405,L+1.642),19,.04),
 ('Landing',(-40.151,9.363,P+1.53),(-47.118,11.95,P+1.354),21,.035),
 ('Overlook',(-38.393,11.06,P+1.53),(-49.43,9.641,P+1.691),20,.064),
 ('Gate',(-23.263,2.331,L+1.53),(-17.868,5.492,L+1.57),21,.04),
 ('Island',(-39.87,5.16,P+1.53),(-20.097,5.842,P+1.811),21,.086),
 ('Platform',(-44.299,9.64,P+1.53),(-50.185,11.38,P+1.792),20,.04),
 ('Transfer',(-18.04,9.147,L+1.53),(-24.84,8.495,L+.286),19,.018),
 ('Passage',(-34.936,3.035,L+1.53),(-27.128,2.235,L+1.472),20,.067),
 ('Stairs',(-40.133,3.468,L+1.53),(-47.23,3.306,L+3.433),20,.018),
 ('Upper',(-20.25,8.06,L+1.53),(-29.93,8.231,P+2.367),19,.035)]
cameras(cams)
save()
