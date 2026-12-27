"""Treat rear elevations as functional player-facing facades. All local axes point outwards at -Y."""
groupname('Facades')
base=json.loads((R/'Data/Base.json').read_text());walls=[]
# Common louvre panel and expanded cap with visible bracket and drainage connections.
for x in [-.564,.564]:
 box(smoke,x,.021,.531,.034,.147,1.106)
for z in [0,1.062]:box(smoke,0,.02,z,1.164,.149,.037)
box(black,0,.088,.53,1.09,.031,1.045)
for j in range(21):box(bronze,0,.021,.036+j*.049,1.108,.158,.021)
stock('Air slot')
for z in [.009,2.74]:
 for x in [-.271,.271]:box(smoke,x,.017,z,.047,.104,.108)
for x in [-.279,.279]:box(smoke,x,-.021,1.356,.043,.13,2.768)
for i in range(6):
 x=(i-2.5)*.091
 box(wood,x,-.127,1.359,.068,.148,2.753)
 for z in [.147,2.53]:rod(al,(x,-.219,z),(x,-.203,z),.008)
stock('Timber baffle')
def rear(key,x,y,width,a):
 global origin
 origin=x,y,a
 walls.append([key,x,y,width,a])
 # Base rail, pilasters, horizontal cap and high shadow lines.
 for z,d,h,m in [(.269,.093,.477,tile),(.502,.112,.048,metal),(3.891,.135,.106,bronze),(4.111,.231,.193,smoke)]:
  box(m,0,-d*.51,z,width-.09,d,h)
 for side in [-1,1]:
  u=(width*.5-.49)*side
  cyl(metal,u,-.161,.117,.062,3.946)
  for z in [.316,1.462,2.781,3.877]:cyl(smoke,u,-.161,z,.072,.036)
  for z in [.352,2.977]:box(al,u,-.089,z,.057,.091,.064)
  box(smoke,u,-.046,.167,.427,.092,.243)
  use('Gully',u,-.312,.008,pi*.5,.638)
  box(smoke,u*.86,-.072,2.199,.182,.133,.477)
  box(lit,u*.86,-.15,2.2,.094,.032,.366)
 if key in ('R01','R02','R03'):
  # Keep existing roller shutters. Add ducting and individually patched cladding.
  for u in range(1,int(width)):
   x1=-width/2+u
   box(bronze,x1,-.017,1.917,.012,.027,3.619)
  for j in [-1,1]:
   U1=j*width*.32
   frame(U1,-.13,2.382,1.228,.454,'Dock0' if j<0 else 'Dock1')
  for j in range(4):rod(bronze,(-width*.48,-.091,3.355-j*.069),(width*.48,-.091,3.355-j*.069),.02)
 elif key=='R12':
  # Water garden elevation. Honed plinth, articulated vertical screen, two backlit panels.
  box(tile,0,-.044,2.111,width-.911,.085,3.866)
  for side in [-1,1]:
   for j in range(5):use('Timber baffle',side*(3.564+.623*j),-.133,.713)
   frame(side*2.252,-.133,2.071,1.305,1.827,'PosterTrail'if side<0 else 'PosterWater')
   box(lit,side*2.252,-.172,3.078,1.355,.214,.034)
   wash(side*2.251,-.751,3.415,12,1.74,(side*2.259,-.167,1.865),71)
  for z in [.604,3.688]:box(gold,0,-.184,z,width-.99,.106,.044)
  box(bronze,0,-.132,2.066,2.559,.063,1.063)
  sign('BandWater',0,-.17,2.078,2.458,.418,glow=.62)
  for j in range(14):box(gold,0,-.129,1.108+j*.069,2.805,.056,.017)
  box(lit,0,-.192,.645,width-1.109,.04,.021)
 else:
  # Assorted maintenance cabinets. Do not add fictitious doors to sealed shop walls.
  for j in range(max(2,int(width/2))):
   x1=(j+.5)*1.88-width*.478
   if x1<width*.474:box(smoke,x1,-.021,2.057,.013,.046,3.21)
  if width>7:
   use('Air slot',-width*.265,-.128,1.118)
   use('Air slot',-width*.265+1.221,-.128,1.118)
   frame(width*.176,-.133,2.236,1.053,1.431,'Poster'+('Trail' if int(key[1:])%2 else 'Metro'))
   box(smoke,width*.176,-.111,3.001,1.16,.243,.054)
   box(lit,width*.176,-.211,2.963,1.124,.034,.018)
   if width>10:use('Timber baffle',width*.344,-.146,.62)
 emit(key+' rear',.0025);origin=(0,0,0)
for key,(x,y,u,v) in base['sites'].items():
 if not key.startswith('R'):continue
 xa,ya,xb,yb=base['entrances'][key];mx=(xa+xb)/2;my=(ya+yb)/2
 if mx<x:rear(key,u,(v+y)*.5,v-y,pi/2)
 elif mx>u:rear(key,x,(v+y)*.5,v-y,-pi/2)
 elif my<y:rear(key,(x+u)/2,v,u-x,pi)
 else:rear(key,(x+u)*.5,y,u-x,0)
# Residential and office entrances. Sized to each individual wall bay.
for key,(x,y,u,v) in base['sites'].items():
 if key[0] not in 'HW':continue
 origin=(x+u)*.5,y,0
 office=key.startswith('W')
 height=3.92 if office else 3.1
 for side in [-1,1]:
  w=(u-x)*.5
  for i in range(3 if office else 2):
   xx=side*(w-1.112-.655*i);use('Timber baffle',xx,-.131,.159,sc=(1,1,1.206 if office else .956))
  box(bronze,side*w*.58,-.132,height-.25,w*.733,.18,.076)
  box(lit,side*w*.58,-.202,height-.289,w*.708,.024,.009)
  box(smoke,(w-.316)*side,-.072,height*.5,.186,.224,height-.021)
  if office:
   box(teal,side*8.644,-.115,2.491,2.56,.101,.674)
   sign('Gate'+key,side*8.644,-.182,2.49,2.482,.604,.0,.481)
  else:
   box(smoke,side*4.979,-.117,1.471,.173,.117,.476)
   box(lit,side*4.979,-.183,1.471,.084,.038,.363)
 box(metal,0,-.006,.011,3.605,.024,.008)
 emit(key+' facade return');origin=(0,0,0)
# Deep window lights and AC lines as instanced details at residential elevations.
for side in [-1,1]:
 box(al,.399*side,-.052,.09,.042,.297,.188)
 box(smoke,.399*side,.068,.264,.041,.043,.53)
box(cream,0,-.018,.357,.917,.371,.554)
rod(smoke,(-.107,-.216,.351),(-.107,-.206,.351),.228,38)
for j in range(19):
 a=tau*j/19
 rod(metal,(-.107,-.228,.351),(-.107+.218*cos(a),-.23,.351+.218*sin(a)),.0032,4)
for j in range(8):
 r=.047+.021*j
 for i in range(22):
  a=tau*i/22;c=tau*(i+1)/22
  rod(al,(-.107+r*cos(a),-.231,.351+r*sin(a)),(-.107+r*cos(c),-.231,.351+r*sin(c)),.0026,4)
for j in range(11):box(smoke,.289,-.211,.176+.035*j,.171,.013,.009)
rod(metal,(.391,-.044,.119),(.594,.14,.218),.026)
stock('Condenser')
for key,(x,y,u,v)in base['sites'].items():
 if key[0]!='H':continue
 w=(u-x)*.5
 for side in [-1,1]:
  origin=(x+u)*.5,(y if side<0 else v),0 if side<0 else pi
  for j in range(1,8):
   for k in [-1,1]:
    if rnd()<.36 or j>={'H04':7,'H07':6,'H08':7}.get(key,8):continue
    use('Condenser',k*(w-.821),-.207,3.1*j+.284,sc=.856)
 origin=(0,0,0)
for x,y,z,a in [(-74.68,-94.395,.034,0),(-51.894,-92.613,.014,.143),(48.916,-96.384,.019,-.014),(-113.228,-55.117,.012,.1)]:
 use('utility_box_02',x,y,z,a,.973)
for x,y,z,k in [(-72.355,-95.016,.015,'trashbag'),(-72.746,-95.221,.013,'trashbag'),(-66.866,-95.83,.017,'plastic_crate_01'),(-58.588,-94.307,.018,'plastic_crate_02'),(13.023,-95.512,.013,'plastic_crate_01'),(-43.661,-95.622,.01,'cardboard_box_01')]:
 use(k,x,y,z,U(-.34,.34),U(.88,1.043))
for x,y,k in [(-68.905,-93.967,'Dock0'),(-46.665,-94.078,'Dock1'),(13.335,-94.076,'Dock2')]:
 sign(k,x,y-.466,2.028,.645,.239)
(R/'Data/Rear.json').write_text(json.dumps(walls,indent=1))
