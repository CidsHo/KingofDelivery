# Housings, fastenings and small street fittings, shared across all four neighbourhoods.
origin=(0,0,0);groupname('Civic')
# Circular pedestrian access cover with lifting sockets and anti-skid ribs.
cyl(black,0,0,.002,.376,.006,55)
cyl(smoke,0,0,.008,.366,.004,55)
circle(al,0,0,.013,.357,.004);circle(black,0,0,.013,.311,.005)
circle(metal,0,0,.014,.09,.005)
for i in range(-7,8):
 for j in range(-7,8):
  if .107<math.hypot(i*.039,j*.039)<.294:box(metal,i*.039,j*.039,.014,.031,.006,.002,.71 if (i+j)%2 else -.71)
for x in [-.328,.328]:box(black,x,0,.014,.03,.061,.005)
stock('Cover')
for x in [-.19,.19]:
 box(smoke,x,0,.013,.026,.677,.025)
for j in [-1,1]:
 box(black,0,.312*j,.015,.383,.047,.017)
 for i in range(4):cyl(metal,(i-1.5)*.1,.312*j,.023,.013,.005,8)
for j in range(19):
 box(smoke,0,(j-9)*.031,.018,.399,.013,.015)
box(black,0,0,.007,.395,.655,.012);stock('Gully')
for j in range(2):
 for i in range(4):
  cyl(metal,(-1.5+i)*.12,(j-.5)*.123,0,.0175,.008,12)
stock('Tactile panel')
# Gate readers with speaker holes, brushed bezel, screws and a small canopy.
box(smoke,0,0,0,.373,.119,.58)
box(metal,0,-.066,0,.332,.03,.531)
box(black,0,-.084,.04,.29,.011,.402)
box(teal,0,-.092,.066,.249,.011,.219)
for i in [-1,1]:
 for j in [-1,1]:rod(smoke,(.147*i,-.087,.239*j),(.147*i,-.081,.239*j),.009,8)
for j in range(4):
 for i in range(3):box(metal,(i-1)*.065,-.1,-.077-j*.019,.053,.007,.012)
for i in range(16):box(smoke,(i-7.5)*.014,-.085,-.198,.004,.008,.041)
rod(gold,(0,-.111,.208),(0,-.084,.208),.023,20);rod(black,(0,-.112,.208),(0,-.111,.208),.019,18)
box(smoke,0,-.082,.304,.411,.269,.031);box(led,0,-.18,.286,.296,.026,.007)
stock('Intercom')
# Outdoor card notice rail with locks and rain flashing.
box(smoke,0,0,0,1.343,.086,1.167);box(canvas,0,-.052,0,1.296,.021,1.117)
for j in [-1,1]:
 box(al,j*.663,-.063,0,.029,.044,1.157);box(al,0,-.062,.572*j,1.35,.057,.027)
 box(bronze,.235*j,-.085,0,.009,.012,1.11)
 rod(metal,(.633*j,-.1,.04),(.633*j,-.061,.04),.016)
box(smoke,0,-.027,.61,1.438,.247,.063);box(lit,0,-.108,.571,1.268,.021,.016)
stock('Notice case')
# Compact irrigation hose connection, steel guard grille.
box(tile,0,0,0,.824,.164,1.011)
for t in [-1,1]:
 box(metal,.409*t,-.061,0,.024,.125,1.04);box(metal,0,-.061,.503*t,.856,.124,.024)
for j in range(19):box(al,0,-.099,(j-9)*.049,.78,.103,.018)
stock('Supply louver')
def plated(x,y,z,a,key='Trail'):
 use('Notice case',x,y,z,a,bev=.007)
 for i in [-1,0,1]:
  u,v=offset(x,y,a,.439*i,-.069)
  sign('Poster'+[key,'Metro','Sport'][i+1],u,v,z+.198,.389,.538,a,.186)
  u,v=offset(x,y,a,.439*i,-.071)
  sign('Hours'+[key,'Trail','Cafe'][i+1],u,v,z-.248,.388,.233,a,.091)
def frame(x,y,z,w,d,k,a=0):
 u,v=offset(x,y,a,0,-.033)
 box(smoke,x,y,z,w+.052,.061,d+.052,a)
 sign(k,u,v,z,w,d,a,.37)
def door(o,k):
 global origin
 x,y,a=o.location.x,o.location.y,o.rotation_euler.z
 origin=x,y,a
 for side in [-1,1]:
  u=side*3.428
  use('Intercom',u,-.713,1.382,bev=.004)
  sign('Door1' if side==1 else 'Door2',u,-.813,1.446,.229,.085,glow=.65)
  for i in [-1,1]:
   rod(smoke,(u+i*.496,-.707,.303),(u+i*.496,-.707,2.854),.027)
   cyl(al,u+i*.496,-.707,.128,.043,.196)
  # Rainscreen return panels and threshold protection strips.
  for j in range(4):box(metal,u,-.687,.312+.065*j,1.312,.013,.022)
  for i in [-1,1]:
   box(bronze,u+i*.706,-.645,1.732,.032,.047,3.269)
   for z in [.531,1.998,2.74]:rod(al,(u+i*.706,-.681,z),(u+i*.706,-.662,z),.009)
  frame(u,-.692,2.467,1.032,.252,'Band'+('Water' if k.startswith('W')else 'Trail'))
  cyl(black,u,-1.003,3.175,.127,.211);cyl(metal,u,-1.003,3.137,.094,.066)
  rod(black,(u,-1.07,3.088),(u,-1.136,3.053),.061,16,.037)
  for j in range(3):box(gold,side*1.936,-.73+.54*j,.023,.094,.339,.018)
  for i in [-1,1]:use('Gully',1.639*side,i*1.285,.002,pi/2,sc=(.48,1.46,.68))
 box(black,0,-1.479,3.408,3.683,.045,.896)
 sign('Gate'+k,0,-1.509,3.407,3.592,.863,glow=.853)
 for i in range(6):box(bronze,-1.355+.542*i,-.871,.026,.026,.087,.009)
 # Mesh speaker grilles and the high-level portal light.
 for side in [-1,1]:
  for i in range(18):box(metal,side*(2.12+i*.131),-1.561,3.619,.071,.018,.151)
  box(lit,side*3.242,-1.564,3.523,2.356,.024,.014)
 emit('Check-in '+k,.003)
 origin=0,0,0
def transit(o,k):
 global origin
 origin=(*o.location[:2],o.rotation_euler.z)
 # One open bay, a lit rear display, and a bus flag visible at walking height.
 box(smoke,-1.911,.603,1.584,1.188,.109,1.77)
 box(gold,-1.911,.539,1.584,1.136,.026,1.688)
 sign('Poster'+('Metro' if k in ('North','East')else 'Sport'),-1.911,.516,1.588,1.089,1.501,glow=.49)
 box(smoke,2.12,-.102,1.429,1.395,.017,1.926)
 sign('Route'+k,2.121,-.117,1.429,1.312,1.826,glow=.614)
 box(teal,-.882,-1.177,2.853,3.318,.144,.413)
 sign('BandMetro',-.879,-1.254,2.844,2.27,.386,glow=.749)
 for j in range(7):use('Tactile panel',1.53-j*.537,-1.004,.012)
 for i in [-1,1]:
  use('Gully',2.801*i,-.929,.003,pi*.5,.694)
  for j in range(6):cyl(metal,i*2.982,-.94+j*.26,2.674,.028,.05,12)
 for x in [-2.57,-.868,.803]:
  for j in [-1,1]:box(smoke,x+j*.047,.248,.565,.008,.314,.015)
 for z in [.37,2.419]:box(metal,-3.061,-.104,z,.036,1.608,.039)
 sign('BandTrail',-3.086,-.141,1.568,1.201,.211,-pi*.5,.3)
 wash(.214,.055,2.556,34,1.225,(2.114,-.21,.733),68)
 emit(k+' stop',.004)
 origin=(0,0,0)
G=json.loads((R/'Data/Elements.json').read_text())['poi']
for o in old:
 x,y=o.location.x,o.location.y
 if o.name.split('.')[0] in ['Garden Gate','Court Gate','Office Gate']:
  key=min((k for k in G if k.endswith(' gate')),key=lambda k:math.dist((x,y),G[k]['p'])).split()[0];door(o,key)
 elif o.name.startswith('Transit shelter'):
  key=min((k for k in G if k.endswith(' stop')),key=lambda k:math.dist((x,y),G[k]['p'])).split()[0];transit(o,key)
 elif o.name.startswith('Bike port'):
  origin=(x,y,o.rotation_euler.z)
  for i in [-1,1]:
   for z in [.956,1.119]:box(gold,i*2.996,.788,z,.111,.123,.086)
   box(smoke,i*2.766,.688,1.711,.662,.062,.511)
   sign('Direction2',i*2.766,.648,1.705,.602,.223)
  box(smoke,0,.803,.099,6.651,.085,.161)
  for j in range(8):box(al,(j-3.5)*.826,.02,.017,.032,1.983,.014)
  emit('Bicycle parking');origin=(0,0,0)
 elif o.name.startswith('Shutter'):
  origin=x,y,o.rotation_euler.z
  box(gold,-1.783,-.148,1.487,.248,.067,.451)
  sign('Dock2',-1.772,-.194,1.499,.238,.089)
  use('Supply louver',-2.577,-.108,1.461,sc=.792)
  for i in range(9):
   for j in [-1,1]:box(palette[11],j*1.394,-1.928+i*.207,.024,.373,.088,.004,.531*j)
  use('Gully',0,-1.396,.011,pi/2,sc=(.443,3.241,.84))
  emit('Door approach');origin=0,0,0
 elif o.name.startswith('Local light'):
  origin=(x,y,o.rotation_euler.z)
  box(smoke,0,-.109,.57,.132,.041,.312)
  for z in [.464,.671]:rod(metal,(0,-.15,z),(0,-.123,z),.014,8)
  for i in [-1,1]:
   for j in [-1,1]:cyl(al,i*.118,j*.113,.193,.019,.026,6)
  emit('Lamp fixings');origin=(0,0,0)
 elif o.name.startswith('Rib seat'):
  origin=(x,y,o.rotation_euler.z)
  for side in [-1,1]:
   for j in range(7):cyl(al,side*.897,(j-3)*.084,.464+o.location.z,.008,.002,8)
   for j in [-1,1]:cyl(smoke,side*.888,.205*j,.009,.023,.037,8)
  emit('Seat fixings');origin=(0,0,0)
for o in old[:]:
 if o.name.startswith('22 Print ')and (o.name.split()[-1].startswith(('Map','H0','W0'))):
  old.remove(o);toss(o)
for x,y in [(-57.8,69.938),(-32.05,72.319),(-29,107.11),(-111.154,-88.155),(91.301,-33.172),(118.33,-19.68),(132.13,-1.11),(98.419,69.195),(-104.712,15.39),(-3.242,-106.317),(17.72,-107.498),(-67.524,-97.233),(-52.992,-94.563),(-138.864,-44.972),(-74.789,-117.232),(116.839,-118.41)]:
 use('Cover',x,y,.012,U(0,tau),U(.85,1.12))
