def printshop():
 group('10 Short run studio')
 q=mat('Office felt','366862',.85,0,132)
 board=mat('Chipboard','9d7958',.54,0,89)
 box('Felt wall',1.8,5.943,1.5,3.45,.058,2.919,q,.006)
 for x in [.11,1.23,2.39,3.49]:box('Felt joint',x,5.91,1.5,.014,.016,2.9,coal)
 print_wall(1.81,5.875,1.882,1.06,1.39,[coal,clay,gold,jade,sage])
 box('Sample tack board',.68,5.878,1.751,.929,.041,1.25,board,.009)
 for k in range(6):
  x=.476+.411*(k%2);z=1.414+.383*(k//2)+rng.uniform(-.019,.028)
  box('Proof print',x,5.847,z,.329,.006,.319,file).rotation_euler.y=rng.uniform(-.057,.06)
  box('Ink test',x,5.842,z,.25,.006,.16,colors[k])
  rod('Pin',(x,5.845,z+.138),(x,5.831,z+.138),.01,clay)
 for i in range(8):box('Ink density',2.593+.106*i,5.868,1.777,.094,.073,.799,[dark,slate,jade,sage,light,gold,clay,ginger][i])
 credenza(1.806,5.622,3.185,pale,oak)
 folios(.409,5.64,.807,7)
 foliage(3.053,5.617,.807,.139,.67)
 # Compact digital proof press, curled print and paper feeder.
 for y,z,w,d,h,m in [(5.575,.895,.889,.419,.176,coal),(5.59,1.074,.896,.404,.186,pale),(5.613,1.187,.861,.376,.04,nickel),(5.639,1.226,.824,.328,.042,pale)]:
  box('Inkjet proof press',1.816,y,z,w,d,h,m,.016)
 box('Sheet feed',1.816,5.373,1.073,.609,.052,.086,coal,.008)
 box('Paper out',1.818,5.279,1.045,.462,.212,.009,file)
 for i in range(7):box('Paper run',1.65+.056*i,5.231,1.051,.05,.085,.002,colors[i])
 for i in range(8):box('Ink cartridge',1.45+.105*i,5.355,.913,.088,.023,.069,colors[i%7],.004)
 # Accessible dispatch shelf, 34 x 22 x 45 cm kept free.
 box('Shipping station base',1.911,.745,.417,.608,.521,.825,jade,.013)
 box('Shipping station lip',1.91,.745,.831,.65,.561,.048,oak,.005)
 for j in range(3):
  box('Drawer',1.594,.755,.163+j*.246,.024,.458,.215,coal,.003)
  box('Discreet pull',1.575,.754,.227+j*.246,.018,.205,.019,nickel,.002)
 box('Tape dispenser',2.144,.578,.893,.105,.138,.076,coal,.012)
 tube('Tape core',2.144,.603,.938,.049,.051,tan).rotation_euler.y=math.pi/2
 group('11 Four workstations')
 box('Shared worktop',2.145,2.849,.728,2.517,1.482,.042,oak,.005)
 box('Recessed steel trim',2.145,2.849,.691,2.429,1.395,.032,coal,.005)
 for x in [1.017,3.272]:
  for y in [2.232,3.464]:box('Desk frame',x,y,.34,.063,.065,.671,coal,.004)
  box('Desk skid',x,2.85,.031,.087,1.33,.049,coal,.004)
 box('Acoustic desk spine',2.145,2.849,.964,2.451,.049,.429,q,.023)
 # Worksurfaces have individual print proofs, keyboard mats, terminals and patch leads.
 for i in range(4):
  a=1 if i<2 else -1;x=1.544+(i%2)*1.173;y=2.849-a*.369
  guest(x+rng.uniform(-.067,.023),2.849-a*(1.15+.09*(i%2)),(0 if a==1 else math.pi)+rng.uniform(-.14,.17),teal if i!=2 else flax)
  box('Monitor shoe',x,y+a*.172,.758,.258,.171,.018,coal,.005)
  box('Monitor neck',x,y+a*.17,.894,.068,.049,.282,nickel,.007)
  box('Monitor case',x,y+a*.126,1.058,.611,.054,.369,coal,.009)
  box('Rubber shield',x,y+a*.093,1.058,.59,.015,.343,lcd,.004)
  if i!=2:
   box('Window backdrop',x,y+a*.083,1.055,.518,.005,.276,light,.002)
   for j in range(5):box('Swatch proof',x-.165+.082*j,y+a*.079,1.072,.077,.003,.168,colors[(j+i)%7])
  wire('Display lead',[(x+.09,y+a*.17,.976),(x+.131,y+a*.214,.842),(x+.206,y+a*.196,.76),(x+.23,y+a*.316,.751)],.0036,dark)
  box('Keyboard',x,y-a*.153,.762,.389,.132,.026,coal,.005)
  for j in range(5):box('Keycap rows',x,y-a*.201+j*.024,.779,.369,.019,.011,nickel if i==3 else dark,.003)
  box('Mouse',x+.308,y-a*.174,.77,.068,.097,.039,coal,.016)
  if i<3:papers(x-.418,y+.08,.749,3+i)
  if i in [0,2]:coffee(x+.457,y+a*.179,.749,porcelain if i==0 else jade)
  if i==0:marks(x+.434,y-.021,.749)
 for y in [2.065,3.683,4.986]:
  box('Pinboard fabric',.087,y,1.68,.054,1.138,1.308,[tan,teal,tan][int(y)%3],.01)
  for j in range(5):
   box('Palette',.126,y-.395+j*.20,1.80,.031,.171,.481,colors[(int(y)+j)%7])
   box('Substrate',.124,y-.395+j*.20,1.378,.026,.173,.305,file)
 for k in range(4):
  x=.328+k*.097
  tube('Rolled drawing',x,5.018,.501,.044,.991,[light,tan,file,pale][k],bevel=.001)
  tube('Hollow core',x,5.018,.997,.03,.003,coal)
 box('Poster bin',.473,5.025,.298,.457,.255,.586,coal,.005)
 for j in range(6):
  box('Acoustic side wall',3.503,1.56+j*.68,1.623,.075,.661,1.283,[flax,teal,q,teal,sage,q][j],.013)
