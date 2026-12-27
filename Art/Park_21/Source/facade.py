# Horizontal aloft eave with a varying projection and turned edges.
C=collection('Gate')
deck(-8.,11.82,-52.18,-44.01,0,stone)
deck(-8.,11.82,-44.015,-36.042,0,floor)
deck(3.115,11.817,-36.05,-34.634,0,floor)
span(white,-8,11.84,-52,-41.71,5.801,.383)
# Leave a true cut for the ground-to-2 stair. Landing underside crosses the edge of C01 above its ceiling.
for a,u,v,w,h in [(-8,1.645,-41.74,-35.31,5.31),(5.49,11.82,-41.74,-35.3,5.31),(1.64,5.5,-35.45,-35.26,5.36),(-8,11.82,-52.02,-41.59,5.31)]:
 span(white,a,u,v,w,h,.216)
for i in range(10):
 x=-3.69+.815*i
 box(bronze,x,-46.96,5.188,.026,9.96,.025)
# Tiled approach widening to the public arcade
for sgn in [-1,1]:
 for j in range(3):
  x1=sgn*(1.94+j*.143);x2=sgn*(2.96+j*.143)
  between(gold,(x1,-52.18),(x2,-43.65),.002,.027,.003)
 for i in range(6):
  box(bronze,sgn*(2.84+i*.14),-49.84,.001,.022,4.21,.003)
box(tread,0,-51.11,.005,5.747,1.893,.009)
for j in range(35):box(inox,0,-52.009+j*.052,.012,5.716,.009,.006)
done('G • Concourse and entry mats')
def profile(x):
 f=math.exp(-((x-.2)/7.55)**2);offset=math.sin((x-.4)*.394)
 return -52.74-2.456*f,4.141+.471*f+.225*offset
def strip(y0,z0,y1,z1,material,n=144):
 def p(i,d,z):
  x=-15.985+i/n*27.85
  y,h=profile(x)
  return (x,(y+d if d<8 else -51.68),h+z)
 for i in range(n):
  F(material,[p(i,y0,z0),p(i+1,y0,z0),p(i+1,y1,z1),p(i,y1,z1)])
for i in range(9):
 z=.058*i
 strip(-.037,z,0,z+.058,gold if i in [1,6] else white)
strip(.005,.52,10,1.334,white);strip(.008,.005,10,-.08,bronze)
strip(-.041,.382,-.041,.415,led)
for i in range(156):
 x=-15.957+i*.178;y,h=profile(x)
 box(gold if i%11 else led,x,(-51.72+y)/2,h-.086,.121,-51.72-y,.062)
 if i%12==0:cyl(led,x,y+.401,h-.139,.059,.03,24)
for i in [-15.98,11.86]:
 y,z=profile(i);F(white,[(i,y,z),(i,-51.68,z-.08),(i,-51.68,z+1.33),(i,y,z+.52)])
# Glazed ceramic sun screen follows the *retail* footprint at F2, behind the horizontal leading edge.
for i in range(120):
 x=-15.93+.181*i
 z=6.19+.147*sin(.678*x+.7);h=3.764+.23*sin(x*.73)
 a=.79*sin(.46*x)
 box([gold,white,teal,white,white][i%5],x,-42.804+.135*cos(x*.516),z+.5*h,.072,.421,h,a)
 if i%6==0:box(lit,x,-42.789,z+.5*h,.022,.45,h,a)
for z in [6.12,10.24]:
 box(gold,-5.1,-42.754,z,21.905,.799,.157);box(lit,-5.1,-43.157,z,.023+21.815,.009,.035)
# Curved transitions return into the entrance. Decorative fascias are separate from structural downstands.
for sg in [-1,1]:
 for i in range(26):
  t=i*pi/50
  x=sg*(3.068+1.071*cos(t));y=-51.855-1.071*sin(t)
  box(gold if i%3 else bronze,x,y,1.976,.074,.052,3.951,-sg*t)
 for z in [.137,3.966]:
  arc(gold,sg*3.068,-51.855,z,1.071,0 if sg>0 else -pi/2,-pi/2 if sg>0 else -pi,.079,22)
# Central dark glazed lintel with legible sign tucked under leading edge.
box(sea,0,-53.125,4.0,7.727,.296,1.057)
for z in [3.48,4.522]:
 box(gold,0,-53.122,z,7.73,.312,.036)
 box(lit,0,-53.28,z,7.637,.018,.015)
sign('Mall',(0,-53.278,4.012),7.36,1.015,glow=.99)
for x in [-3.65,-1.93,1.93,3.65]:
 box(gold,x,-52.594,4.457,.094,1.067,.142)
# Automatic doors with top guide, flush rails and anti-collision markings.
box(sea,0,-51.953,3.323,7.976,.304,.263)
box(led,0,-52.113,3.372,7.904,.029,.026)
for sg in [-1,1]:
 for v in [-51.972,-49.673]:
  for u in [1.858,2.039,3.785]:
   box(gold,u*sg,v,1.59,.062,.097,3.18)
  plane(pane,(1.89*sg,v),(3.91*sg,v),.032,3.209)
  for z in [.096,1.07,1.126,3.083]:
   box(al if z<.3 else gold,sg*2.877,v,z,2.06,.077,.176 if z<.3 else .021)
  for k in range(10):
   box(white,sg*(1.962+k*.201),v-.012,1.267,.087,.029,.061)
  box(al,sg*1.936,v-.065,1.341,.035,.063,.809)
 for k in range(4):
  x=sg*(2.001+k*.128)
  box(al,x,-51.931,.009,.018,.336,.012)
 box(gold,sg*3.858,-50.786,1.663,.155,2.547,3.326)
box(white,0,-50.814,3.323,7.99,2.511,.204)
for j in range(8):box(lit if j in(1,6) else bronze,0,-51.889+j*.303,3.216,7.59,.049,.027)
for y in [-51.842,-49.648]:
 box(black,0,y,3.142,.238,.138,.091)
 box(emerald,0,y-.071,3.146,.048,.012,.011)
for j in [-1,1]:
 for x in [2.842,7.185]:
  path_light((j*x,-52.895,3.871),2.13,65,(j*x,-52.21,1.311),1.7)
path_light((0,-50.71,3.139),2.229,172,nt=1.32)
done('G • Porcelain wave and automatic slides',.003)
# Portal side windows with individual lit display boxes, parallel to street.
for sg,X,Y in [(-1,-8.08,-4.14),(1,4.14,11.782)]:
 span(sea,X,Y,-52.148,-52.052,2.084,4.155)
 for k in [.117,3.805]:
  span(gold,X,Y,-52.931,-52.121,k,.213)
 for x in [X+.034,Y-.034]:
  box(bronze,x,-52.515,2.01,.067,.791,4)
 for x in [X+.074+(Y-X-.148)*j/4 for j in range(5)]:
  box(gold,x,-52.92,2.015,.04,.073,3.674)
 plane(pane,(X,-52.93),(Y,-52.93),.21,3.712)
 for i in range(3):
  x=(X+Y)/2+(i-1)*(Y-X)/3
  cyl(led,x,-52.573,3.643,.068,.057)
  path_light((x,-52.49,3.589),.572,24,nt=1.4)
# Paired local adverts and a shallow merchandise display at the street.
for x,label in [(-6.875,'Journey'),(10.696,'Scent'),(5.103,'Scent')]:
 box(gold,x,-52.297,1.967,1.654,.104,3.314)
 sign(label,(x,-52.356,1.967),1.568,3.229,glow=.648)
for x in [-5.052,7.18,8.556]:
 cyl(white,x,-52.53,.212,.281,.534 if x<8 else .366,42)
 cyl(copper,x,-52.53,.299,.284,.037,42)
for x in [-5.81,6.61,9.285]:
 for j in range(7):box(bronze,x+j*.07,-52.176,1.948,.037,.066,3.478)
done('G • Street-facing dioramas',.003)
# Low side piers protect the glass. Leave the public pavement and the pedestrian crossing unobstructed.
for x in [-7.94,11.681]:
 cyl(white,x,-52.714,0,.182,4.398,48);cyl(bronze,x,-52.714,.01,.191,.298,48)
 for z in [.383,3.543,3.696]:cyl(gold,x,-52.714,z,.185,.044,48)
done('G • Circular returns')
# Hanging blossom. One fluted leaf shared by every blade, each pivot is a real suspension point.
for j in range(18):
 def leafpoint(i,v):
  u=i/18;return (u,math.sin(pi*u)**.69*.171*v,.13*sin(pi*u)+.047*v*v*sin(u*pi)+.12*u*u)
 for k in [-1,0]:F(copper if k else gold,[leafpoint(j,k),leafpoint(j+1,k),leafpoint(j+1,k+1),leafpoint(j,k+1)])
rod(lit,(0,0,.008),(.47,0,.156),.009,6)
petal=done('Petal',register=True);b.data.objects.remove(petal,do_unlink=True)
for j,(r,z,n,l) in enumerate([(1.4,3.908,22,.982),(.872,3.641,16,.872),(.427,3.424,11,.616)]):
 arc(led,0,-45.96,z,r,0,tau,.019,88)
 for i in range(n):
  a=i*tau/n+j*.53
  u,v=r*cos(a),-45.96+r*sin(a)
  o=place('Petal',(u,v,z),a+.59,l);o.rotation_euler.y=-.22-.19*sin(a*2+j)
  if i%3==0:cyl(bronze,u,v,z,.0058,5.245-z,7)
for r in [2.35,2.62,2.91,3.18]:arc(gold,0,-45.96,.003,r,0,tau,.012,144)
path_light((0,-45.95,4.772),4.22,638,nt=.934)
path_light((0,-46.05,2.937),2.06,166,(0,-45.92,3.8),1.24)
done('G • Luminous flower pendants')
# Wayfinding toward the lift bank and around the foot of the stair.
for x,y,lab,a in [(0,-43.035,'Way',0),(6.915,-41.579,'Up',0),(0,-48.772,'Office',pi)]:
 box(sea,x,y,3.531,2.719,.134,.669,a)
 sign(lab,(x,y-.07*cos(a),3.531),2.622,.61,a,.71)
 for u in [-1.12,1.12]:cyl(gold,x+u,y,3.825,.013,1.42,9)
done('G • Wayfinding')

