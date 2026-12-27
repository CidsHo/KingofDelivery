"""Walnut, porcelain and brass hair studio."""
group('10 Waiting and retail')
mirror=mat('Silver mirror','dfecf0',.047,.982)
linen=mat('Folded towelling','ebe1d3',.94,0,152)
moss=mat('Green leather','374d43',.49,0,96,(1,.353,1))
amber=mat('Pump bottle','8a4621',.213,.064)
glaze=mat('Basin enamel','f7eddb',.164,.086)
def bottle(x,y,z,j):
 h=[.141,.159,.213,.172,.227][j%5];r=[.033,.029,.043,.036][j%4]
 tube('Bottle',x,y,z+h/2,r,h,[amber,moss,glaze,dark,clay][j%5],r,.004)
 tube('Label',x,y,z+.5*h,r+.0003,h*.361,milk if j%2==0 else kraft)
 tube('Cap',x,y,z+h+.017,.019,.034,dark,.018,.001)
 if j%3==0:box('Pump',x,y-.023,z+h+.041,.021,.079,.017,dark,.003)
def towels(x,y,z,n):
 for j in range(n):
  box('Towel',x+U(-.014,.014),y+U(-.019,.014),z+.035+j*.068,.347,.293,.071,[linen,moss,linen,textile][j%4],.028,U(-.063,.067))
box('Waiting bench',1.523,.739,.253,1.558,.618,.401,walnut,.014)
box('Tufted cushion',1.523,.813,.468,1.61,.679,.153,moss,.052)
box('Backrest',1.523,.468,.723,1.626,.161,.555,moss,.047)
for j in range(3):box('Salon lookbook',1.422,.892,.553+.017*j,.242,.314,.017,[milk,textile,kraft][j],.004,.05*j)
indoor_tree(.481,.657,0,.221,1.667)
box('Presentation base',6.461,.783,.368,1.95,.728,.736,veneer,.007)
box('Window top',6.461,.783,.761,1.997,.769,.05,ecru,.005)
for j in range(3):
 tube('Plinth',5.884+j*.568,.761,.822+.041*j,.231,.072+.082*j,plaster,.231,.009,28)
 for i in range(3):bottle(5.884+j*.568+(i-1)*.116,.72+.09*(i%2),.858+.082*j,i+j)
for i in range(2):
 rod('Hang wire',(6.458+.519*(2*i-1),.984,2.376),(6.458+.519*(2*i-1),.984,2.965),.004,bronze)
box('Window poster',6.458,.983,1.894,1.173,.026,.965,stone,.006)
sign_shape(6.458,.942,1.894,1.186,False)
def seat(x,y,ang,wash=False):
 def p(u,v,z):return x+u*cos(ang)-v*sin(ang),y+u*sin(ang)+v*cos(ang),z
 def cut(n,u,v,z,w,d,h,m,bv=0):return box(n,*p(u,v,z),w,d,h,m,bv,ang)
 m=moss if wash else leather
 if not wash:
  tube('Plinth',x,y,.024,.356,.048,silver,.304,.005,36)
  tube('Hydraulic lift',x,y,.25,.082,.414,silver,.068,.003)
  cut('Bracket',0,0,.431,.404,.428,.062,dark,.012)
  for j in [-1,1]:
   rod('Foot bar',p(j*.205,.21,.39),p(j*.205,.568,.164),.017,silver)
  cut('Foot pad',0,.585,.159,.484,.19,.029,dark,.009)
  cut('Foot trim',0,.585,.134,.498,.196,.023,silver,.005)
  rod('Height lever',p(.064,-.011,.18),p(.081,-.325,.124),.014,silver)
  cut('Pedal',.081,-.327,.124,.196,.069,.024,dark,.006)
 else:cut('Base',0,0,.222,.523,.68,.444,moss,.041)
 cut('Seat pad',0,0,.528,.633,.614,.164,m,.064)
 cut('Seat piping',0,0,.471,.642,.62,.022,bronze,.009)
 o=cut('Back pad',0,-(.451 if wash else .349),.787,.61,.139,.556,m,.053)
 o.rotation_euler.x=.654 if wash else .172
 if not wash:
  cut('Headrest',0,-.397,1.105,.321,.126,.141,m,.043)
 for j in [-1,1]:
  cut('Arm',j*.341,.011,.631,.064,.463,.203,silver,.019)
  cut('Arm pad',j*.341,.011,.76,.113,.549,.094,m,.027)
group('11 Styling')
for side in [-1,1]:
 X=4+side*3.851
 for j in range(2):
  y=2.141+j*2.038;xx=X-.093*side
  box('Architrave',X,y,1.528,.074,1.685,3.056,wood,.006)
  box('Mirror frame',xx,y,1.761,.127,1.37,1.938,bronze,.021)
  box('Silver mirror',xx-.068*side,y,1.761,.012,1.291,1.868,mirror,.005)
  for q in [-1,1]:
   box('Vertical lamp',xx-.086*side,y+q*.614,1.87,.031,.047,1.551,warm,.01)
  box('Work shelf',X-.314*side,y,.902,.561,1.522,.067,walnut,.011)
  box('Drawer',X-.308*side,y,.777,.526,1.466,.187,pine,.009)
  box('Knob rail',X-.582*side,y,.777,.029,.725,.024,bronze,.003)
  for q in range(4):bottle(X-.398*side,y-.614+.107*q,.9355,q+j)
  towels(X-.355*side,y+.438,.9355,1+j)
  # Cutting comb, clips and scissor handles.
  box('Comb',X-.301*side,y+.034,.94,.035,.181,.009,dark,.001)
  for d in [-1,1]:
   rod('Blades',(X-side*.478,y+d*.032,.941),(X-.331*side,y-d*.046,.941),.004,silver)
   arc('Ring',[(X-.493*side+.014*sin(i*pi/6),y+d*.041+.014*cos(i*pi/6),.941) for i in range(13)],.0024,silver)
  seat(X-side*1.472,y,-side*pi/2+U(-.081,.069))
  for i in range(10):
   box('Cut strand',X-side*U(1.05,1.992),y+U(-.619,.641),.0003,.0018,U(.021,.066),.0005,dark,0,U(-.888,1.28))
 # Utility trolley in gap between mirror stations.
 u=X-side*.939;v=3.154
 for j in [-1,1]:
  for q in [-1,1]:
   x=u+.212*j;y=v+q*.178
   tube('Wheel',x,y,.051,.049,.03,dark,k=16).rotation_euler.x=pi/2
   rod('Chromed leg',(x,y,.071),(x,y,.949),.013,silver)
 for i in range(3):box('Trolley tray',u,v,.203+.358*i,.461,.399,.061,dark,.009)
 towels(u,v,.234,3)
 for j in range(3):bottle(u+(j-1)*.097,v,.95,4-j)
 arc('Dryer flex',[(u,v+.091,.981),(u-.194,v+.223,.756),(u-.273,v+.157,.314),(u-.235,v-.05,.531)],.004,dark)
 rod('Dryer',(u-.163,v+.134,.996),(u+.079,v+.134,.996),.044,bronze)
 rod('Nozzle',(u+.079,v+.134,.996),(u+.17,v+.134,.996),.022,dark)
group('12 Backwash')
# Concave basin with rolled lip, neck cut-out and separate waste.
rings=[(.202,.177,.755),(.356,.259,.869),(.371,.282,1.039),(.353,.264,1.069),(.325,.237,1.048),(.302,.219,.963),(.139,.092,.822),(.01,.007,.82)]
bowl_pts=[];fcs=[]
for i,(w,d,h) in enumerate(rings):
 for k in range(36):
  a=k*pi/18
  bowl_pts.append((w*cos(a),d*sin(a),h-(.134 if i in [2,3,4] else .0)*max(0.,-sin(a))**28))
  if i:
   u=(i-1)*36+k;v=(i-1)*36+(k+1)%36
   fcs.append((u,v,v+36,u+36))
bowl=mesh('Neck cut basin',bowl_pts,fcs,[glaze])
for p in bowl.polygons:p.use_smooth=True
for x in [1.293,6.707]:
 seat(x,5.978,pi,True)
 box('Pedestal',x,6.869,.408,.426,.421,.816,pine,.024)
 put('Wash bowl',bowl,x,6.863,0)
 tube('Waste',x,6.863,.824,.056,.011,silver)
 tube('Stopper',x,6.863,.832,.04,.007,char)
 arc('Sprayer',[(x+.205,7.039,1.016),(x+.207,7.076,1.206),(x+.094,6.968,1.239),(x+.075,6.906,1.141)],.017,silver)
 tube('Shower head',x+.075,6.906,1.144,.041,.044,dark,.029,.003)
 box('Bottle rail',x,7.496,1.521,1.521,.298,.054,wood,.006)
 for j in range(6):bottle(x-.529+.187*j,7.475,1.548,j)
towels(4.978,7.266,.902,5)
indoor_tree(2.989,7.242,.902,.141,.613)
for j in range(4):bottle(3.741+.158*j,7.258,.902,j)
