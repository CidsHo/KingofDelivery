# Local axes: u across the portal, v towards the office. Portal normal lands exactly on lift axis.
T=-pi/4;K=sqrt(.5)
def xy(u,v):return (-25+K*(u+v),-37+K*(v-u))
def at(u,v,z):return (*xy(u,v),z)
def bx(m,u,v,z,w,d,h):box(m,*at(u,v,z),w,d,h,T)
# Forecourt, stone inlays, 45-degree return and weather mat
box(pave,-26.23,-44.2,-.098,20.46,16.4,.192)
box(pave,-33.24,-30.62,-.098,6.47,10.81,.192)
for x in range(-36,-16):
 box(dark,x,-44.1,-.001,.006,16.05,.003)
for j in range(14):box(dark,-26.23,-52+j*1.2,-.001,20.42,.006,.002)
for line in [-1,1]:
 for off in [0,3.05,6.10]:
  for j in range(55):
   def uv(i):return xy(line*(1.25+off+1.45*sin((i/55)*tau-.9)),-.12-i*.213)
   a1,a2=uv(j),uv(j+1)
   if min(a1[0],a2[0])>-36.23 and min(a1[1],a2[1])>-52.09:between(stone,a1,a2,.0005,.095,.003)
# floor extends to the mall demising walls
poly=[(-30,-32),(-20,-42),(-16,-42),(-16,-36),(-5.04,-36),(-5.04,-21.81),(-30,-21.81)]
F(floor,[(x,y,.002)for x,y in poly])
for i in range(16):
 x=-29.3+i*1.55;y=max(-42,-62-x) if x<-16 else -36
 box(bronze,x,(y-21.82)/2,.003,.009,-21.82-y,.003)
for i in range(13):
 y=-41.33+i*1.55;x=max(-30,-62-y);X=-16 if y<-36 else -5.04
 box(bronze,(x+X)/2,y,.003,X-x,.009,.003)
done('A • Fan paving and lobby stone')
H=10.34
def wall(p,q,start=0):
 w=(V(q)-V(p)).length;n=math.ceil(w/1.68)
 between(bronze,p,q,(H+start)/2,.14,H-start)
 for i in range(n):
  for bot,top in zip([0,3.66,6.99],[3.66,6.99,H]):
   bot=max(bot,start)
   if top<=bot:continue
   between(stone,V(p).lerp(V(q),(i+.004)/n),V(p).lerp(V(q),(i+.996)/n),(bot+top)/2,.22,top-bot-.012)
 if not start:between(bronze,p,q,.115,.26,.23)
wall((-30,-21.91),(-15,-21.91));wall((-10.2,-21.91),(-5,-21.91));wall((-15,-21.91),(-10.2,-21.91),3.46)
wall((-5.065,-21.96),(-5.065,-36));wall((-5.14,-35.99),(-16,-35.99));wall((-16,-35.94),(-16,-41.99))
for x in [-15,-10.2]:
 box(bronze,x,-22.149,1.733,.115,.57,3.466);box(led,x,-22.44,1.81,.023,.018,3.15)
box(bronze,-12.6,-22.23,3.438,4.941,.72,.19)
box(lit,-12.6,-22.599,3.409,4.79,.015,.032)
for x in [-29.56,-5.38,-17.2,-8.17,-21.56]:
 box(lit,x,-22.04,6.31,.032,.04,7.36)
for i in range(69):
 x=-28.8+i*.152;h=2.5+4.25*(.5+.28*sin(i*.123)+.22*sin(i*.18+1.83))
 box([gold,bronze,copper][i%3],x,-22.08,5.57,.037,.12,h,.23*cos(i*.31))
# Concave back of house wall. Freestanding security desk outside central walk
for i in range(68):box(wood,-15.83+i*.154,-35.826,5.13,.14,.125,10.26)
box(dark,-26.922,-26.9,.414,1.277,5.72,.828)
box(stone,-26.922,-26.9,.912,1.336,5.81,.165)
box(bronze,-26.32,-26.9,.64,.187,5.807,1.082)
box(lit,-26.294,-26.9,.101,.125,5.645,.044)
for y in [-28.22,-25.44]:
 box(dark,-26.91,y,1.173,.061,.646,.355);box(al,-26.94,y,1.056,.118,.105,.174)
 box(black,-27.24,y,1.011,.18,.474,.027)
 box(bronze,-26.48,y+.517,1.124,.1,.199,.244)
done('A • Stone reveals and concierge',.009)
# Double-height crystal base. Split at stack joint; there is no gallery behind this glass.
def curtain(p,q,n,low=0):
 for i in range(n+1):
  a1=V(p).lerp(V(q),i/n)
  if i<n:
   a2=V(p).lerp(V(q),(i+1)/n)
   for h,j in [(low,5.7),(5.7,H)]:plane(pane,a1,a2,h,j)
   for z in [low+.04,5.7,H-.06]:between(dark,a1,a2,z,.123,.062)
  cyl(dark,*a1,low,.049,H-low,16)
  cyl(al,*a1,low,.036,H-low,12)
curtain((-30,-21.86),(-30,-32),5);curtain((-20,-42),(-16,-42),2)
for side in [-1,1]:
 curtain(xy(side*7.071,0),xy(side*3.86,0),2)
 for u,v in [(5.56,1.16),(8.15,5.7)]:
  x,y=xy(u*side,v)
  if x<-29.56 or y<-41.56 or (y<-36 and x>-16.5):continue
  cyl(stone,x,y,0,.466,H,64)
  for z in [.012,.17,3.6,6.96,10.15]:cyl(gold,x,y,z,.472,.15 if z==.012 else .023,64)
curtain(xy(-3.86,0),xy(3.86,0),4,3.64)
done('A • Structural glass fins')
for side in [-1,1]:
 bx(dark,side*3.806,-.315,1.816,.149,3.93,3.632)
 bx(gold,side*3.806,-2.285,1.816,.035,.011,3.632)
 for v in [-1.92,1.591]:
  for u in [1.361,2.616,3.689]:bx(dark,u*side,v,1.617,.059,.123,3.231)
  bx(dark,0,v,3.127,7.55,.14,.164)
  plane(pane,xy(1.36*side,v),xy(3.69*side,v),.04,3.12)
  for z in [1.04,1.095]:bx(gold,2.52*side,v,z,2.32,.016,.018)
  bx(gold,side*1.468,v-.072,1.208,.029,.084,1.06)
bx(dark,0,-.32,3.429,7.8,4.18,.496);bx(bronze,0,-.32,3.172,7.447,3.952,.047)
for i in range(28):
 bx(wood,0,-2.086+i*.131,3.135,7.374,.106,.08)
for i in [-1,1]:bx(led,0,i*1.404-.36,3.089,7.316,.038,.025)
bx(black,0,0,.012,7.48,4.62,.019)
for i in range(106):bx(dark,0,-2.238+i*.0426,.022,7.44,.011,.009)
done('A • Floating black portal • open',.008)
# Overhead timber baffles run past the structural glass into the underside.
box(bronze,-17.49,-28.937,10.425,25.05,14.24,.154);box(bronze,-23,-38.9,10.425,14.01,6.25,.154)
for i in range(137):
 x=-29.96+i*.182;y=-42 if x<-16 else -36
 box(wood,x,(y-21.85)/2,10.243,.138,-21.85-y,.196)
 if i%10==4:box(lit,x,(y-21.85)/2,10.14,.031,-22.55-y,.013)
for x,y in [(-27,-30),(-21.2,-35.6),(-17.11,-28.3),(-10.8,-28.3)]:
 light((x,y,9.96),735,5.3,(1,.84,.7),nt=880)
for x in [-26.6,-21.5,-16.4,-9.3]:
 light((x,-23.5,8.78),350,3,(1,.77,.49),(x,-21.96,5.1),445)
light(at(0,-.3,3.01),152,2.41,nt=248)
light((-12.6,-23.12,3.17),95,2.4,nt=114)
done('A • Soffit • 182 mm pitch')
panel(matim('Tower typography','Portal.png',.47),at(0,-2.416,3.45),6.67,.408,T)
panel(matim('A lift sign','Lifts.png',.31),(-16.86,-22.028,1.969),1.93,1.93)

