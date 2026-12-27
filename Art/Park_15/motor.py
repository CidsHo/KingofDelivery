"""Two garage decks, a continuous approach from the south road and an internal two-way ramp."""
from pathlib import Path
TAG='Motor'
R=Path(__file__).resolve().parent
for script in ['kit.py','design.py','common.py']:exec(compile((R/script).read_text(),script,'exec'))
s.view_settings.exposure=.16
blue=palette['blue'];mint=palette['pine']
zebra=mat('Worn lane enamel','e9c45f',.54,.14,31)
plum=mat('B3 enamel','a5543d',.45,.117,18)
grit=mat('Brushed grade','6d6b62',.67,.04,74)
scuff=mat('Rubber transfer','565856',.64,.08,56)
lamp=mat('Park fluorescent','d7edff',.35,0,0,('Service','6.1*u'))
with b.data.libraries.load(str(R/'Blocks/Props.blend'),link=False) as (src,dst):
 dst.meshes=sorted([n for n in src.meshes if n.startswith(('Props Compact','Props Estate','Props Saloon','Props Van'))])
vehicles=dst.meshes
print('VEHICLES',len(vehicles),flush=True)
assert len(vehicles)>5
def stake(x,y,z):
 post(x,y,z,.035,.131,ink,14);post(x,y,z+.035,.889,.071,black,14)
 for i in range(3):post(x,y,z+.483+i*.152,.084,.073,safety,14)
def tube_light(x,y,z,w=2.43,power=108):
 box(x,y,z,w,.231,.098,steel)
 for i in (-1,1):tube((x-w*.49,y+.052*i,z-.076),(x+w*.49,y+.052*i,z-.076),.034,lamp,8)
 for k in (-1,1):post(x+w*.42*k,y,z,.396,.014,zinc)
 light(x,y,z-.147,w,.91,power,(.762,.883,1))
def segment(x,y,z,end,h,k):
 # Sidewalls and paint follow grade on the same profile as the deck.
 length=abs(y-end)
 beam(x,y,z-.13,x,end,h-.13,6.88,.26,grit)
 for x0 in (x-.058,x+.058):beam(x0,y,z+.003,x0,end,h+.003,.077,.006,zebra)
 for a in (-1,1):
  xx=x+a*3.369
  beam(xx,y,z+.135,xx,end,h+.135,.177,.27,basalt)
  beam(xx,y,z+.273,xx,end,h+.273,.172,.019,zebra)
  hh=3.619 if k==2 else 4.194
  hi=hh*.5-.304
  if k==0:
   top=.95 if y < -31.06 else -.237
   geom([(xx+a*.179+.0935*m,v,w) for t in [0,1] for m,v,q in [(-1,y,z),(1,y,z),(1,end,h),(-1,end,h)] for w in [top if t else q-.308]],cube,pore)
  else:beam(xx+a*.179,y,z+hi,xx+a*.179,end,h+hi,.187,hh,pore)
  for off,ma in [(1.011,blue if k<2 else plum),(1.263,wall),(1.324,wall)]:
   beam(xx+a*.064,y,z+off,xx+a*.064,end,h+off,.056,.299 if off<1.2 else .022,ma)
  beam(xx-a*.293,y,z+.006,xx-a*.293,end,h+.006,.088,.003,tape)
 for i in range(max(1,int(length/.184))):
  q=(i+.5)/max(1,int(length/.184));v=y+(end-y)*q;zz=z+(h-z)*q
  for a in [-1,1]:
   box(x+a*1.672,v,zz+.002,2.932,.027,.005,steel if i%9==0 else pore,.038*a)
  if i%9==0:
   for a in (-1,1):
    xx=x+a*3.348
    box(xx,v,zz+1.026,.046,.14,.127,gold)
    if i%27==0:
     box(xx,v,zz+2.002,.108,.892,.112,lamp)
     light(xx-a*.48,v,zz+2.473,.81,1.47,54)
def radius_band(cx,cy,z,r1,r2,h,m):
 for j in range(56):
  points=[]
  for r,l in [(r1,j),(r2,j),(r2,j+1),(r1,j+1)]:
   a=pi*l/56;points.append((cx+r*cos(a),cy+r*sin(a)))
  geom([(x,y,v) for v in [z-h,z] for x,y in points],cube,m)
group('01 South road')
block(-44.22,-60,-36.58,-53.45,-.127,.127,pave)
for x in [-43.912,-36.889]:
 box(x,-42.218,.512,.159,22.471,1.024,pore)
 box(x,-42.218,1.076,.23,22.496,.113,steel)
 for j in range(8):box(x,-52.669+2.98*j,1.085,.138,.375,.021,warmlight)
box(-40.4,-31.051,.496,7.16,.156,.995,pore)
box(-40.4,-31.051,1.07,7.28,.22,.15,steel)
# Entry canopy, sign faces, clearance chain and raised gates.
for x in [-43.856,-36.944]:
 for y in [-53.35,-48.991,-44.52]:
  box(x,y,1.864,.179,.221,3.742,steel)
  for i in range(7):box(x,y,.263+i*.112,.195,.24,.048,safety)
box(-40.4,-49.094,3.675,7.446,9.409,.151,smoke)
for j in range(11):box(-40.4,-53.659+.921*j,3.578,7.431,.091,.176,steel)
for i in [-1,1]:
 box(-40.4+i*3.635,-49.067,3.683,.138,9.517,.288,steel)
 box(-40.4+i*2.66,-49.175,3.411,.064,9.326,.036,warmlight)
for xx,title in [(-42.113,'parkOut'),(-38.676,'parkIn')]:
 fixedsign(title,xx,-53.792,3.222,0,-1,3.416,.792,ink,.467)
 fixedsign('up' if xx< -40 else 'lower',xx,-53.701,3.222,0,1,3.41,.78,ink,.398)
 for i in [-1,1]:post(xx+i*1.124,-53.87,2.479,.44,.01,zinc)
 for j in range(14):box(xx-1.365+j*.21,-53.866,2.427,.21,.081,.115,black if j%2 else safety)
 fixedsign('height',xx,-53.927,2.505,0,-1,1.946,.303,ink,.19)
 light(xx,-51.432,3.147,2.33,1.68,96,(1,.72,.47),'Night')
for j in range(13):box(-43.589+j*.527,-57.25,.003,.269,2.396,.006,tape)
for j in range(69):box(-43.783+j*.099,-53.777,.005,.061,.325,.009,steel)
box(-40.4,-54.416,.094,.374,1.931,.188,deep)
for xx in [-40.4,-43.648,-37.167]:
 box(xx,-54.06,.559,.221,.4,1.154,safety)
 box(xx,-54.06,1.132,.236,.375,.292,ink)
 box(xx,-54.263,1.169,.137,.029,.069,pin if xx> -42 else red)
 box(xx,-54.099,1.829,.046,.069,2.035,zinc)
 box(xx,-54.074,2.679,.142,.248,.139,black)
for x in [-43.985,-36.828]:
 for y in [-55.312,-58.825]:stake(x,y,0)
for j in range(3):
 paint(-38.671,-55.577-j*1.772,.008,pi/2,.668,tape)
 paint(-42.083,-55.577-j*1.772,.008,-pi/2,.668,tape)
flush('Street curb and height stop',.006)
for j,(x,points) in enumerate(drive):
 group('02 Ramp '+str(j+1))
 for (a,c),(u,v) in zip(points,points[1:]):segment(x,a,c,u,v,j)
 if j==0:
  # retaining wall wedge up to the pavement
  for xx in [-43.935,-36.863]:
   box(xx,-35.516,-1.875,.116,35.86,3.74,pore)
 if j==1:
  for xx in [-32.97,-25.92]:box(xx,-34.1,-5.958,.132,33.02,2.486,pore)
 if j==2:
  # Open two-storey well with a guard on the upper floor.
  for xx in [4.121,11.079]:box(xx,-29.751,P+.102,.151,29.45,1.989,pore)
 flush('Ramp '+str(j+1)+' graded surface')
group('03 Turn')
cx=-34.925;cy=-17.6
for r1,r2,h,m,off in [(1.928,9.02,.268,grit,0),(1.962,2.24,.208,deep,.209),(8.71,9.04,.212,deep,.21),(8.949,9.15,4.241,pore,3.969),(1.824,2.012,4.192,pore,3.961),(5.412,5.53,.004,safety,.004),(8.893,8.957,.366,blue,1.233),(8.646,8.742,.011,tape,.01),(2.238,2.341,.01,tape,.01)]:
 radius_band(cx,cy,-4.86+off,r1,r2,h,m)
for j in range(9):
 a=pi*(j+.5)/9
 x=cx+5.42*cos(a);y=cy+5.42*sin(a)
 tube_light(x,y,-1.989,1.823,116)
 for r in [8.824,2.076]:box(cx+r*cos(a),cy+r*sin(a),-3.791,.216,.077,.211,gold,a-pi/2)
# The first portal follows the falling grade to maintain vehicle clearance.
beam(-40.4,-31.05,-.633,-40.4,-17.6,-1.427,6.942,.141,wall)
# lower entry roof follows the grade, clear of upper public paving.
for x,pts in drive[1:2]:
 for (a,c),(u,v) in zip(pts,pts[1:]):beam(x,a,c+3.451,x,u,v+3.451,6.969,.163,pore)
radius_band(cx,cy,-1.368,1.84,9.105,.186,pore)
flush('Turning deck')
bays=[]
def deck(idx,z,ma,which):
 group('Deck '+which)
 top=idx==0;roof=z+3.42
 extent=(-44.4,-59.45,11.92,-4.42)
 void=(4.13,-44.4,11.069,-15.1)
 # Keep the return ramp in its own shell. Deck P is the ceiling over Q.
 islands(extent,[void,pit(stairs[2])] if top else [],z,.198,epoxy)
 if top:islands(extent,[(-32.976,-50.6,-25.93,-17.6),pit(stairs[1])],roof+.091,.204,pore)
 for x in [-44.388,11.88]:
  box(x,-31.927,z+1.697,.18,55.15,3.394,pore)
  for h,m in [(1.288,ma),(1.673,wall),(.206,steel)]:
   box(x,-31.927,z+h,.22,54.91,.576 if h>1 and m==ma else .103,m)
 for y in [-59.403,-4.487]:
  box(-16.24,y,z+1.72,56.482,.152,3.44,pore)
  box(-16.24,y,z+1.272,56.25,.199,.562,ma)
  for x in range(-41,12,4):box(x,y,z+1.703,.018,.215,3.365,steel)
 for x in [-37.881,-25.888,-18.923,-7.533,3.54]:
  for y in [-14.801,-23.369,-31.541,-39.714,-48.135]:
   if top and x==-25.888 and y<-17:continue
   box(x,y,z+1.686,.571,.581,3.372,pore)
   box(x,y,z+1.602,.59,.6,1.244,ma)
   box(x,y,z+.883,.595,.604,.085,tape)
   for a in [-1,1]:
    for k in [-1,1]:
     box(x+a*.265,y+k*.273,z+.405,.11,.113,.814,black)
     for j in range(4):box(x+a*.265,y+k*.273,z+.159+j*.164,.117,.12,.083,zebra)
    textface(which,'en',x+.301*a,y,z+1.609,(a,0),.604)
   for i in range(3):box(x+.051,y-.308,z+1.824-.096*i,.272-.045*i,.021,.038,cream)
 for y in [-14.801,-23.369,-31.541,-39.714,-48.135]:
  for a,u in [(-44.23,-33.317),(-25.491,3.911)]:
   if y< -41 and a>-30:continue
   box((a+u)/2,y,z+3.136,u-a,.46,.561,pore)
 # Lift apartment and smoke lobby. Faces north- and south-approach paths via the same junction.
 elevator(-13.46,-20,z,'office',which)
 elevator(-10.64,-20,z,'office',which,True)
 box(-12.09,-17.046,z+1.61,5.676,.226,3.241,ma)
 for x in [-15.451,-8.691]:
  box(x,-19.61,z+1.603,.209,5.591,3.206,ma)
  box(x,-22.42,z+1.562,.3,.399,3.124,cream)
  stake(x,-22.849,z)
 box(-12.045,-22.16,z+2.909,6.955,.374,.53,ink)
 fixedsign('office',-12.038,-22.374,z+2.891,0,-1,5.881,.471,ma,.364)
 box(-12.069,-20.703,z+.004,6.381,4.272,.008,slate)
 firebox(-15.713,-20.363,z,-1)
 light(-12.234,-21.566,z+2.67,4.921,.46,183,(1,.827,.603))
 for y in [-24.166,-41.047]:
  for i in range(27):box(-17.644+i*.597,y,z+.004,.306,1.75,.007,tape)
 for x in [-18.164,-16.662]:
  south=-42.215 if top and x>-18 else -48.141
  box(x,(south-16.885)*.5,z+.003,.083,-16.885-south,.005,zebra)
 for y in [-25.51,-31.69,-37.836,-43.937]:
  paint(-17.421 if y>-42 else -11.403,y,z+.005,pi/2,.847,tape)
 # Keep the pedestrian route east of the fire core at the south end.
 box(-10.951,-45.257,z+.002,1.58,6.415,.004,ma)
 for y in [-57.2,-52.425,-12.072,-6.545]:
  for j in range(14):line(-42+j*3.718,y,-39.918+j*3.718,y,z+.002,.089,tape)
 for i in range(11):
  line(-4.724,-49.8+i*3.47,-4.724,-48.076+i*3.47,z+.004,.083,zebra)
 for xx in [-36,-19,-11,3]:
  paint(xx,-54.834,z+.005,0 if top else pi,1.454,tape)
 for yy in [-18.6,-32.111,-47.5]:
  for xx in [-6.114,-3.323]:paint(xx,yy,z+.005,-pi/2 if xx<-5 else pi/2,1.36,tape)
 flush(which+' deck and cores',.006)
 # Two rows to the west of the central lane and a charging bank along the east.
 for row,(xx,first,num,orientation) in enumerate([(-40.89,-16.34,12,1),(-22.547,-16.34,12,1),(-10.956,-24.966,6,1),(.646,-16.34,12,-1)]):
  for j in range(num):
   yy=-26.475-2.498*j if row==2 else first-2.741*j
   gap=1.214 if row==2 else 1.329
   if row==2 and j>=6:continue
   if row==1 and j in (3,9):continue
   for v in [-1,1]:
    box(xx,yy+v*gap,z+.003,5.324,.071,.005,tape)
    box(xx+orientation*2.597,yy+v*(gap-.176),z+.003,.132,.392,.006,tape)
    box(xx-1.712*orientation,yy+v*.681,z+.05,.183,.539,.1,black)
    box(xx-1.712*orientation,yy+v*.681,z+.112,.152,.233,.024,zebra)
   if row==3 and j<5:
    box(3.684,yy,z+.606,.135,.17,1.212,steel)
    box(3.684,yy,z+1.297,.282,.413,.613,cream)
    box(3.53,yy,z+1.325,.041,.312,.121,black)
    box(3.504,yy,z+1.341,.023,.134,.013,pin)
    for it in range(16):
     def node(n):return (3.52,yy+.237*cos(pi*n/8),z+.698+.452*sin(pi*n/8))
     tube(node(it),node(it+1),.017,black,6)
   used=rng.random()<(.63 if top else .47)
   vehicle=''
   if used:
    mesh=rng.choice(vehicles)
    o=obj('Parked '+str(row)+'-'+str(j),mesh,(xx+U(-.078,.078),yy+U(-.049,.049),z+.004))
    o.rotation_euler.z=(pi if orientation==-1 else 0)+U(-.022,.022)
    vehicle=mesh.name
   else:
    for i in range(4):box(xx+U(-1.89,1.89),yy+U(-1,1),z+.002,U(.197,.684),U(.01,.046),.002,scuff,U(-.196,.196))
   bays.append([which,row,j,xx,round(yy,3),z,int(row==3 and j<5),vehicle])
 flush(which+' parking')
 # Suspended cable trays, mains, clamps, and damped pipe joints.
 for x,l,h in [(-35.919,-56.19,-9.047),(-20.13,-55.983,-7.399),(-3.209,-50.88,-7.7),(2.518,-54.7,-7.657)]:
  for i in range(3):
   q=x+i*.244
   tube((q,l,z+2.624),(q,h,z+2.624),.062 if i<2 else .04,copper if i!=1 else zinc,12)
   for j in range(12):
    y=l+(h-l)*j/12
    tube((q,y,z+2.624),(q,y+.119,z+2.624),.078 if i<2 else .053,rust,10)
    if i==0:
     box(x+.229,y,z+2.541,1.071,.042,.049,steel)
     for k in [-1,1]:post(x+.24+k*.423,y,z+2.54,.738,.012,steel)
  for dx in [1.12,1.57]:box(x+dx,(l+h)/2,z+2.69,.058,h-l,.126,zinc)
  for j in range(49):box(x+1.348,l+j*(h-l)/49,z+2.645,.485,.048,.064,steel)
 for x in [-35.425,-19.906,-3.577]:
  for y in [-10.277,-17.573,-26.135,-35.455,-43.502,-52.596]:tube_light(x,y,z+2.836,2.679,144)
 for x in [-40.2,-26.4,-11.09,5.2]:
  for y in [-8.52,-56.52]:tube_light(x,y,z+2.922,2.266,102)
 for y in [-14,-29.2,-45.264]:
  fixedsign('lower' if top else 'up',-4.393,y,z+2.608,0,-1,3.418,.433,ma,.325)
  for dx in [-1,1]:post(-4.393+dx*1.313,y,z+2.769,.498,.014,zinc)
 for y in [-17,-24,-34.33,-47]:
  scars(-3.164,y,z+.002,34,2.36)
 fixedsign('charge',2.381,-18.711,z+2.57,-1,0,3.461,.435,ma,.333)
 flush(which+' suppression vents and services')
deck(0,P,blue,'b2')
deck(1,Q,plum,'b3')
flight(stairs[1]);flight(stairs[2])
with (R/'Bays.csv').open('w',newline='') as h:
 w=csv.writer(h,lineterminator='\n');w.writerow('Floor Row Slot X Y Z Charger Vehicle'.split());w.writerows(bays)
cameras([
 ('Motor',(-16.016,-28.371,P+1.53),(-11.778,-21.682,P+1.633),20,.039),
 ('Charge',(-5.79,-28.37,P+1.53),(-.13,-21.34,P+1.466),21,.05),
 ('Lower',(-7.281,-37.368,Q+1.53),(-14.266,-43.53,Q+1.62),20.9,.032),
 ('Switchback',(-11.916,-43.66,M+1.53),(-16.774,-44.499,M-.14),19,.018),
 ('Slope',(-38.996,-35.508,-.912),(-39.691,-20.141,-3.599),22,.035),
 ('Turn',(-38.743,-19.21,-3.204),(-33.516,-11.47,-3.463),20,.065),
 ('Entry',(-35.558,-61.2,1.53),(-40.126,-52.02,1.989),22,.063)])
save()
