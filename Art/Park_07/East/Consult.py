def consult():
 group('10 Walnut lounge')
 m=mat('Clay felt','9d5d47',.76,0,121)
 linen=mat('Sand textile','d3bd9b',.85,0,107)
 back=mat('Mineral plaster','ddbf94',.62,0,6)
 box('Wall finish',1.8,5.939,1.5,3.43,.07,2.941,back)
 for side in [-1,1]:
  x=1.8+side*1.268
  box('Slat shadow',x,5.879,1.502,.859,.046,2.844,coal)
  for j in range(17):box('Walnut screen',x+(j-8)*.0498,5.83,1.52,.031,.078,2.815,slat,.004)
  box('Metal edge',x-side*.439,5.817,1.5,.023,.061,2.821,brass,.003)
 for j in range(6):
  box('Acoustic wall',3.502,1.011+j*.781,1.695,.078,.738,1.462,[m,flax,ginger,m,flax,ginger][j],.019)
  box('Dado rail',.096,.5+j*.89,.912,.073,.889,.07,walnut,.005)
 box('Painted frame',1.8,5.867,1.753,1.405,.08,1.38,slat,.01)
 box('Mount',1.8,5.815,1.753,1.343,.033,1.321,light)
 # Geometric landscape relief.
 rod('Setting sun',(1.58,5.796,1.951),(1.58,5.784,1.951),.188,clay)
 for j in range(17):
  x=1.293+j*.063
  ht=.136+.345*(.5+.5*math.sin((j+1)*.54))+.11*j/17
  box('Landscape',x,5.777,1.211+ht*.5,.061,.018,ht,[slate,jade,bottle][j//6])
 credenza(1.812,5.455,2.541,slat,stone,.694)
 foliage(.89,5.443,.694,.122,.597)
 for j in range(3):
  tube('Clay vessel',2.404+j*.18,5.382,.769,.064,.15,clay if j==1 else porcelain,.089,.003)
  tube('Vessel rim',2.404+j*.18,5.382,.873,.049,.067,porcelain,.038,.003)
 group('11 Consultation')
 box('Tufted area rug',1.813,3.443,.007,3.18,3.754,.005,linen,.002)
 for x in [.301,3.317]:box('Rug border',x,3.444,.01,.044,3.729,.001,ginger)
 box('Meeting top',1.82,3.31,.725,1.058,2.36,.05,walnut,.021)
 box('Brass trim',1.82,3.31,.691,1.03,2.322,.02,brass,.009)
 for y in [2.675,3.965]:
  box('Baseplate',1.82,y,.029,.779,.33,.04,coal,.018)
  box('Pedestal',1.82,y,.364,.5,.201,.641,slat,.015)
 for i in range(3):
  for a in [1,-1]:
   x=1.82-a*(.889+rng.uniform(-.069,.088));y=2.506+i*.813
   guest(x,y,-a*math.pi/2+rng.uniform(-.167,.127),ginger if i!=1 else m)
 box('Meeting inset',1.82,3.312,.752,.151,.342,.004,coal,.002)
 box('Brushed hatch',1.82,3.312,.756,.14,.313,.006,brass,.002)
 papers(1.521,3.489,.75)
 papers(2.11,3.997,.75,5)
 box('Notepad',2.137,2.741,.763,.293,.411,.026,slate,.006,.095)
 rod('Mechanical pencil',(2.106,2.61,.781),(2.182,2.786,.781),.005,brass)
 for x,y in [(1.444,2.805),(2.111,3.235),(1.481,4.074)]:
  tube('Coaster',x,y,.754,.069,.008,tan)
  coffee(x,y,.758)
 marks(1.468,2.593,.75)
 tube('Carafe',1.826,3.695,.902,.069,.304,porcelain,.051,.004,36)
 tube('Carafe cap',1.826,3.695,1.07,.055,.033,oak,.053,.003)
 wire('Carafe grip',[(1.872,3.695,1.034),(1.929,3.695,1.005),(1.931,3.695,.896),(1.884,3.695,.851)],.009,porcelain)
 # Cabinet under P06 front swatch albums, originally provided by the replaced kit.
 box('Samples plinth',2.56,1,.259,1.46,.487,.51,slat,.006)
 box('Samples top',2.56,1,.537,1.50,.52,.046,walnut,.005)
 for j in range(4):box('Swatch file',2.949,1,.583+j*.046,.31,.28,.046,[flax,sage,m,ginger][j],.003)
 for j in range(7):
  box('Partition',.109,1.276+j*.687,1.87,.08,.628,1.544,[linen,linen,m,flax,linen,m,flax][j],.021)
 bulb=mat('Consultation shade','ffdaa0',emit=(room,1.75))
 for j in range(2):
  y=2.886+j*.813
  tube('Ceiling rose',1.81,y,2.962,.082,.066,coal)
  rod('Drop flex',(1.81,y,2.936),(1.81,y,2.35),.006,coal)
  tube('Shade',1.81,y,2.332,.229,.221,walnut,.101,.01,36)
  tube('Gilt reveal',1.81,y,2.227,.229,.022,brass,.222,.004,36)
  tube('Lens',1.81,y,2.213,.206,.011,bulb)
  area('Task pool',1.81,y,2.186,.446,.446,11,(1,.75,.49))
