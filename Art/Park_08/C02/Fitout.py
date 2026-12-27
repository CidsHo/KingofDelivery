group('05 Bookcases')
for i in range(5):
 y=1.979+i*1.113
 bay(.285,y,pi/2,i);bay(7.715,y,-pi/2,i+5)
for i in range(2):
 for j,side in enumerate([-1,1]):bay(4+side*(2.12+i*1.111),7.508,0,10+2*i+j)
group('06 Window displays')
def display(x,k):
 box('Inset toe',x,.894,.11,1.82,.782,.22,char,.004)
 box('Display cabinet',x,.894,.449,1.911,.855,.521,veneer,.009)
 for j in range(3):
  box('Back drawer',x+(j-1)*.632,1.33,.449,.626,.019,.504,maple,.004)
  box('Recess',x+(j-1)*.632,1.342,.62,.179,.015,.021,bronze)
 box('Window top',x,.884,.733,1.965,.921,.047,ecru,.009)
 # Suspended screen-printed art card framed by slender brass cable.
 for j in [-1,1]:
  rod('Hanging wire',(x+.364*j,1.232,2.706),(x+.364*j,1.232,3.514),.0047,bronze)
 o=bookface(7 if not k else 3,x,1.232,1.297,1.417);o.scale.y=.183
 box('Print hanger',x,1.232,2.723,1.041,.045,.028,bronze,.003)
 box('Print weight',x,1.232,1.294,1.041,.038,.02,bronze,.003)
 for j in range(3):
  u=x+(j-1)*.58
  if j==2 and k==1:indoor_tree(u,.88,.757,.138,.787);continue
  h=pile(u,.551,.757,[4,8,2][(j+k)%3],.395)
  box('Book stand',u,.781,h+.075,.095,.073,.15,bronze,.002)
  bookface(1+j+k*4,u,.712,h,.401,.069*(1-j)).rotation_euler.x=-.12
for j,x in enumerate([1.485,6.515]):display(x,j)
group('07 Islands')
# A low new releases table flanks the unobstructed entry axis.
def island(x,y,k):
 box('Island kick',x,y,.095,1.098,1.612,.19,char,.01)
 box('Cabinet',x,y,.48,1.228,1.768,.682,pine if k==0 else clay,.014)
 for j in range(4):
  yy=y+(j-1.5)*.432;side=1-2*k
  box('Ribbed door',x+side*.624,yy,.48,.021,.426,.653,veneer,.005)
  box('Catch',x+side*.64,yy,.662,.015,.086,.016,bronze,.002)
 box('Display slab',x,y,.84,1.31,1.871,.064,maple,.015)
 box('Central riser',x,y+.109,.952,.638,.691,.16,ecru,.007)
 for j in range(4):
  for i in range(3):
   if j in [1,2] and i==1:continue
   xx=x+(i-1)*.461;yy=y-.867+j*.453
   h=pile(xx,yy,.872,[3,5,1,4][(j+i+k*3)%4],.361)
   if j==3 and i!=2:
    box('Acrylic rest',xx,yy+.152,h+.084,.084,.098,.168,bronze,.003)
    bookface(3+j+k+i*2,xx,yy+.071,h,.364).rotation_euler.x=-.156
 for j in [-1,1]:
  xx=x+j*.152
  high=pile(xx,y-.133,1.032,3+k*3-(j+1)//2,.411)
  box('Book wedge',xx,y+.094,high+.065,.143,.046,.13,char,.003)
  bookface(5+j*2+k,xx,y+.033,high,.412,.099*j).rotation_euler.x=-.14
 for j in range(17):
  box('Knocked edge',x+U(-.48,.48),y-.936,.843,U(.01,.072),.0018,U(.001,.0036),patina)
for i,x in enumerate([1.925,6.075]):island(x,3.54,i)
group('08 Cash desk')
# Open staff route behind the counter. A 34 x 22 x 45 cm delivery envelope stays empty at (3.95,5.30).
box('Counter toe',4,5.577,.094,2.765,.651,.188,char,.008)
box('Counter body',4,5.577,.498,2.838,.723,.831,walnut,.011)
for j in range(49):
 box('Counter rib',4+(j-24)*.057,5.189,.506,.039,.056,.788,veneer,.004)
box('Inset rail',4,5.16,.829,2.824,.016,.021,bronze,.002)
box('Counter',4,5.571,.946,2.961,.868,.068,ecru,.012)
for j in [-1,1]:
 box('Wrap cheek',4+1.432*j,5.573,.488,.068,.779,.871,stone,.007)
# Reader display, POS keyboard and loose receipts.
box('Monitor foot',4.853,5.595,.994,.28,.217,.028,char,.005)
box('Display support',4.853,5.568,1.118,.063,.068,.26,bronze,.003)
box('POS case',4.853,5.543,1.314,.568,.066,.346,char,.015)
box('Screen',4.853,5.58,1.313,.525,.009,.304,book[9])
box('Monitor vent',4.853,5.506,1.345,.225,.013,.062,ink,.003)
for i in range(9):
 box('Air slot',4.853+(i-4)*.021,5.499,1.343,.008,.002,.049,char)
box('Keypad',4.853,5.806,1.001,.432,.148,.042,char,.003)
box('Reader',4.58,5.289,1.044,.183,.165,.128,char,.01)
box('Pinpad',4.58,5.289,1.111,.156,.127,.011,book[8],.002)
for j in range(3):
 for i in range(3):box('Key',4.58+.039*(i-1),5.241+j*.026,1.12,.027,.018,.007,milk,.001)
arc('Card reader cable',[(4.666,5.289,1.022),(4.721,5.32,.985),(4.707,5.469,.987),(4.799,5.516,.998)],.004,char)
box('Receipt printer',5.21,5.738,1.061,.134,.184,.162,char,.009)
box('Receipt slot',5.21,5.764,1.142,.105,.038,.004,ink)
box('Day sheet',5.21,5.784,1.176,.081,.004,.076,milk).rotation_euler.x=-.45
for j in range(3):box('Receipt',4.298,5.537,.981+j*.001,.078,.176,.0009,milk,0,.31+j*.24)
rod('Pen',(4.251,5.3,.986),(4.393,5.343,.986),.005,clay)
# A folded paper bag with two kraft handles and a removable emblem.
for x,y in [(3.1,5.632),(3.431,5.648)]:
 for j in [-1,1]:
  box('Kraft panel',x,y+j*.066,1.175,.299,.003,.39,kraft)
  box('Kraft gusset',x+j*.148,y,1.174,.003,.133,.388,kraft)
  arc('Twine',[(x-.071,y+j*.069,1.342),(x-.052,y+j*.073,1.459),(x+.045,y+j*.075,1.468),(x+.071,y+j*.068,1.342)],.005,walnut)
 seal(x,y-.077,1.182,.154,False)
pile(3.156,5.211,.98,3,.286)
# Mug and partial stain.
tube('Ceramic mug',3.614,5.752,1.032,.043,.104,plaster,.047,.002)
tube('Tea',3.614,5.752,1.084,.042,.002,walnut)
arc('Handle',[(3.571,5.752,1.068),(3.527,5.752,1.041),(3.571,5.752,1.009)],.006,plaster)
arc('Tea ring',[(3.622+.046*cos(i*.224),5.562+.046*sin(i*.224),.9807) for i in range(23)],.0007,rub)
# Reading lamps over the desk.
for x in [3.098,4.,4.902]:
 rod('Drop cord',(x,5.493,4.193),(x,5.493,2.562),.004,char)
 tube('Socket',x,5.493,2.662,.044,.185,bronze,k=24)
 tube('Bent shade',x,5.493,2.502,.235,.189,pine,.072,.005,36)
 tube('Brass band',x,5.493,2.398,.235,.019,bronze,k=36)
 tube('Frosted glass',x,5.493,2.377,.174,.035,bulb,.214,.006,36)
area('Checkout pendants',4,5.493,2.341,2.197,.389,85)
group('09 Back stock')
box('Panel wall',4,7.611,1.459,3.087,.157,2.918,stone,.002)
seal(4,7.489,1.936,1.294,False)
for j in [-1,1]:
 for i in range(5):
  box('Pilaster',4+j*(1.097+i*.091),7.493,1.459,.057,.105,2.917,veneer,.003)
box('Supply cabinet',4,7.232,.458,2.864,.486,.916,maple,.006)
box('Back desk',4,7.225,.938,2.909,.536,.044,walnut,.003)
for i in range(5):
 box('Locker',4+(i-2)*.568,6.979,.496,.563,.026,.814,pine,.004)
 box('Handle',4+(i-2)*.568,6.954,.773,.164,.037,.02,bronze,.003)
indoor_tree(5.093,7.227,.96,.159,.921)
pile(3.113,7.027,.96,7,.318)
pile(3.495,7.051,.96,3,.322)
indoor_tree(1.003,6.681,0,.282,1.935)
indoor_tree(7.11,6.626,0,.242,1.614)
# Continuous high-level air return over bookcases.
box('Back cornice',4,7.482,2.948,7.691,.407,.054,walnut,.005)
box('Back grazer',4,7.354,2.98,7.521,.034,.01,warm)
for j in range(2):
 x=1.624+4.762*j
 box('Return grille',x,7.656,3.538,1.554,.047,.207,bronze,.004)
 for i in range(6):box('Air slot',x,7.629,3.538+(i-2.5)*.028,1.511,.009,.018,char)
for x in [.284,7.716]:
 box('Crown light',x,4.207,2.922,.116,5.536,.01,warm)
for j in [-1,1]:
 x=4+j*3.418
 # Compact wheel stop and bolts at lower window corners.
 for i in range(5):box('Sill abrasion',x+U(-.18,.18),.069,.132+U(-.04,.04),U(.013,.085),.002,.003,patina)
