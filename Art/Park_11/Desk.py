"""Reusable office seating, display hardware and wear."""
def chair(x,y,a,m=terra):
 k=('seat',m)
 if k not in cache:
  g=Batch()
  for i in [-1,1]:
   for j in [-1,1]:
    g.cub(i*.225,j*.185,.222,.027,.027,.444,nickel)
   g.cub(.278*i,.021,.55,.025,.057,.224,steel)
   g.cub(.278*i,.021,.673,.038,.367,.037,shade)
  g.cub(0,-.224,.627,.395,.037,.383,steel)
  cache[k]=g.end('Chair frame')
 put('Chair',cache[k],x,y,0,angle=a)
 box('Upholstered seat',x,y,.479,.527,.48,.095,m,.039,a)
 box('Upholstered back',x+.218*sin(a),y-.218*cos(a),.758,.514,.098,.356,m,.041,a)
def monitor(x,y,z,a=0,w=.596):
 k=('terminal',w)
 if k not in cache:
  g=Batch()
  g.cub(0,0,.017,.254,.163,.033,steel)
  g.cub(0,0,.171,.082,.041,.296,nickel)
  g.cub(0,-.036,.36,w,.043,w*.586,shade)
  g.cub(0,-.061,.36,w-.032,.008,w*.537,blueprint)
  for i in range(6):
   h=.118+.097*sin(1.2*i)
   g.cub((i-2.5)*w*.12,-.066,.259+h/2,.073*w,.002,h,[milk,book[10],book[7]][i%3])
  g.cub(0,-.32,.016,.417,.132,.032,seat)
  for i in range(4):g.cub(0,-.32+(i-1.5)*.029,.039,.396,.022,.016,shade)
  g.cub(.307,-.316,.023,.076,.108,.046,shade)
  cache[k]=g.end('Display and keyboard')
 put('Screen',cache[k],x,y,z,angle=a)
def mug(x,y,z,m=cream):
 tube('Cup',x,y,z+.049,.039,.097,m,.047,.003,20)
 tube('Coffee',x,y,z+.098,.042,.001,walnut)
 arc('Handle',[(x+.042,y,z+.078),(x+.085,y,z+.061),(x+.044,y,z+.026)],.006,m)
def paper(x,y,z,a=.085):
 k=('paper',a)
 if k not in cache:
  g=Batch()
  for j in range(4):g.cub(0,0,.001+j*.002,.226,.305,.002,milk if j%2 else cream,a*(3-j))
  for j in range(4):g.cub((j-1.5)*.046,.076,.0085,.042,.092,.001,book[j+3])
  for j in range(5):g.cub(-.012,.008-.014*j,.0085,.156-.011*j,.003,.001,shade)
  g.cub(0,-.093,.014,.165,.009,.009,bronze,.222)
  cache[k]=g.end('Work papers')
 put('Proof sheets',cache[k],x,y,z)
def handoff(x,y,w,z=.9,drop=True):
 # Cabinet front faces north (+Y). Reception desk can be mirrored by offset instead.
 g=Batch()
 g.cub(0,0,.064,w-.136,.658,.128,steel)
 g.cub(0,0,(z+.077)*.5,w,.739,z-.18,stone)
 for j in range(25):
  h=w/26
  g.cub(h*(j-12),.389,.5*(z+.085),h*.54,.047,z-.218,nickel if isB else veneer)
 g.cub(0,.416,z-.124,w,.018,.019,warm)
 put('Delivery desk',g.end('Vertical flutes'),x,y,0)
 box('Countertop',x,y,z-.032,w+.13,.863,.064,cream if isB else ash,.016)
 paper(x-.813,y+.038,z)
 mug(x+.866,y-.177,z,terra)
 # Compact card stand and three returned parcels.
 box('Organizer',x-.327,y-.22,z+.093,.253,.141,.186,pine,.007)
 for j in range(4):rod('Pencil',(x-.422+j*.055,y-.22,z+.154),(x-.422+.057*j,y-.203,z+.26+U(-.027,.038)),.0053,book[8+j])
 if drop:
  for j in range(3):
   box('Delivery file',x+.594,y+.154,z+.025+.05*j,.313,.203,.05,book[3+j],.004,.061*j)
 else:monitor(x+.477,y-.047,z,0)
def bench(x,y,angle=0):
 for sign in [-1,1]:
  for edge in [-1,1]:
   u=sign*.917;v=.269*edge
   tube('Leg',x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle),.09,.034,.18,nickel)
 box('Bench base',x,y,.248,2.214,.805,.245,walnut,.028,angle)
 for j in [-1,0,1]:
  u=j*.726
  box('Seat',x+u*cos(angle),y+u*sin(angle),.419,.715,.763,.152,terra,.064,angle)
  box('Back',x+u*cos(angle)-.328*sin(angle),y+u*sin(angle)+.328*cos(angle),.663,.717,.197,.577,terra,.066,angle)
def deskbay(x,y,variant):
 box('Desk',x,y,.729,3.073,1.663,.042,ash if variant else cream,.008)
 for i in [-1,1]:
  for j in [-1,1]:
   box('Desk leg',x+1.393*i,y+.698*j,.353,.063,.061,.706,steel,.003)
  box('Cable tray',x,y+.282*i,.654,2.86,.171,.108,shade,.005)
 box('Fabric screen',x,y,.969,2.948,.053,.474,terra,.009)
 for i in [-1,1]:
  for j in [-1,1]:
   xx=x+i*.761
   monitor(xx,y+.269*j,.75,pi if j>0 else 0)
   chair(xx+U(-.09,.091),y+j*1.241,(pi if j>0 else 0)+U(-.188,.201),terra if j!=i else seat)
   if j==i:paper(xx+.486*j,y+.51*j,.75)
   else:mug(xx+.482*j,y+.316*j,.75)
def roundtable(x,y):
 tube('Satin base',x,y,.039,.48,.078,bronze,.367,.008,30)
 tube('Column',x,y,.369,.128,.606,frame,.117,.007,24)
 tube('Round top',x,y,.71,1.061,.08,ash,1.061,.012,42)
 for i in range(5):
  a=2*pi*i/5
  chair(x+1.437*cos(a),y+1.437*sin(a),a+pi/2+U(-.124,.131))
  if i%2==0:mug(x+.683*cos(a),y+.683*sin(a),.75)
 paper(x-.319,y+.061,.75)
def cabinet(x,y,w,n):
 g=Batch()
 g.cub(0,0,.411,w,.517,.822,pine if isB else veneer)
 g.cub(0,0,.845,w+.061,.579,.046,cream)
 for j in range(n):
  u=(j-(n-1)/2)*w/n
  g.cub(u,-.269,.429,w/n-.007,.023,.752,ash)
  g.cub(u,-.287,.683,.172,.029,.018,nickel)
 for j in range(10):
  u=-w*.399+.069*j;h=U(.219,.345)
  g.cub(u,.037,.868+h/2,.066,.261,h,book[j%8])
  g.cub(u,-.095,1.021,.04,.004,.077,milk)
 put('Low storage',g.end('Filing cabinet'),x,y,0)
 indoor_tree(x+w*.317,y,.868,.151,.631)
def art(x,y,z,w,h):
 g=Batch()
 g.cub(0,0,0,w,.047,h,frame);g.cub(0,-.026,0,w-.043,.021,h-.043,milk)
 for i in range(8):
  d=h*(.22+.401*abs(sin(i*.592+.44)))
  g.cub(w*(i-3.5)*.101,-.042,d/2-h*.328,w*.091,.008,d,book[(i+4+(not isB)*6)%14])
 put('Art print',g.end('Art print'),x,y,z)
