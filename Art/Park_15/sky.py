"""A tower. Recessed north loggia on the existing 6F datum and walkable maintenance perimeter on the existing roof."""
from pathlib import Path
TAG='Sky'
R=Path(__file__).resolve().parent
for script in ['kit.py','design.py','common.py']:exec(compile((R/script).read_text(),script,'exec'))
sandstone=mat('Deck stone','c4b89f',.617,.06,33,tile=.812)
moss=mat('Planter soil','483c28',.858,0,21)
ribbon=mat('Thin edge','f4bf71',.406,.21,0,('Night','.17+3.2*u'))
greens=[mat('Shrub '+str(i),c,.753,0,11) for i,c in enumerate(['41552c','68833b','7d914b','405937','aeae62','547649'])]
def planter(x,y,z,w):
 box(x,y,z+.193,w,.787,.386,blackwood)
 box(x,y,z+.384,w+.06,.863,.067,cream)
 box(x,y,z+.425,w-.069,.716,.03,moss)
 for j in range(6):box(x,y+.396,z+.067+.049*j,w+.016,.023,.041,oak)
 for i in range(int(w*93)):
  a=x+U(-w*.465,w*.465);c=y+U(-.321,.31);f=U(.19,.791);theta=U(0,pi*2)
  h=U(.089,.38);v=U(.023,.095)
  def vtx(t,u,l):return (a+t*h*cos(theta)-u*v*sin(theta),c+t*h*sin(theta)+u*v*cos(theta),z+.431+l*f)
  geom([vtx(0,0,0),vtx(.57,1,.786),vtx(1,0,1),vtx(.57,-1,.786),vtx(.477,0,.87)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],rng.choice(greens))
def rail(a,c,u,v,z,panels=False):
 n=math.ceil(math.hypot(a-u,c-v)/1.48)
 for i in range(n+1):
  x=a+(u-a)*i/n;y=c+(v-c)*i/n
  post(x,y,z,.082,.094,black,12);post(x,y,z,1.194,.03,steel)
 for l in ([.15,1.143] if panels else [.134,.407,.696,.946,1.137]):tube((a,c,z+l),(u,v,z+l),.023,steel)
 if panels:
  for i in range(n):
   def pos(j):return a+(u-a)*j/n,c+(v-c)*j/n,z+.655
   beam(*pos(i+.031),*pos(i+.969),.021,.986,smoke)
 tube((a,c,z+1.194),(u,v,z+1.194),.044,brass if panels else zinc)
group('01 Tower transfer')
elevator(-13.46,-20,D,'office','office6');elevator(-10.64,-20,D,'office','office6',True)
# North-facing breezeway wraps both ends of the lift core.
block(-27.38,-25.41,3.37,-6.01,D-.024,.029,slate)
block(-27.28,-25.41,3.41,-6.12,D+3.119,.057,wall)
for a in [-27.109,3.14]:box(a,-15.719,D+1.567,.163,19.094,3.134,wall)
for x in [-20.11,-3.785]:
 box(x,-25.244,D+1.571,14.38,.207,3.142,blackwood)
 for j in range(48):box(x-6.913+j*.29,-25.083,D+1.568,.109,.143,3.136,oak)
box(-12,-25.13,D+1.58,2.633,.288,3.16,wall)
for x in [-22.621,-17.19,-12.112,-7.098,-1.247]:
 for y in [-22.857,-14.48]:
  box(x,y,D+3.049,3.85,.104,.049,warmlight)
  light(x,y,D+2.981,2.786,1.2,86,(1,.842,.667))
box(-12.046,-16.996,D+1.6,5.681,.239,3.188,wall)
for i in range(49):box(-14.754+i*.113,-16.842,D+1.518,.044,.081,3.036,blackwood)
overhead('sky',-17.924,-15.733,D+2.563,0,-1,3.134,.407)
firebox(-15.026,-19.137,D,-1)
flush('Inside lobby',.004)
group('02 Open northern loggia')
for a,u in [(-27.24,-19.45),(-16.57,-7.62),(-4.792,3.26)]:
 box((a+u)/2,-11.964,D+1.58,u-a,.034,3.16,smoke)
 box((a+u)/2,-11.964,D+1.028,u-a,.061,.066,brass)
 n=math.ceil((u-a)/1.71)
 for i in range(n+1):box(a+i*(u-a)/n,-11.964,D+1.554,.075,.162,3.108,steel)
for x in [-18.011,-6.205]:
 fixedsign('sky',x,-12.002,D+2.775,0,-1,2.8,.527,ink,.41)
 for a in [-1,1]:
  box(x+a*1.369,-11.171,D+1.199,.037,1.465,2.391,smoke)
  box(x+a*1.361,-10.45,D+1.199,.067,.057,2.391,brass)
  box(x+a*1.369,-11.152,D+1.085,.093,1.362,.04,cham)
for y in [-11.63,-6.986]:
 box(-12,y,D+.008,29.099,.125,.006,steel)
 for i in range(330):box(-26.368+i*.087,y,D+.011,.039,.131,.003,zinc)
for i in range(101):
 x=-26.536+i*.291
 box(x,-9.01,D+2.983,.064,5.784,.167,oak if i%5 else blackwood)
for y in [-6.813,-11.188]:
 box(-12.001,y,D+2.846,29.45,.097,.039,ribbon)
for x in [-26.444,-21.696,-14.644,-9.423,-2.329,2.416]:
 box(x,-6.86,D+1.593,.384,.497,3.169,cream)
 box(x,-6.86,D+.112,.437,.543,.221,steel)
 for y in [-7.122,-6.598]:
  box(x,y,D+1.662,.111,.036,2.892,brass)
  box(x,y,D+1.696,.066,.052,.636,ribbon)
 light(x,-8.16,D+2.687,2.883,.861,79,(1,.682,.42),'Night')
rail(-26.982,-6.36,2.99,-6.36,D,True)
for x,w in [(-24.101,3.343),(-12.006,4.011),(-.01,3.49)]:planter(x,-7.359,D+.009,w)
for x in [-23.986,-12,-.02]:
 for j in range(6):box(x,-8.027+j*.073,D+.493,2.927,.065,.061,oak)
 for dx in [-1.132,1.132]:box(x+dx,-7.852,D+.243,.08,.393,.486,black)
 for y in [-7.908,-8.019]:box(x,y,D+.086,2.75,.044,.043,ribbon)
for x in [-24.1,-12.84,-.64]:
 for d in [-1,1]:
  u=x+.343*d
  post(u,-7.903,D+.534,.147,.049,ivory,16);post(u,-7.903,D+.677,.018,.069,blackwood,16)
 for i in range(6):box(x+.046,-7.964,D+.528+.006*i,.29,.141,.006,wall,.123-.041*i)
for x in [-25.746,-13.976,1.931]:scars(x,-9.744,D+.004,48,1.146)
flush('Brass corners deck furniture and planters')
group('03 Roof stair head and landing')
# Landing behind the existing screened roof plant. South portal cut through the P04 parapet housing.
elevator(-13.46,-20,H,'plant','roof')
block(-18.91,-29.36,-5.089,-17.1,H-.014,.022,sandstone)
for x in [-14.924,-11.929]:box(x,-24.375,H+1.65,.123,9.26,3.308,wall)
for x in [-14.638,-12.276]:
 box(x,-28.968,H+1.361,.143,.236,2.72,steel)
 for z in [.15,1.221,2.385]:box(x,-29.087,H+z,.084,.044,.137,cham)
 box(x,-27.966,H+1.273,.094,1.893,2.545,palette['pine'])
 box(x-(-.073 if x<-14 else .073),-27.98,H+1.08,.08,1.092,.04,zinc)
box(-13.46,-28.942,H+2.699,2.419,.316,.193,steel)
fixedsign('plant',-13.46,-29.227,H+2.992,0,-1,3.446,.51,ink,.382)
fixedsign('permit',-13.46,-28.806,H+2.899,0,1,2.707,.457,ink,.31)
for y in [-21.937,-26.183]:
 box(-13.46,y,H+3.112,1.892,.166,.047,ice)
 light(-13.46,y,H+3.012,1.77,.661,131)
for y in [-29.836,-30.087]:
 box(-13.46,y,H+.005,2.272,.172,.008,zinc)
 for j in range(34):box(-14.556+.066*j,y,H+.01,.039,.145,.002,steel)
for x in [-18.91,-5.13]:
 for i in range(30):box(x,-28.777+.395*i,H+1.687,.261,.028,3.377,black)
 for z in [1.474,2.146,2.267]:
  tube((x,-29.46,H+z),(x,-16.534,H+z),.052,copper if z<2 else zinc)
flush('Bulkhead and metalwork',.005)
group('04 Roof perimeter')
# Keep the existing 2.55 m radius corners clear. Flashings, inspection lanes, maintenance bridge.
corners=[]
for x,y,a in [(3.45,-39.45,-90),(3.45,-8.55,0),(-27.45,-8.55,90),(-27.45,-39.45,180)]:
 for i in range(8):
  t=math.radians(a+90*i/7);corners.append((x+2.14*cos(t),y+2.14*sin(t)))
for a,c in zip(corners,corners[1:]+corners[:1]):
 rail(*a,*c,H);beam(*a,H+.075,*c,H+.075,.229,.15,pore)
for i in range(17):
 a=-27.886+i*1.986
 box(a,-24,H+.002,.016,32.223,.003,steel)
 box(-12,-39.886+i*1.986,H+.002,32.323,.016,.003,steel)
for a,c,u,v in [(-26,-31.76,2,-31.76),(-22,-14,2,-14),(-22,-14,-22,-31.76),(1.96,-14,1.96,-31.76),(-13.46,-31.76,-13.46,-29.15)]:
 beam(a,c,H+.005,u,v,H+.005,1.437,.005,sandstone)
 for k in [-1,1]:
  dx=.711*k if a==u else 0;dy=.711*k if c==v else 0
  beam(a+dx,c+dy,H+.009,u+dx,v+dy,H+.009,.055,.003,safety)
for x in [-25.921,-22.773,-19.624,-16.475,-10.177,-7.028,-3.879,-.729,2.42]:
 y=-36.41
 box(x,y,H+.173,2.398,3.66,.346,pore)
 for j in [-1,1]:
  box(x+j*.699,y,H+.458,.153,3.859,.235,steel)
 box(x,y,H+1.239,2.057,3.451,1.389,zinc)
 for dx in [-1,1]:
  for j in range(19):
   box(x+dx*1.037,y,H+.626+j*.064,.041,3.37,.036,steel)
  box(x+dx*.666,y+1.764,H+1.307,.856,.101,1.152,pearl)
  box(x+dx*.673,y+1.833,H+1.595,.373,.031,.191,ink)
  for z in [1.015,1.343]:box(x+dx*.392,y+1.859,H+z,.043,.093,.177,steel)
 for dy in [-.781,.781]:
  post(x,y+dy,H+1.935,.061,.667,black,32)
  for a in range(6):
   t=a*pi/3
   box(x+.29*cos(t),y+dy+.29*sin(t),H+2.015,.55,.149,.037,zinc,t+.354)
  post(x,y+dy,H+2,.058,.142,steel,20)
  for a in range(12):
   t=a*pi/12
   tube((x-.628*cos(t),y+dy-.628*sin(t),H+2.077),(x+.628*cos(t),y+dy+.628*sin(t),H+2.077),.012,steel,5)
  for j in range(20):
   a=j*pi/10
   for r in [.321,.642]:tube((x+r*cos(a),y+dy+r*sin(a),H+2.079),(x+r*cos(a+pi/10),y+dy+r*sin(a+pi/10),H+2.079),.014,steel,5)
for x in [-25.277,-24.849,-24.432,-24.183]:
 tube((x,-27.347,H+.43),(x,-12.051,H+.43),.111,zinc,14)
 for j in range(10):tube((x,-12.059-j*1.598,H+.43),(x,-12.133-j*1.598,H+.43),.137,steel)
for x in [-28,4]:
 for y in [-37,-11]:
  post(x,y,H+.01,2.49,.057,zinc)
  post(x,y,H+2.44,.223,.099,red)
  box(x,y,H+1.939,.439,.231,.139,ink)
  light(x,y,H+1.866,.43,.53,47,(1,.67,.416),'Night')
for x in [-25,-20,-11,-4,2]:scars(x,-31.922,H+.009,82,1.237)
flush('Plant deck fans and guardrail')
cameras([
 ('Loggia',(-18.312,-9.272,D+1.53),(-7.105,-7.051,D+1.37),20,.044),
 ('Breeze',(-17.996,-13.748,D+1.53),(-18.21,-6.521,D+1.401),19.7,.071),
 ('Roof',(-16.046,-31.56,H+1.53),(-5.879,-34.911,H+1.679),19,.033),
 ('Plant',(-19.978,-32.457,H+1.53),(-13.416,-28.349,H+1.535),21,.065)])
save()
