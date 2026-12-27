# Neighbourhood access. Shared oak and bronze frame, centre clear, no leaf blocking a courier.
for mode in [0,1,2]:
 m=[jade,bronze,sky][mode];n=['Garden Gate','Court Gate','Office Gate'][mode]
 for j in [-1,1]:
  x=j*3.428
  slab(cast,x,0,.008,1.897,1.36,.251,.225)
  box(m,x,0,1.87,1.609,1.093,3.284)
  for i in range(12):
   X=x+(i-5.5)*.129
   box(wood if mode==0 else gold,X,-.566,1.862,.036,.127,3.181)
  box(bronze,x,-.631,3.324,1.616,.068,.061)
  box(dusk,x,-.632,.297,1.63,.034,.023)
  box(al,j*2.477,0,1.774,.152,.702,3.543)
  cyl(smoke,j*2.063,-.438,.012,.156,.10)
  cyl(m,j*2.063,-.438,.107,.107,1.024)
  box(smoke,j*2.063,-.53,1.145,.291,.209,.428)
  box(black,j*2.063,-.642,1.189,.235,.011,.232)
  box(dusk,j*2.063,-.649,1.038,.149,.018,.027)
 slab(m,0,0,3.502,10.112,3.122,.295,.69)
 slab(gold,0,0,3.753,10.16,3.157,.054,.699)
 slab(stone,0,0,3.8,10.051,3.057,.092,.656)
 for j in range(31):
  x=(j-15)*.303
  box(wood,x,-.011,3.435,.111,2.824,.141)
 for i in [-1,1]:
  box(lit,0,i*1.35,3.363,9.07,.086,.033)
  cyl(led,1.562*i,0,3.321,.074,.125)
 box(m,0,-1.293,3.414,3.58,.302,.865);box(gold,0,-1.432,2.99,3.63,.035,.032)
 asset(n,.008)
# Glazed local bus shelter with luminous map cassette, slim seat backs and a gutter.
for j in [-2,0,2]:
 x=1.52*j
 box(smoke,x,.728,1.398,.167,.193,2.796)
 box(al,x,.728,.113,.212,.262,.206)
 box(cream,x,.073,2.75,.167,2.289,.166)
for i in [-1,1]:
 plane(glaze,(i*1.45-1.399,.695),(i*1.45+1.399,.695),.23,2.58)
 for z in [.27,1.086,2.496]:box(metal,i*1.49,.686,z,2.95,.038,.044)
 for j in range(19):box(cream,i*1.49+(j-9)*.145,.664,1.365,.05,.006,.038)
slab(sky,0,0,2.823,7.282,2.486,.16,.437)
slab(gold,0,-.024,2.972,7.306,2.49,.041,.431)
for i in range(11):box(al,0,-1.02+.183*i,2.824,6.96,.026,.082)
box(led,0,-.783,2.761,6.62,.09,.043)
for j in [-2.544,-.841,.776]:box(al,j,.327,.226,.101,.436,.452)
for j in range(6):
 box(wood,-.908,.131+j*.072,.447,3.823,.064,.058)
 box(wood,-.908,.565,.581+j*.076,3.823,.045,.065)
for j in [-2.601,-.893,.801]:
 box(metal,j,.581,.642,.059,.073,.636)
 box(metal,j,.285,.648,.038,.536,.048)
 rod(metal,(j,.068,.449),(j,.068,.648),.024)
box(sky,2.127,.044,1.353,1.502,.212,2.653)
box(cream,2.127,-.069,1.429,1.332,.022,1.826)
plane(glaze,(-3.059,-.892),(-3.059,.69),.161,2.601)
for i in [-.922,.688]:box(metal,-3.059,i,1.369,.087,.075,2.474)
asset('Transit shelter',.006)
# Cycle rack and weather cover. Each cycle has a separate transform.
for i in [-3,0,3]:
 box(jade,i,.888,1.15,.104,.133,2.3)
 rod(metal,(i,.827,1.911),(i,-.81,2.421),.028)
 rod(metal,(i,1.32,2.191),(i,-1.28,2.47),.045)
for i in range(24):
 t=-1.273+.111*i;box(metal if i%8==0 else jade,0,t,2.512-.107*t,6.94,.111,.072)
for i in range(8):
 x=(i-3.5)*.826
 cyl(metal,x,-.68,.018,.028,.631,14);cyl(metal,x,.31,.018,.028,.631,14)
 rod(metal,(x,-.68,.648),(x,.31,.648),.028)
box(led,0,.822,2.113,5.76,.042,.034)
box(jade,0,.421,1.833,1.898,.079,.501)
asset('Bike port',.004)
# Service bays. Rollers, corrugated doors, wheel rubs and separated packages.
box(metal,0,.018,1.51,3.242,.061,3)
for j in range(37):box(al,0,-.026,.06+.078*j,3.107,.064,.018)
for i in [-1,1]:
 box(smoke,1.59*i,-.031,1.5,.128,.195,3)
 box(black,1.39*i,-.077,.42,.127,.098,.805)
 cyl(yellow,1.883*i,-.372,0,.081,1.04)
 for z in [.74,.894]:cyl(black,1.883*i,-.372,z,.083,.077)
box(smoke,0,-.47,3.159,4.23,1.032,.213)
box(dusk,0,-.783,3.046,3.94,.05,.034)
for x in [-1.41,1.41]:
 rod(al,(x,-.881,3.26),(x,-.08,3.614),.023,8)
box(bronze,0,-.139,2.747,1.843,.062,.444)
asset('Shutter',.004)
for i in range(3):
 for j in range(5):box(wood,0,(j-2)*.186,.135,1.166,.142,.036)
 for x in [-.451,0,.451]:box(wood,x,0,.063,.091,.886,.126)
 for ix in [-1,1]:
  for iy in [-1,1]:
   x=ix*.27;y=iy*.191;z=.156
   for j in range(random.randint(1,3)):
    h=U(.216,.373);xx=x+U(-.034,.036);yy=y+U(-.021,.022)
    box(pick([limestone,wood,bronze]),xx,yy,z+h/2,.448,.333,h)
    box(gold,xx,yy,z+h,.058,.34,.006);box(paint,xx+.055,yy-.169,z+h*.612,.159,.004,.081)
    z+=h
 asset('Stock'+str(i),.005)
# Light pole, hydrant cover and shallow, covered trench.
cyl(smoke,0,0,0,.187,.21);cyl(metal,0,0,.193,.109,.47);rod(smoke,(0,0,.61),(0,0,5.327),.086,16,.051)
box(smoke,0,-.312,5.281,.178,.674,.086);slab(smoke,0,-.812,5.211,.455,.858,.169,.206)
slab(lit,0,-.814,5.198,.401,.765,.015,.173)
asset('Local light')
for j in range(14):box(smoke,0,(j-6.5)*.036,.013,.288,.024,.01)
for i in [-1,1]:box(al,.157*i,0,.013,.038,.533,.013)
asset('Drain')
# Demountable side fence between private beds and public walks.
box(cast,0,0,.127,2.8,.138,.254)
for z in [.32,1.176]:box(smoke,0,0,z,2.8,.061,.074)
for i in range(20):box(bronze,-1.33+.14*i,0,.794,.039,.049,1.158)
box(smoke,-1.36,0,.705,.08,.089,1.41)
asset('Fence')
def fence(x,y,X,Y):
 n=max(1,round(math.hypot(X-x,Y-y)/2.8));a=math.atan2(Y-y,X-x)
 for i in range(n):
  t=(i+.5)/n;slot('Fence',x+t*(X-x),y+t*(Y-y),0,a,(math.hypot(X-x,Y-y)/(2.8*n),1,1))
def gate(k,x,y,a=0,i=0):
 slot(['Garden Gate','Court Gate','Office Gate'][i],x,y,0,a)
 board(k,x,y,a,0,-1.452,3.405,3.357,.78)
 lamp(x,y,3.301,183,3.36)
 register(k+' gate',x,y,a,'gate',2.65,2.72)
 for j in [-1,1]:
  u,v=offset(x,y,a,j*4.869,-.335);slot('Vessel'+str((i+int(j==1))%3),u,v,0,a,1.274)
def bike(x,y,a=0):
 slot('Bike port',x,y,0,a)
 for i in range(7):
  if rnd()<.23:continue
  put(pick(['Yellow bicycle','Teal bicycle','Delivery scooter 1','Delivery scooter 0','Scooter']),x,y,a,(i-3)*.826,U(-.16,.16),0,pi/2+U(-.071,.071))
 board('Bike',x,y,a,0,.376,1.835,1.818,.419)
def stop(k,x,y,a):
 slot('Transit shelter',x,y,0,a)
 board('Map'+k,x,y,a,2.127,-.086,1.425,1.286,1.796)
 lamp(x,y,2.541,106,3.057)
 register(k+' stop',x,y,a,'bus',1.78)
 for j in range(6):
  for i in range(4):
   u,v=offset(x,y,a,j*.243+.42,-1.237+i*.064)
   cyl(yellow,u,v,.007,.021,.008,12)
def dock(x,y,a):
 slot('Shutter',x,y,0,a)
 board('Depot',x,y,a,0,-.177,2.749,1.754,.403)
 for j in [-1,1]:
  put('Drain',x,y,a,2.21*j,-1.13)
 lamp(*offset(x,y,a,0,-.63),2.992,87,2.04)
