"""Attach a single populated storey to a driven slab. Its child coordinates use world XY and local Z."""
group('20 Occupied slab')
deck=Batch()
slab(deck,-.011,.011,carpet,-.012,2.55)
slab(deck,2.833,.047,plaster,-.056,2.55)
deck.v=[(x+cx,y,z) for x,y,z in deck.v]
base=dot('Tenant slab',deck.end('Tenant slab'))
bind(base,'location','5.4+3.6*(f-2)','Floor',2)
bank(False)
box('Front corridor finish',0,24.942,.002,30.917,2.846,.004,ecru)
for j in range(-7,8):box('Tile insert',2*j,24.959,.0045,.012,2.831,.001,bronze)
for x in [-10,0,10]:
 box('Linear fitting',x,24.91,2.746,8.212,.139,.125,frame)
 box('Diffuser',x,24.91,2.678,8.103,.074,.014,bulb)
 area('Aisle',x,24.91,2.645,6.976,.996,117)
# Two open south suites and two closed north entries around the shared core.
box('Tenant divider',0,19.318,1.415,.148,8.351,2.83,plaster)
for direction in [-1,1]:
 x=direction*6.4
 key='West' if direction<0 else 'East'
 group('21 '+key)
 g=Batch()
 m=stone if (isB==(direction<0)) else veneer
 g.cub(direction*2.822,23.49,1.413,5.621,.173,2.826,plaster)
 g.cub(x+direction*1.513,23.49,1.413,1.571,.22,2.826,m)
 g.cub(x,23.49,2.597,1.499,.166,.46,m)
 for j in [-1,1]:
  g.cub(x+j*.726,23.49,1.199,.091,.253,2.398,frame)
  g.cub(x+j*.761,23.627,1.201,.019,.021,2.371,warm)
 # Sliding glass parked on the office side of the partition.
 g.cub(x-direction*.786,23.311,1.135,.059,.068,2.27,nickel)
 g.cub(x-direction*1.447,23.307,1.128,1.322,.028,2.256,pane)
 g.cub(x-direction*1.456,23.309,.114,1.342,.044,.228,frame)
 g.cub(x-direction*.919,23.242,1.197,.031,.051,.515,nickel)
 g.cub(direction*12.13,23.49,1.415,6.917,.038,2.83,glass)
 for j in range(6):g.cub(direction*(8.715+j*1.354),23.49,1.413,.072,.132,2.826,bronze)
 for z in [.123,1.071,2.631]:g.cub(direction*12.131,23.49,z,6.842,.061,.073,bronze)
 for i in range(11):g.cub(direction*(1.369+i*.207),23.595,1.424,.058,.039,2.748,m)
 put('Suite partition',g.end('Open unit'),0,0,0)
 box('Suite plate',direction*7.912,23.636,1.68,1.308,.068,.504,shade,.009)
 for k in range(2,floors+1):
  visible(text('Unit '+str(k),address(k,direction),direction*7.912,23.677,1.68,.258,logo,pi),k,True)
 box('Reader',direction*7.434,23.637,1.131,.131,.094,.229,frame,.004)
 box('Ready',direction*7.434,23.689,1.156,.093,.016,.037,signal)
 box('Staff boundary',direction*10.125,26.511,1.416,10.832,.143,2.832,ecru)
 box('Staff entry',direction*8.492,26.397,1.209,1.641,.113,2.418,stone,.008)
 box('Lever',direction*8.983,26.27,1.136,.047,.133,.573,nickel)
 sign('North',direction*8.492,26.319,1.778,.256)
 art(direction*11.969,26.398,1.593,2.825,1.461)
 bench(direction*11.982,25.902)
 indoor_tree(direction*10.291,25.983,0,.222,1.262)
 # Closed suite is visible in the external corner glass. Keep its windows clear.
 box('Rear split',direction*5.312,34.446,1.414,.152,15.69 if not isB else 18.26,2.828,plaster)
 for side in [-1,1]:
  yy=31.035 if side<0 else 37.123
  deskbay(direction*10.657,yy,side<0)
  box('Rear troffer',direction*10.657,yy,2.735,2.271,.617,.078,bulb)
 g=Batch()
 for i in range(4):
  g.cub(direction*(1.181+i*1.14),35.557,1.416,1.138,6.117,2.832,stone)
 g.cub(direction*2.488,39.524,1.419,5.12,.131,2.83,frame)
 put('Equipment and stairs enclosure',g.end('Core enclosure'),0,0,0)
 # Reception is a set distance inside each portal, clear of the delivery spot.
 handoff(x,20.461,2.81)
 box('Desk backplate',x,20.889,.641,1.996,.056,.403,frame,.009)
 sign(key,x,20.921,.641,.212,logo,pi)
 chair(x+.211,19.611,.094,terra)
 box('Island rug',x,19.513,.002,3.588,2.133,.004,carpet)
 for i in range(11):
  box('Carpet wear',x+U(-.41,.411),22.564+U(-.491,.491),.0008,.003,U(.043,.112),.0006,dust,0,U(-.86,.861))
 if direction<0:
  if isB:
   deskbay(-11.244,18.825,False)
   deskbay(-2.478,18.855,False)
   cabinet(-11.983,22.928,3.793,7)
   art(-2.682,23.33,1.659,2.735,1.497)
  else:
   roundtable(-11.353,18.99)
   deskbay(-2.544,19.377,True)
   cabinet(-11.973,22.881,3.895,6)
   art(-2.529,23.367,1.707,2.691,1.618)
   for j in range(8):
    box('Acoustic slat',-8.662,18.583+(j-3.5)*.493,1.06,.085,.16,2.12,veneer,.009)
 else:
  deskbay(11.874,18.763,True)
  roundtable(2.563,19.485)
  cabinet(12.122,22.93,4.588,8)
  art(2.515,23.349,1.742,2.797,1.533)
  if isB:
   # Building study with footprint and adjacent towers behind reception.
   box('Study base',6.703,16.852,.428,2.576,.982,.856,frame,.009)
   box('Map base',6.703,16.852,.88,2.688,1.037,.048,cream,.004)
   for i in range(9):
    w=U(.112,.239);h=U(.111,.625)
    box('Study tower',5.63+i*.266,16.731+U(-.121,.381),.904+h/2,w,w,h,ash if i%3 else plaster,.005)
  else:
   box('Portfolio board',8.962,18.951,1.287,.094,3.836,2.574,walnut,.006)
   for j in range(6):
    yy=17.524+j*.559
    box('Cover',8.896,yy,1.522,.051,.472,.711,milk,.002)
    box('Image',8.868,yy,1.577,.009,.413,.416,book[j+3])
    rod('Accent',(8.863,yy,1.561),(8.857,yy,1.561),.128,book[11-j],22)
 indoor_tree(direction*14.255,21.442,0,.268,1.399)
 indoor_tree(direction*4.471,22.365,0,.194,1.036)
 for j in range(3):
  u=direction*(2.891+j*4.91)
  box('LED recessed',u,19.746,2.768,2.023,.635,.103,frame,.003)
  box('Panel diffuse',u,19.746,2.713,1.993,.597,.013,bulb)
  area('Tenant pool',u,19.746,2.673,2.392,4.744,145)
 for j in [-1,1]:
  u=x+j*.713
  rod('Cable',(u,20.492,2.277),(u,20.492,2.828),.004,frame)
 box('Desk lamp',x,20.492,2.276,2.077,.065,.079,bronze,.003)
 box('Lens',x,20.492,2.231,2.048,.059,.012,warm)
base=root
