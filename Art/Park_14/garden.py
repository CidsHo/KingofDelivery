"""Terrain insets and grove. Decorative groundcover shares patch meshes instead of separate leaf objects."""
from pathlib import Path
TAG='Gardens'
R=Path(__file__).resolve().parent
exec(compile((R/'kit.py').read_text(),'kit','exec'))
rng=random.Random(2304);U=rng.uniform
with b.data.libraries.load(str(R/'Blocks/Ground.blend'),link=False) as (src,dst):dst.meshes=sorted([i for i in src.meshes if i.startswith('High canopy')])
trees=list(dst.meshes);assert len(trees)==4
# Slightly different species and season notes on the four existing trees.
leaves=[mat('Blade '+str(i),c,.73) for i,c in enumerate(['314d32','627732','9ba849','61904a','48643c','394e29','708635','b6ba61','57753f'])]
flower=[mat('Bloom '+str(i),c,.64) for i,c in enumerate(['f9f1d2','d78465','a798c1','e8bd42'])]
lawn=mat('Mown grass','769347',.8,0,2.68);shade=mat('Clover','49693b',.76,0,3.4)
aggregate=mat('Washed stone','b1a389',.7,.04,44)
soil=mat('Mulch','423928',.84,0,10)
water=mat('Shallow rill','345d58',.132,.64,8.7);pale=mat('Reflection','7dafa2',.236,.42)
edge=mat('Pale sawn granite','bdb5a4',.54,.04,18)
granite=mat('Grey coping','686e69',.62,.1,9)
slats=mat('Iroko','91633c',.45,.05,-4)
corten=mat('Red oxide','a55335',.52,.41,7)
sand=mat('Warm fallen leaf','c29652',.76)
# Branch ends and ground layer.
def tuft(n,kind):
 for j in range(n):
  a=U(0,6.28);radius=U(.02,.411)
  x=cos(a)*radius;y=sin(a)*radius
  w=U(.014,.054);h=U(.119,.447) if kind!='rush' else U(.24,.792)
  m=leaves[rng.randrange(0,6) if kind=='green' else rng.randrange(1,9)]
  ax,ay=cos(a+.8),sin(a+.8);p=w*ay;q=-w*ax;k=h*.32
  geom([(x,y,0),(x+k*ax-p,y+k*ay-q,.78*h),(x+ax*k*1.9,y+ay*k*1.9,h),(x+k*ax+p,y+k*ay+q,.84*h),(x+.21*k*ax,y+.21*k*ay,.63*h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],m)
  if kind=='bloom' and j%8==0:
   hh=h+.094
   tube((x,y,.013),(x,y,hh),.004,leaves[3],3)
   for t in range(5):
    u,v=cos(t*1.257)*.048,sin(t*1.257)*.048
    geom([(x,y,hh),(x+u*.64-v*.38,y+v*.64+u*.38,hh+.015),(x+u,y+v,hh+.03),(x+u*.64+v*.38,y+v*.64-u*.38,hh+.01)],[(0,1,2,3)],flower[int(radius*20)%4])
 return make(kind)
herbs=[tuft(83,'green'),tuft(71,'rush'),tuft(74,'bloom')]
areas=[];tlist=[];seats=0
def tree(x,y,z,k):
 o=obj('Canopy',rng.choice(trees),(x,y,z));o.scale=(k,k,k*U(.92,1.134));o.rotation_euler.z=U(0,2*pi)
 tlist.append([x,y,z,round(k,3),o.data.name])
def path(a,c,d,e,w,m,height=.006):
 beam(a,c,height-.002,d,e,height-.002,w,.004,m)
def oval(x,y,w,d,r):
 q=[]
 for a,c,t in [(w/2-r,d/2-r,0),(-w/2+r,d/2-r,1),(-w/2+r,-d/2+r,2),(w/2-r,-d/2+r,3)]:
  for j in range(10):
   ang=(t+j/9)*pi*.5;q.append((x+a+cos(ang)*r,y+c+sin(ang)*r))
 return q
def contour(name,x,y,w,d,r,z,m,brim,steps,treepts=(),space=1.37,kind='border'):
 rr=min(r,min(w,d)*.49);points=oval(x,y,w,d,rr)
 area=w*d-(4-pi)*rr**2
 areas.append([name,kind,x,y,w,d,round(rr,2),z,round(area,2),len(treepts)])
 # Crown surface and continuous curb with an inset base. Low lawns are open to foot traffic.
 geom([(a,c,z) for a,c in points],[tuple(range(len(points)))],m)
 for a,c in zip(points,points[1:]+points[:1]):
  if z>.014:
   beam(*a,z/2,*c,z/2,.168,z,brim)
   beam(*a,z+.012,*c,z+.012,.181,.051,edge)
   if z>.20:beam(*a,.067,*c,.067,.183,.062,granite)
  else:beam(*a,z,*c,z,.15,.006,brim)
 for a,c,k in treepts:tree(a,c,z,k)
 if steps:
  rw=w*.5-.34;rd=d*.5-.34
  for i in range(int(area*space)):
   xx=U(-rw,rw);yy=U(-rd,rd)
   if math.hypot(max(0,abs(xx)-rw+rr),max(0,abs(yy)-rd+rr))>rr:continue
   if steps==2 and min(rw-abs(xx),rd-abs(yy))>1.07:continue
   h=rng.choice(herbs if steps==1 else herbs[::2])
   o=obj('Swale',h,(x+xx,y+yy,z));k=U(.69,1.263)
   o.scale=(k,k,U(.73,1.19));o.rotation_euler.z=U(0,6.28)
 return points
def seat(x,y,a,length=2.62):
 global seats
 seats+=1
 def bx(u,v,z,w,d,h,m):
  box(x+u*cos(a)-v*sin(a),y+v*cos(a)+u*sin(a),z,w,d,h,m,a)
 for i in [-1,1]:
  bx(i*length*.37,0,.206,.086,.458,.412,steel);bx(i*length*.37,0,.406,.093,.603,.045,steel)
  bx(i*length*.37,.237,.615,.058,.04,.445,steel)
  bx(i*length*.37,-.027,.683,.049,.452,.057,steel)
  bx(i*length*.37,-.223,.553,.042,.042,.27,steel)
 for j in range(8):bx(0,(j-3.5)*.073,.447,length,.067,.044,oak if j%3 else slats)
 for j in range(4):bx(0,.2,.565+j*.08,length,.049,.069,slats)
 bx(0,-.184,.354,length*.72,.033,.033,warm)
def beacon(x,y):
 post(x,y,0,.705,.105,steel,12);post(x,y,.7,.148,.101,warm);post(x,y,.844,.065,.109,steel)
 light(x,y,.731,.372,.372,12,(1,.674,.365),'Night')
def placard(x,y,name):
 box(x,y,.585,1.372,.106,1.17,steel);box(x,y,1.068,1.379,.114,.043,brass)
 pair(name,x,y-.056,.812,(0,-1),.337)
 for i in range(5):box(x-.255,y-.058,.235+i*.033,.463+i%2*.122,.012,.011,teal)
group('01 East west promenade')
path(-76,7.526,51,7.526,2.43,pave)
for y in [6.267,8.778]:
 path(-76,y,51,y,.08,granite)
 for x in range(-73,51,4):box(x,y,.009,.486,.079,.003,brass)
for x in [-61,-12,29]:
 path(x,-.34,x,14.755,2.816,pave,.009)
 for k in [-1,1]:path(x+k*1.48,-.35,x+k*1.48,14.75,.136,granite)
for i in range(840):
 x=U(-75,49);y=U(5.9,9.433)
 if -14<x<-10 or -63<x<-59 or 27<x<31:continue
 geom([(x-.022,y-.01,.0113),(x+.032,y+.024,.0116),(x+.013,y+.051,.0115)],[(0,1,2)],sand if i%3 else soil)
flush('Paved axial walk')
# Alternating openings keep sight lines between the canopies, porch, gates and north mall door.
for i,(x,y,w,d) in enumerate([(-70.63,3.205,11.34,4.71),(-69.867,11.658,12.36,4.64),(-49,11.605,5.44,4.335),(-40.715,11.762,8.406,4.605),(-31.3,3.41,18.644,4.578),(-17.598,3.318,5.956,4.486),(-24.184,11.666,16.478,4.815),(-1.157,11.332,17.951,4.022),(13.535,3.783,19.113,3.593),(38.096,3.695,12.473,4.31),(42.366,11.703,7.684,4.209)]):
 if i==8:x=15.876;w=16.674
 n=4 if i==6 else max(1,int(w/4.4))
 planted=[(x+(q-(n-1)/2)*(4.1 if i==6 else 4.48),y+U(-.63,.63),U(.885,1.28)) for q in range(n)]
 contour('Promenade %02d'%i,x,y,w,d,1.557,.265,shade,granite,1,planted,1.14)
 if i in [0,3,4,6,7,8,9]:
  seat(x,y-d*.5-.427 if y>7 else y+d*.5+.427,0 if y>7 else pi)
  beacon(x+w*.5-.12,y-.45)
flush('Curved planters and seating')
group('02 Central lawn')
# Low grass carpet can be crossed at grade. Raised terraces are restricted to the north edge.
contour('Central lawn',-2.134,28.152,22.21,23.74,6.54,.0067,lawn,granite,0,kind='lawn')
for j in range(11700):
 x=U(-13.013,8.65);y=U(16.59,39.75)
 if math.hypot(max(0,abs(x+2.13)-4.38),max(0,abs(y-28.15)-5.04))>6.18:continue
 a=U(0,pi);w=U(.021,.062);h=U(.019,.051)
 geom([(x-w*cos(a),y-w*sin(a),.007),(x+w*cos(a),y+w*sin(a),.007),(x+.027,y+.026,h)],[(0,1,2)],rng.choice(leaves[1:5]))
flush('Turf visual tufts')
# A sweeping low amphitheatre, broad enough for lunchtime groups.
for j in range(3):
 rad=10.4+j*.916;z=.348+j*.316
 def pt(t):return (-2.1+sin(t)*rad,26.28+cos(t)*rad)
 for i in range(32):
  a,c=pt((i-16)*.0472),pt((i-15)*.0472)
  beam(*a,z*.5,*c,z*.5,.927,z,edge)
  for q in range(5):
   old=rad;rad+=.162*(q-2);p1,p2=pt((i-16)*.0472),pt((i-15)*.0472);rad=old
   beam(*p1,z+.023,*p2,z+.023,.153,.049,slats if q%2 else oak)
  if i%3==0:
   old=rad;rad-=.475;a,c=pt((i-16)*.0472),pt((i-15)*.0472);rad=old
   beam(*a,z-.092,*c,z-.092,.027,.043,warm)
for x,y,k in [(-12.23,23,1.35),(-11.6,29,1.04),(-11.6,35,1.27),(-8.55,39.85,1.12),(-2.46,41,1.28),(3.72,40.32,1.134),(7.56,34.55,1.343),(8.17,27.34,1.25),(6.608,20.301,1.135),(-7.37,18.513,1.04)]:
 tree(x,y,.006,k);post(x,y,0,.012,.765,soil,20)
for x,y in [(-9,17),(5.125,17),(9.311,34.86),(-12.7,30),(-6,41.61),(2,41.61)]:beacon(x,y)
placard(-9.86,15.867,'lawn')
flush('Lawn terraces')
group('03 Reading grove')
contour('C reading grove W',-39.095,29.961,6.058,24.85,2.53,.242,shade,granite,1,[(-39.41,t,U(.93,1.32)) for t in [20,25,30.45,35.83,40]],1.21)
contour('C reading grove E',-30.05,30,4.534,24.865,1.895,.246,shade,granite,1,[(-29.99,t,U(.82,1.12)) for t in [19.1,24.33,29.5,36.31,40]],1.12)
path(-34.101,15.8,-34.101,44.12,3.555,aggregate,.008)
for j in range(182):
 box(-34.101,16.11+j*.151,.009,3.471,.144,.008,oak if j%5 else slats)
for t in [19.847,25.2,31.687,37.891]:
 for k in [-1,1]:
  box(-34.101+k*1.61,t,1.556,.114,.133,3.112,steel)
  box(-34.101+k*1.61,t,2.32,.126,.147,.177,warm)
 box(-34.101,t,3.171,4.286,.159,.213,steel)
for y in [21.38,27.194,33.784,39.97]:seat(-35.243,y,pi*.5)
for x in [-35.684,-32.475]:
 box(x,29.392,3.276,.185,21.33,.188,steel)
 box(x,29.392,3.154,.046,21.225,.054,warm)
for j in range(106):box(-34.101,18.848+j*.2,3.43,4.63,.086,.205,oak)
for y in [21,26.7,32,37.6]:light(-34.101,y,3,2.5,2.75,85,(1,.747,.462),'Night')
placard(-36.633,16.759,'garden')
flush('Pergola and decks')
group('04 Eastern rain garden')
# Two shallow planted basins, with a dry boardwalk between them.
pond=random.Random(9412)
for n,y in enumerate([-45.53,-34.91]):
 z=.104
 contour('East catchment '+str(n+1),28.116,y,14.936,8.08,3.112,z,water,granite,0,kind='water')
 for i in range(110):
  x=U(-6.436,6.436)+28.116
  dy=U(-2.695,2.695)
  box(x,y+dy,z+.0012,U(.072,.64),U(.003,.013),.001,pale,U(-.163,.147))
 for i in range(115):
  t=2*pi*i/115;x=28.116+6.77*cos(t);q=y+3.614*sin(t)
  post(x,q,z-.04,U(.04,.413),U(.078,.354),rng.choice([granite,aggregate,edge]),7)
  height=U(.86,1.526)
  # Vary the depth and height of each clump. Keep gaps between the stone margins.
  fullness=.5+.26*cos(5*t+1.31*n)+.19*cos(11*t-.84)
  if fullness<.27 or pond.random()<.12:continue
  along=pond.uniform(-.18,.18);inset=pond.uniform(-.29,.04)
  o=obj('Reeds',herbs[pond.choice([1,1,1,0,2])],(x+inset*cos(t)-along*sin(t),q+inset*sin(t)+along*cos(t),z-.014))
  o.scale=(pond.uniform(.54,1.01),pond.uniform(.65,1.05),height*(.35+.52*fullness))
  o.rotation_euler.z=pond.uniform(0,2*pi)
for x in [17.587,38.069]:
 contour('Ornamental reeds',x,-38.816,3.376,20.188,1.488,.261,shade,edge,1,[(x,y,U(.894,1.31)) for y in [-46,-40.57,-35.29,-30.74]],1.27)
for j in range(110):
 x=19.50+j*.156
 box(x,-40.219,.006,.151,2.239,.012,oak if j%3 else slats)
for y in [-41.393,-39.045]:
 box(28.09,y,.112,15.493,.106,.224,steel)
 box(28.09,y,.231,15.618,.122,.033,warm)
 for k in range(9):post(20.33+k*1.934,y,.06,.847,.027,zinc)
 tube((20.33,y,.915),(35.81,y,.915),.044,oak)
 for h in [.35,.54,.73]:tube((20.33,y,h),(35.81,y,h),.009,zinc)
for x in [23.74,29.04,33.214]:seat(x,-29.893,pi)
for y in [-49.33,-42.61,-37.82,-30.03]:
 for x in [20.54,35.818]:beacon(x,y)
placard(33.909,-50.034,'rain')
flush('Ripples dry walk and steel rail')
group('05 Orchard')
# East arcade, planted setback of the restaurant row, and a lane to the C tower.
for i,(x,y,w,d,n) in enumerate([(17.364,-21.142,4.391,11.685,2),(31.042,-21.651,16.09,6.185,3),(18.057,-5.425,6.759,10.309,2),(35.181,-1.605,19.764,3.313,4),(-40.667,-28.566,3.394,21.98,4),(-40.108,-15.479,4.104,3.54,1),(53.925,6.613,12.31,6.53,3),(-31.95,46.09,18.628,3.719,3)]):
 pos=[]
 for j in range(n):
  f=(j+.5)/n-.5
  pos.append((x+(w*f if w>d else 0),y+(d*f if w<d else 0),U(.87,1.25)))
 contour('Edge '+str(i+1),x,y,w,d,2,.172,shade,granite,1,pos,1.036)
 if i in (1,3,6):
  seat(x,y+d/2+.535,pi)
for x in [22,29,35.9]:beacon(x,-26.442)
flush('Orchard walk')
for filename,head,items in [('Beds','Zone Kind X Y Width Depth Radius Height Net_m2 Canopies',areas),('Canopy','X Y Root Scale Mesh',tlist)]:
 with (R/(filename+'.csv')).open('w',newline='') as f:
  wc=csv.writer(f,lineterminator='\n');wc.writerow(head.split());wc.writerows(items)
print('LANDSCAPE',len(areas),round(sum(r[-2] for r in areas),1),len(tlist),seats)
save()
