from pathlib import Path
exec((Path(__file__).parent/'Workshop.py').read_text())
for k in ['Inventory','ShelfCards','Wear','RearPanels']:prop(k)
for o in list(s.objects):
 if any(o.name.startswith('SM_KOD_B03_'+t) for t in ('Boiler','Tin','Sealer','CupStack','CupRack','Printer','Register')):b.data.objects.remove(o,do_unlink=True)
for k in ['Orders','Dial','Water']:M['UI'+k]=b.data.materials['M_B03_'+k]
M['lit']=b.data.materials['M_B03_LED']
for k in ['Oak','Wall','Jade','Pine','Green','Fabric']:
 m=b.data.materials['M_B03_'+k]
 if k=='Oak':oak(m,1.14)
 elif k not in ['Wall','Fabric']:surface(m,39,.13,.28,.00072)
def ui(k,x,y,z,w,h):
 geom([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],[(0,1,2,3)],'UI'+k)
def feet(w,d,yo=0):
 for x in [2.7,w-2.7]:
  for y in [yo+3,d-3]:
   lat('rubber',x,y,0,[(1.6,0),(1.8,.18),(1.7,1.1),(1.53,1.2)],24)
def louvre(x,y,z,n,l):
 for j in range(n):
  box('rubber',x,y,z+1.1*j,.13,l,.52)
  box('nickel',x-.05,y,z+.47+1.1*j,.24,l,.14)
# Film sealer: detachable front cup carriage with an open socket, ball rails and rubber rollers
feet(29,36)
box('iron',0,0,1.2,29,36,2.7,1.6)
box('nickel',.14,.17,3.9,28.72,35.66,.49,1.41)
box('iron',.15,24,4.39,28.7,11.9,38,1.35)
for x in [0,26]:
 box('nickel',x,7,4.39,3,23,28,.85)
 box('dark',x+.14,6.78,4.4,2.69,.36,23,.7,True)
 for h in (6.1,25.4):screw(x+1.5,6.71,h,.4)
for x in [4,25]:
 box('dark',x-1.08,1.1,4.38,2.16,22.9,2,.31)
 disc('nickel',x,1,5.2,.56,23,'y')
 box('nickel',x-1.12,3,5.11,2.24,6,1.83,.32)
for x in (6,23):
 disc('nickel',x,21,4.4,.64,24)
 for h in [4.4,24.6]:disc('dark',x,21,h,1.27,2.72)
box('iron',2,.9,6.9,25,1.8,2,.32)
box('rubber',8,-.2,6.66,13,2.24,1.91,.84,True)
for x in [3.4,25.5]:screw(x,.8,7.8)
lat('nickel',14.5,11.5,6,[(7.6,0),(8,.28),(8.1,1.35),(8.5,1.5),(8.45,2.1),(7.33,2.16),(7,1.7),(6.24,.51),(6.26,.05)],64,cap=False)
tor('rubber',14.5,11.5,8.18,6.69,.43,n=72)
disc('dark',14.5,11.5,4.41,6.6,.08)
lat('iron',14.5,12,23,[(7.12,0),(7.5,.32),(7.76,1.3),(8.52,1.62),(8.64,2.3),(8.2,2.56),(8.22,4.7)],64)
tor('nickel',14.5,12,24.7,8.47,.24)
box('dark',.32,3,27.36,28.36,32.55,.65,1.5)
box('enamel',-.04,2.59,28,29.08,33.4,16,2.02,True,9)
box('iron',1.1,2.04,29.57,26.8,.76,12.64,1.71,True)
box('tea',1.35,1.91,29.83,26.3,.24,12.12,1.55,True)
box('rubber',2.72,1.57,32.3,12.99,.64,6.25,.72,True)
ui('Dial',3.16,1.54,32.99,12,5)
for x,k in [(19.4,'lit'),(24.37,'rust')]:
 disc('rubber',x,1.27,35.62,1.91,.71,'y')
 tor('nickel',x,1.21,35.62,1.71,.21,'y',36)
 lat(k,x,.61,35.62,[(1.22,0),(1.44,.22),(1.44,.79)],40,'y')
for x in (5,7.9,10.8,13.7):box('iron',x-1,1.44,30.79,2,.5,.97,.34,True)
for x in (2.42,26.6):
 for z in (31,40.51):screw(x,1.94,z,.29)
for y in [10,28]:
 for x in (4.45,23.35):
  box('iron',x,y-2,44,1.2,4,11,.38)
  disc('iron',x,y,54,2.45,1.2,'x')
 disc('nickel',1.45,y,54,.8,26,'x')
 disc('paper',6,y,54,7.49,17,'x',64)
 for x in [5.63,23.02]:
  disc('dark',x,y,54,7.92,.31,'x',64)
  tor('nickel',x,y,54,6.29,.14,'x',56)
  for j in range(6):
   t=pi*j/3;disc('iron',x-.06,y+cos(t)*4.36,54+sin(t)*4.36,1.29,.48,'x',18)
 box('paper',6.35,y-7.44,44,16.3,.032,10)
 disc('rubber',6,y-6.68,45.56,.73,16.99,'x')
 disc('iron',1.15,y,54,1.4,1.6,'x')
louvre(28.97,10,30,8,14)
box('rubber',23,35.9,8,4,.41,3,.41,True)
install('Press',(176,397,98),.064)
# hot water boiler and spill tray
feet(35,35,7)
box('iron',0,6.8,1.2,35,28.2,3.6,1.36)
box('nickel',0,7.1,4.8,35,27.9,51.8,1.86)
box('rubber',.43,7.52,56.55,34.1,27,.55,1.1)
box('dark',0,7,57,35,28,2,1.88)
box('iron',.8,6.06,42.46,33.4,1.35,12.6,1.25,True)
box('rubber',1.2,5.93,42.87,32.6,.31,11.8,1,True)
ui('Water',11,5.87,46,13,5)
for x in (6,29):tor('nickel',x,5.75,48.5,1.55,.12,'y')
box('rubber',1,0,1.4,33,8,2.31,1.28)
for i in range(20):box('nickel',1.72+i*1.6,.7,3.69,1.19,5.81,.32,.39)
for x in (9,26):
 for y,rr,d,k in [(6.52,3.15,.57,'dark'),(6.12,2.53,.46,'nickel'),(1.8,1.5,4.5,'nickel')]:disc(k,x,y,31,rr,d,'y')
 lat('nickel',x,2.3,26,[(1.24,0),(1.29,.32),(1,1),(1,3),(1.82,3.5),(1.85,6.44),(1.5,7)],44)
 tor('rubber',x,2.3,27.25,1,.19)
 disc('rubber',x,2.3,32.9,1.46,2.65)
 box('rust' if x==9 else 'dark',x-1.64,.54,35.26,3.28,5,2.12,1.34)
louvre(-.08,14,9,11,14)
box('dark',-.24,26,5,.4,5,3)
install('Boiler',(124,384,98),.072)
# P13 receipt display and swivelling pedestal
box('rubber',0,0,0,30,20,.8,2.68)
box('iron',.07,.07,.8,29.86,19.86,.78,2.65)
lat('dark',15,12,1.58,[(6,0),(6.4,.24),(6,1),(4.51,1.8),(3.74,3),(3.58,11.7)],48)
disc('nickel',8,11,13.5,2.62,14,'x')
box('iron',0,6,11,30,3,16,1.14,True,9)
box('rubber',.15,5.74,11.15,29.7,.39,15.7,1.06,True,9)
ui('Orders',1,5.7,12,28,14)
for x in [2.42,3.11,3.8]:disc('jade',x,5.68,11.53,.105,.08,'y',16)
for j in range(15):box('dark',5.5+1.34*j,8.93,22.6,.45,.19,3,.21,True)
tube('rubber',[(18,14,1),(17,18,1.24),(25,21,.4),(32,19,.38),(36,16,.38),(40,16,2.41)],.32,8,10)
reg=install('Register',(320,400,98),.067)
reg.name='SM_KOD_B03_Register_v04'
box('rubber',0,0,0,15,19,1.08,1.6)
box('dark',0,.03,1.08,15,18.9,9.64,1.65)
box('rubber',.21,.23,10.72,14.58,18.54,1.84,1.18)
box('iron',.47,.49,12.57,14,17.28,.47,.85)
box('rubber',1,6,13,13,1.47,.5,.38)
for x in [2,2.6,3.2]:disc('lit' if x==2 else 'rubber',x,0,8,.149,.11,'y',12)
# curved receipt, abstract printed rules
path=cat([(6.4,13.26),(6.4,15.84),(7.33,17.74),(9,19.22),(9.5,21.37)],5)
verts=[(x,y,z) for y,z in path for x in (3,12)]
geom(verts,[(i,i+1,i+3,i+2) for i in range(0,len(verts)-2,2)],'paper',True)
for j in [3,5,6,7,9,11,12,13,14,17]:
 y,z=path[j];Y,Z=path[j+1];w=rng(7,11)
 geom([(x,v-.035,h) for x,v,h in [(3.7,y,z),(w,y,z),(w,y+.24*(Y-y),z+.24*(Z-z)),(3.7,y+.24*(Y-y),z+.24*(Z-z))]],[(0,1,2,3)],'burnish')
install('Printer',(359,410,98),.07)
# Cup magazine with two wire cradles
box('iron',0,0,0,15,31,1.64,1.42)
for y in [8,23]:
 disc('rubber',7.5,y,1.63,5.65,.52)
 for i in range(4):
  a=pi/2*i+pi/4;X=7.5+cos(a)*5.8;Y=y+sin(a)*5.8
  disc('nickel',X,Y,1.6,.25,16,n=16)
 for h in [2,9,17.48]:tor('nickel',7.5,y,h,5.8,.25)
install('Magazine',(160,405,98),.044)
def merch(k,x,y,z,rot=0):return put(k,x,y,z,rot,'Stock','Inventory')
for count in (7,15):
 lat('paper',0,0,0,[(3.3,0),(3.48,.34),(4.55,13),(4.55,13.8)],48)
 lat('tea',0,0,0,[(3.77,3.8),(4.31,9.98)],48,cap=False)
 disc('rope',0,-4.22,7.3,1.5,.39,'y',24)
 for j in range(count):
  z=13.8+1.16*j
  if j:lat('paper',0,0,z,[(4.42,-1.15),(4.62,0)],40,cap=False)
  tor('paper',0,0,z,4.63,.24,n=44)
 lat('linen',0,0,z,[(4.48,0),(3.3,-13)],48,cap=False)
 disc('paper',0,0,z-13,3.31,.04)
 make('Stack'+str(count))
merch('Stack7',167.5,413,100.15,-10);merch('Stack15',167.5,428,100.15,13)
# Graphic sleeves follow curved walls. Print and seal are separate materials.
def band(k,r,z,w,h):
 verts=[]
 for i in range(23):
  t=w*(i/22-.5)/r
  for a in (z,z+h):verts.append((r*sin(t),-r*cos(t),a))
 geom(verts,[(i,i+2,i+3,i+1) for i in range(0,44,2)],k,True)
def label(r,z,h,k):
 band('linen',r,z,1.6*r,h)
 band(k,r+.028,z+.44,1.43*r,.24)
 for j in range(3):band('rope',r+.022,z+1.25+j*.5,[.67,.82,.58][j]*r,.15)
 disc(k,0,-r-.08,z+h*.66,1.34,.38,'y')
 disc('yellow',0,-r-.12,z+h*.68,.76,.08,'y')
for k,colr,H in [('Jasmine','pine',22),('Oolong','earth',16.2)]:
 lat(colr,0,0,0,[(6.68,0),(7.3,.44),(7.42,1),(7.42,H-2),(7.18,H-1)],56)
 lat('brass',0,0,H-1,[(7.4,-1),(7.63,-.9),(7.63,1.08),(7.55,1.26),(7.2,1.29),(6.94,.88),(6.65,.84)],56)
 for z in (.4,H-2.3,H-.1):tor('brass',0,0,z,7.44,.16)
 label(7.46,H*.27,8.6,colr)
 make(k)
for k,colr,h in [('TeaJar','leaf2',15),('FruitJar','earth',9)]:
 lat('pure',0,0,0,[(6,0),(7,.58),(7.1,1),(7.1,16),(6.9,17),(5.9,18),(5.9,19.7),(5.55,19.7),(5.55,17.9),(6.7,16.2),(6.7,1.31),(6.31,.78)],56)
 lat('edge',0,0,19.6,[(5.48,-1.5),(5.5,.36),(6.42,.48),(6.62,.76),(6.62,2.24),(6.29,2.57)],48)
 for z in [17.96,20.6]:tor('nickel',0,0,z,6,.15)
 tube('nickel',[(-2,-5.99,20.5),(-1.72,-7.29,18.32),(-1.5,-7.4,16.66),(1.5,-7.4,16.66),(1.72,-7.29,18.32),(2,-5.99,20.5)],.157,4,8)
 box('nickel',-.84,-7.51,15,1.68,.28,3,.4,True)
 lat(colr,0,0,.8,[(6.33,0),(6.47,h-1.3),(6,h-.31)],44,wave=.16)
 for j in range(93):
  a=j*2.4;r=5.8*sqrt(j/94)
  lat(random.choice([colr,colr,'stem','kraft']),r*cos(a),r*sin(a),h+.5,[(.5,-.38),(.7,0),(.42,rng(.35,1.05))],7,wave=.12)
 label(7.15,4,8.5,colr);make(k)
# Crimped tea bags with folded gussets, softened creases, and a small spring clip
for q,(k,colr) in enumerate([('Pouch','kraft'),('Refill','paper')]):
 rows=[]
 for z,a,d in [(0,7,4.21),(.38,7.74,5.3),(2,7.42,5.5),(6,7.9,5.38),(11,7.75,4.88),(15,7.41,4.73),(20,7.95,2.13),(23,8.21,.38),(24,8.2,.36),(24.4,8.2,.45),(25.9,8,.42)]:
  row=[]
  for i in range(44):
   t=i*pi/22;u=cos(t);v=sin(t)
   x=a*math.copysign(abs(u)**.46,u)+.32*sin(.25*z+q)
   y=d*math.copysign(abs(v)**.45,v)+min(d/6,1)*(.33*sin(9*t+z*.6+q)+.22*cos(6*t-z*.33))+.44*sin(z*.29)
   row.append((x,y,z+(.19*cos(4*t+q)+.27*u) if z>0 else z))
  rows.append(row)
 rings(rows,colr)
 box('earth' if q else 'pine',-4.86,-6,5.5,9.8,1.85,9.02,.74,True)
 disc('linen',0,-6.12,11.4,1.65,.18,'y')
 for z in [7,7.62,8.18]:box('linen',-2.3,-6.13,z,4.6,.24,.16)
 box('dark',.6,-.91,24,4.2,2,2.31,.42,True)
 tube('nickel',[(1,-.89,25.39),(1.5,-1.22,26.6),(1.3,-1.6,28.35),(4,-1.6,28.35),(3.83,-1.22,26.6),(4.29,-.89,25.39)],.134)
 make(k)
# Syrup pumps with different fill levels
for k,h,t in [('Honey',17,'amber'),('Citrus',11,'pure')]:
 lat(t,0,0,0,[(4.25,0),(4.91,.43),(5,1.32),(5,18.3),(4.61,20.28),(1.98,22.14),(1.89,23.8),(1.55,23.8),(1.49,22),(4.14,19.9),(4.58,18),(4.66,1.1),(3.5,.81)],48)
 disc('yellow' if h==11 else 'rust',0,0,1,4.54,h)
 disc('dark',0,0,22.8,2.24,2.42);tor('nickel',0,0,23.19,2.2,.13)
 disc('nickel',0,0,25,.81,3.7);disc('rubber',0,0,28.36,1.73,1.71)
 tube('dark',[(0,0,29.47),(0,-4.5,29.14),(0,-6,28.73),(0,-6.49,27.24)],.55)
 label(5.04,5.36,9.1,'pine');make(k)
# Stock is set back for depth, with varied amounts of negative space
arr=[
 [('Pouch',14,23),('Refill',34,24),('Pouch',55,20),('Oolong',83,14)],
 [('TeaJar',13,11),('FruitJar',26,26),('TeaJar',34,10),('Jasmine',61,22),('Oolong',82,23),('Honey',75,9)],
 [('Jasmine',14,17),('Oolong',33,18),('Jasmine',47,27),('FruitJar',75,25),('TeaJar',85,11)],
 [('Honey',14,22),('Honey',27,17),('Citrus',40,21),('Refill',70,20),('Refill',87,18)],
 [('Pouch',16,23),('Refill',37,24),('Pouch',57,22),('TeaJar',84,17)],
 [('FruitJar',14,16),('TeaJar',27,26),('FruitJar',34,9),('Oolong',58,18),('Honey',76,23),('Citrus',89,20)]]
woodtag()
for i,row in enumerate(arr):
 x=200+i//3*100;z=59+49*(i%3)
 for k,u,v in row:merch(k,x+u,560+v,z,rng(-18,21))
 for u in ([29,66] if i%2==0 else [56]):put('CardStand',x+u,560.71,z,rng(-4,4),'Shelf tickets','ShelfCards')
for z in (59,108,157,210):
 for x in (4,96):
  box('burnish',x-.58,4,z-9,1.16,23,4)
  screw(x,3.88,z-7.42)
 for x in (1.5,98.5):screw(x,-.02,z-2.5,.47)
 box('brass',4,-.43,z-3.21,92,.44,.52,.11,True)
 box('lit',6,.9,z-5.54,88,1.33,.54)
make('Rail',.035)
for base,top in [(13,54),(59,103),(108,152),(157,205)]:box('post',3.1,38.11,base,93.8,.72,top-base)
for x in [4,92]:
 for base,top in [(13,54),(59,103),(108,152),(157,205)]:box('edge',x,38.83,base,4,.13,top-base)
make('Panel',.04)
for x in (200,300):
 put('Rail',x,560,0);put('Panel',x,560,0,0,'Rear panels','RearPanels')
 for z in [101,150,203]:
  light('Under shelf',(x+50,560,z),(x+50,583,z-27),.81,.05,3.7,(1,.78,.49))
# Small bar tools on an oak caddy
box('edge',-15,-11,0,30,22,.85,2.35)
for i in [-1,1]:
 box('oak',14.47*i-.49,-10.65,.85,.98,21.30,1.26,.45)
 box('oak',-14,10.47*i-.5,.85,28,1,1.26,.35)
install('Caddy',(299,411,98),.074,rot=-8)
lat('celadon',0,0,0,[(4.4,0),(5.1,.32),(5.3,12.32),(5.25,12.74),(4.84,12.74),(4.77,12.26),(4.61,.92)],56,wave=.05)
tor('brass',0,0,12.41,5.32,.081)
for j in range(8):
 a=2.39*j;u=cos(a);v=sin(a);h=rng(18,25)
 tube('birch' if j%3 else 'nickel',[(u*.96,v,.89),(u*2.95,v*2.95,11.4),(u*6.1,v*6.1,h)],.34,6)
 if j%3==0:lat('nickel',6.1*u,6.1*v,h-.5,[(.37,0),(.72,.48),(.64,1.89),(.46,2.3)],24)
 else:disc('edge',6.1*u,6.1*v,h-.2,.414,.33,n=18)
make('Tools');merch('Tools',292,412,98.85,13);merch('Citrus',305.8,409.82,98.85,-34)
cloth('BarCloth',19,22,11);merch('BarCloth',112,369.76,98)
# A trailing herb and two personal tea cups break up the repeated furniture.
lat('oxide',0,0,0,[(5.64,0),(6.02,.57),(7.61,10),(7.91,10.42),(7.89,12.76),(7.39,13),(6.89,12.93),(6.88,11.08),(6,10.71)],48,wave=.1)
disc('stem',0,0,10.91,6.89,.24)
tor('glaze',0,0,11.53,7.89,.135);make('Pot')
botanical('Herb',6,26,13,11,.67)
for x,y,z,a,sc in [(388,395,98,19,.65),(89,116,74,60,.55),(219,574,210,20,.52)]:
 for k in ['Pot','Herb']:put(k,x,y,z,a,'Stock','Inventory',sc)
lat('glaze',0,0,0,[(3.44,0),(3.91,.56),(4.4,7),(4.2,7.21),(3.94,7.01),(3.49,.95)],48,wave=.068)
tor('celadon',0,0,6.63,4.33,.14)
tube('glaze',[(4,0,6),(6.91,0,6.15),(7.41,0,4.31),(6.38,0,2.49),(3.83,0,2)],.55)
make('HouseCup')
merch('HouseCup',113,78,74,54);merch('HouseCup',98,283,74,191)
trace_mat();scuffs('FloorRub')
for x,y in [(133,476),(184,498),(289,477),(237,308),(332,346),(307,67)]:put('FloorRub',x,y,.022,rng(0,164),'Wear','Wear',rng(.52,1.26))
for o in list(s.objects):
 if o.type=='LIGHT' and o.name.startswith(('S03_Interior_Panel','S03_Sun_')):
  for dr in o.data.animation_data.drivers:dr.driver.expression='('+dr.driver.expression+')*.66'
light('Key',(55,329,237),(205,412,126),.87,1.47,117,(.91,.96,1))
light('Bounce',(378,502,219),(145,398,97),.5,1.22,65,(1,.81,.58))
camera('Work',(125,287,150),(169,406,128),34)
camera('BackDoor',(105,586,153),(209,438,117),27)
s.camera=s.objects['Eye | 2']
# Service side, connections return to the original rear socket rail
for j,(x,y,z,px) in enumerate([(134,419,105,123.75),(201,433,106,193.75)]):
 box('iron',x-1.63,y-.16,z-1.85,3.26,1.26,3.7,.42,True)
 disc('rubber',x,y+.82,z,.92,1.5,'y')
 tube('rubber',[(x,y+2,z),(x,y+3,z-.53),(x-.54,y+5,100.45),(x-2.2,max(437,y+5.8),98.84),(x-3,440.76,97.64),(px+.4,444.54,92),(px,446,84),(px,443.1,81.72)],.43,7,10)
 box('rubber',px-2,439.61,79.6,4,3.74,4.18,.84,True)
 for a in range(4):disc('iron',px,443+a*.31,81.72,.79-.07*a,.24,'y')
for x,y,w in [(126,419.04,30),(178,433.01,25)]:
 box('iron',x,y,113,w,.13,20,1.52,True)
 box('dark',x+.36,y+.11,113.36,w-.72,.24,19.28,1.44,True)
 for a in range(10):
  box('rubber',x+3.41,y+.36,115.8+a*1.26,w-6.82,.45,.69,.25,True)
  box('iron',x+3.34,y+.81,116.28+a*1.26,w-6.68,.24,.27,.13,True)
 for u in (x+1.61,x+w-1.61):
  for v in (114.7,131.32):disc('nickel',u,y+.36,v,.32,.095,'y',16)
 box('linen',x+2,y+.39,129.18,7,.03,2,.14,True)
 for i in range(12):box('ink',x+2.52+i*.48,y+.43,129.49,rng(.06,.34),.035,1.31)
install('ServiceKit',(0,0,0),.047)
# Counter edge: separated grain, lip and restrained rub marks
for x in [100,200,300]:
 if x==100:
  box('burnish',.02,-.23,0,99.96,.32,.74,.23,True)
  box('brass',.15,-.35,.62,99.7,.49,.11)
  make('Inlay',.044)
 put('Inlay',x,370,95.1)
for dx in [151,204,299,317]:put('FloorRub',dx,378,98.015,rng(-6,9),'Wear','Wear',.34)
# Fibre cushions with a sewn edge and compression creases
for k,cl in [('Cushion','pine'),('LinenPad','linen')]:
 rows=[]
 for i in range(35):
  z=i/34
  row=[]
  for j in range(72):
   t=2*pi*j/72;v=sin(t);u=cos(t)
   swell=pow(max(.0001,sin(z*pi)),.36)
   x=math.copysign(abs(u)**.69,u)*(1.2+6.2*swell)+3.7-5*z
   y=math.copysign(abs(v)**.54,v)*(16.6+2*sin(z*pi))
   x+=.42*cos(y*2.11+z*9)*abs(u)*(1-swell)+.86*sin(3*t+z)*swell
   row.append((x,y,34*z+abs(v)**7*z**5*1.85))
  rows.append(row)
 rings(rows,cl)
 border=[rows[i][18] for i in range(35)]+[(rows[-1][a][0],rows[-1][a][1],rows[-1][a][2]) for a in range(21,54,3)]+[rows[i][54] for i in range(34,-1,-1)]
 tube('rope',border,.18,2,6)
 make(k)
merch('Cushion',24,208,45,-2);merch('LinenPad',25,319,45,9);merch('LinenPad',24,131,45,-3)
# Original botanical relief framed against the wall
for j in [0,1]:
 box('edge',-24,-1.89,0,48,1.89,67,.8,True)
 box('linen' if not j else 'tea',-22.51,-2.1,1.5,45,.25,64,.55,True)
 disc('yellow' if j else 'earth',(-1)**j*6,-2.21,43,13.2,.11,'y',72)
 for t in range(3):
  x0=rng(-13,13);z0=rng(6,13)
  vec=cat([(x0,-2.45,z0),(x0+2,-2.56,21),(rng(-12,12),-2.68,rng(29,42)),(rng(-10,10),-2.71,rng(46,59))],4)
  tube('brass',vec,(.3,.07),2,7)
  for i in [2,4,6,8,10]:
   x,y,z=vec[i];l=(-1 if i%4 else 1)*rng(4.3,8.65)
   pts=[]
   for q in range(14):
    u=q/13
    for a in (-1,1):
     pts.append((x+l*u,y-.052*t,z+u*4.7+a*2.13*(sin(u*pi)**.86+.01)))
   geom(pts,[(i,i+1,i+3,i+2) for i in range(0,26,2)],['pine','jade','tea','leaf2'][i//2%4] if not j else ['glaze','celadon','jade'][t],True)
 for x in (-22.89,22.89):box('brass',x-.35,-2.43,.99,.7,.57,65)
 install('Relief'+str(j),(399.7,274+58*j,137+8*j),.038,rot=-90)
# A few irregular hanging vines on the exposed shelf end
for i in range(4):
 p=[(0,0,0),(-4-i,-5,3),(-5-2*i,-12,1),(-3-3*i,-16,-6),(-3.7-3*i,-17,-9-i*6),(-4.5-3*i,-17,-17-i*6)]
 tube('stem',p,(.18,.074),6,7);pos=cat(p,6)
 for n in range(8,30,2):
  u=1 if n%4 else -1
  leaf(random.choice(['leaf2','leaf','leaf3']),pos[n],pos[n]+V((u*rng(2.7,6),rng(-2.7,-1),-rng(1,5))),rng(1.28,2.53),1.55,1.24)
make('Cascade');merch('Cascade',219,574,216,0)
# Use shared bitmaps for the two heaviest surface maps. All B01 layers remain packed.
for im in b.data.images:
 if im.name in ('B_SH003_v01_Stone.png','B_SH003_v01_Tile.png') and im.packed_file:
  Path('Materials',im.name).write_bytes(im.packed_file.data);im.unpack(method='REMOVE');im.filepath='//Materials/'+im.name
s.view_settings.exposure=-1.79
camera('Shelf',(173,451,150),(263,580,142),38)
save()
