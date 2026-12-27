# A slim secondary loop. The underlying P15 kerbs are actually cut, and the main road wins at each tie-in.
zone('Streets')
xs=[-176,168];ys=[-128,152]
def stretch(A,B,h,V=False):
 t=(B-A)/2
 def pos(v,u):return (h+u,v) if V else (v,h+u)
 def part(v,u,w,d,m,z):rectangle(m,*pos(v,u),z,d if V else w,w if V else d)
 part(A+t,0,2*t,6.106,road,.007)
 for i in (-1,1):
  part(A+t,i*3.132,2*t,.156,cast,.012)
  part(A+t,i*2.831,2*t,.087,paint,.011)
  part(A+t,i*4.13,2*t,1.821,block,.006)
 for j in range(int(t/3.4)):
  v=A+4.33+j*6.8
  if v+2<B-3.7:part(v,0,2.661,.091,paint,.013)
 for j in [A+1.526,B-1.526]:
  for k in range(8):part(j,(k-3.5)*.712,2.225,.382,paint,.014)
 for v in range(int(A+6),int(B-5),15):
  slot('Drain',*pos(v,2.619),.002,0 if V else pi/2)
for x in xs:
 for a1,a2 in [(-124.94,-74.01),(-59.99,53.99),(68.01,148.94)]:stretch(a1,a2,x,True)
for y in ys:
 for a1,a2 in [(-172.94,-99.01),(-84.99,68.99),(83.01,164.94)]:stretch(a1,a2,y)
for x in xs:
 for y in ys:
  slab(road,x,y,.001,6.122,6.122,.006,.845)
  cyl(smoke,x,y,.008,.325,.006)
  cyl(metal,x,y,.014,.297,.003)
for x in [-170.07,162.07]:
 for i,y in enumerate([-120,-98,-81,-50,-32,-10,11,31,48,79,99,120,142]):
  a=pi/2 if x<0 else -pi/2
  slot('Local light',x,y,0,a)
  if i%3==1:lamp(x,y,5.091,176,3.44)
for y in [-122.14,146.14]:
 for i,x in enumerate([-159,-137,-116,-75,-54,-33,-12,10,31,52,93,112,146]):
  if y>0 and -86<x<70:continue
  slot('Local light',x,y,0,0 if y<0 else pi)
  if i%2:lamp(x,y,4.92,196,3.88)
cars=['Compact 1','Estate 4','Saloon 3','Saloon 2','Van 5','Estate 0','Saloon 0','Compact 7']
for y,xx in [(-128,[-152,-134,-65,-29,42,116,151]),(152,[-122,-70,29,97,126])]:
 for j,x in enumerate(xx):slot(pick(cars),x,y+(1.415 if j%2 else -1.415),.009,pi if j%2 else 0)
for x in xs:
 for j,y in enumerate([-109,-87,-35,9,34,89,108,132]):slot(pick(cars),x+(1.466 if j%2 else -1.466),y,.009,pi/2 if j%2 else -pi/2)
# Companion sidewalks, landscaped forecourts and parking courts.
def park(x,y,n,a=0):
 w=n*2.748+.22
 rectangle(road,x,y,.013,w,5.78,a)
 for i in range(n+1):
  u=(i-n*.5)*2.748
  facebox(paint,x,y,a,u,0,.021,.095,5.515,.003)
  if i==n:continue
  u+=1.374
  for j in [-1,1]:
   facebox(smoke,x,y,a,u+j*.613,2.202,.103,.691,.156,.147)
   facebox(yellow,x,y,a,u+j*.613,2.202,.178,.402,.163,.018)
  if rnd()<.732:put(pick(cars),x,y,a,u+U(-.114,.114),-.243,.024,-pi/2+U(-.043,.043))
def grove(x,y,w,d):
 bed(x,y,w,d,False,.941)
 for side in [-1,1]:
  a=(pi if side>0 else 0)if w>d else (-pi/2 if side<0 else pi/2)
  xx=x if w>d else x+side*(w/2-.152)
  yy=y if w<=d else y+side*(d/2-.152)
  slot('Low beacon',xx,yy,.132,a)
# Paving slabs and planted setbacks along all four outer edges. No slab over the main roads.
zone('Setbacks')
for x in [-188,181]:
 for y,L in [(-159,23),(-92,22),(-41,29),(0,33),(38,16),(85,19),(112,20),(144,22)]:
  bed(x,y,4.66,L,False,.84)
 for y in [-130.4,-80.25,49,74.0]:slot('Rib seat',x,y,0,pi/2)
for x in [-219.56,220.42]:
 for y,L in [(-117,73),(-6,96),(118,88)]:bed(x,y,6.311,L,False,.81)
for x,w in [(-149,27),(-117,14),(-59,36),(-19,33),(24,35),(51,14),(116,45),(153,17)]:
 bed(x,-170.772,w,6.591)
for x in [-153,-119,-60,-12,35,104,149]:
 bed(x,-136.861,18.266,4.392)
for x in [-148,-116,105,143]:bed(x,164.12,25.3,9.684)
for x,y,n,a in [(-188.66,-116,6,pi/2),(-188.3,22.,5,pi/2),(190.29,48.43,4,-pi/2),(187.24,118.04,4,-pi/2),(-53,-118,7,pi),(50,-118,8,pi),(110.2,108.47,6,0),(-119,145.72,6,0)]:
 if (x,y)==(-188.3,22.):continue
 park(x,y,n,a)
# Broad pedestrian surface along each edge. Fixtures at stop lines stay clear.
for x,y,w,d in [(0,-120.75,151,2.092),(-139,-117,54.3,3.082),(121,-118.8,68,3.44),(1,149,2,1),(159.97,-3.1,2.28,110),(86.73,-2,1.78,106),(-168,-2,2.81,111),(-101.872,-2,1.62,110),(-5,70.99,147,1.88),(121,75,63.8,2),(-139,73,56.65,2)]:
 if y!=149:rectangle(paver,x,y,.0036,w,d)
flush('Neighbour sidewalks')
# Neighborhood basketball court. A curved 3-point line, board bracing, transparent boards, tapered net and mesh fence.
blue=mat('Cushion rubber','3d7375',.7);brickred=mat('Acrylic clay','ad6849',.8)
def arc(m,x,y,z,r,a,A,t,n=42):
 for i in range(n):
  u=a+(A-a)*i/n;v=a+(A-a)*(i+1)/n
  rod(m,(x+r*cos(u),y+r*sin(u),z),(x+r*cos(v),y+r*sin(v),z),t,6)
for i in [-1,1]:
 x=13.982*i
 box(sky,x+i,.0,1.11,.41,.393,2.22)
 box(smoke,x+i,0,2.612,.137,.151,1.312)
 rod(metal,(x+i,0,3.173),(x-i*1.193,0,3.624),.093,8)
 for j in [-1,1]:
  rod(metal,(x+i,0,2.283),(x-1.18*i,.691*j,3.218),.041)
  box(paint,x-1.148*i,.883*j,3.469,.093,.052,1.061)
  box(paint,x-1.219*i,.294*j,3.287,.061,.049,.446)
 plane(glaze,(x-1.165*i,-.892),(x-1.165*i,.892),2.909,4.022)
 for z in [2.915,4.018]:box(paint,x-1.158*i,0,z,.092,1.801,.058)
 for z in [3.066,3.512]:box(paint,x-1.224*i,0,z,.089,.589,.053)
 arc(rust,x-1.589*i,0,3.052,.228,0,tau,.018)
 for k in range(13):
  t=tau*k/13
  for j in [-1,1]:rod(paint,(x-1.589*i+.224*cos(t),.224*sin(t),3.041),(x-1.589*i+.148*cos(t+j*.823),.148*sin(t+j*.823),2.724),.004,4)
 for j in [-1,1]:
  box(paint,11.104*i,j*2.434,.034,5.783,.048,.004)
  arc(paint,8.211*i,0,.034,1.792,0,pi*2,.023)
  box(paint,14*i,0,.034,.048,15.05,.004)
  box(paint,8.211*i,0,.034,.048,4.892,.004)
  box(paint,0,7.502*i,.034,28.05,.048,.004)
 box(brickred,11.105*i,0,.027,5.795,4.892,.006)
 arc(paint,12.416*i,0,.034,6.75,pi/2 if i>0 else -pi/2,1.5*pi if i>0 else .5*pi,.023,72)
 for j in [-1,1]:box(paint,13.214*i,j*6.75,.034,1.584,.048,.004)
rectangle(blue,0,0,.022,32.24,18.13)
box(paint,0,0,.034,.048,15.035,.004)
arc(paint,0,0,.034,1.81,0,tau,.027)
for side in [-1,1]:
 for j in range(9):cyl(jade,16.22*side,(j-4)*2.27,.02,.051,3.66,8)
 for j in range(32):rod(metal,(16.22*side,-9.08,.168+j*.11),(16.22*side,9.08,.168+j*.11),.007,4)
 for j in range(150):cyl(metal,16.22*side,(j-74.5)*.121,.16,.007,3.43,4)
asset('Play court')
# Pole-mounted swing and climbing frames.
for sgn in [-1,1]:
 for j in [-1,1]:
  rod(wood,(sgn*2.118,j*1.043,.024),(sgn*2.118,0,2.426),.095)
  rod(metal,(sgn*.921+j*.279,0,2.398),(sgn*.921+j*.243,.126,.506),.014)
 slab(rust if sgn>0 else jade,sgn*.921,.126,.452,.589,.357,.065,.079)
 rod(gold,(2.118*sgn,-.746,.727),(2.118*sgn,.746,.727),.053)
rod(jade,(-2.343,0,2.41),(2.343,0,2.41),.112,16)
asset('Swing')
for i in [-1,1]:
 for x in [-1,1]:cyl(rust,x,.592*i,.019,.06,1.838)
 for z in range(6):rod(wood,(-1,.592*i,.321+z*.288),(1,.592*i,.321+z*.288),.039)
for i in range(9):rod(jade,(-1+i*.25,-.62,1.765),(-1+i*.25,.62,1.765),.035)
asset('Climber')
