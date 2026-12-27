# Context architecture. Clips are true metre-scale, finished on all sides.
nightglass=[mat('Vision '+k,k,.266,.28,.053,.027) for k in ('374b54','627d87','33434b','465d69','536468')]
evening=[mat('Occupied '+k,k,.362,.123,.068,e)for k,e in [('e6d2a7',.91),('e4b57e',1.64),('adbfbe',.858),('dcb58a',.31)]]
def bayglass():return pick(evening) if rnd()<.237 else pick(nightglass)
def facebox(m,x,y,a,u,v,z,w,d,h):
 box(m,*offset(x,y,a,u,v),z,w,d,h,a)
def envelope(idx,w,d,f,floorH,off):
 M=[cream,limestone,cast,bronze,sky,brick][idx]
 alt=[bronze,smoke,smoke,al,gold,smoke][idx]
 H=(f-1)*floorH+4.04
 box(M,0,0,H*.5,w-.251,d-.251,H)
 for yaw in range(4):
  L=(w if yaw%2==0 else d);dep=(d if yaw%2==0 else w)
  a=yaw*pi/2
  def q(m,x,v,z,W,D,h):facebox(m,0,0,a,x,v-dep*.5,z,W,D,h)
  N=round(L/(2.65 if off else 3.32));s1=L/N
  for j in range(N):
   x=-L/2+s1*(j+.5)
   q(alt,x-s1/2+.086,-.052,1.955,.155,.283,3.91)
   q(pick(nightglass),x,0,1.804,s1-.124,.206,3.208)
   q(metal,x,-.11,1.846,.081,.11,3.197);q(alt,x,-.136,3.003,s1-.061,.114,.097)
   if j%2==0:q(dusk,x,-.126,3.244,s1*.85,.074,.042)
  q(smoke,0,-.017,.112,L,.226,.224)
  q(alt,0,-.037,3.754,L+.215,.339,.541)
  if yaw==0:
   q(alt,0,-1.147,3.349,L*.434,2.533,.224)
   q(dusk,0,-2.348,3.249,L*.39,.061,.036)
   for side in (-1,1):q(alt,side*L*.181,-1.968,1.651,.187,.187,3.302)
   q(dark,0,-.191,1.548,3.393,.24,3.096)
   for i in [-1,1]:
    q(pick(nightglass),i*.802,-.312,1.482,1.56,.054,2.941)
    q(gold,i*.136,-.371,1.294,.043,.064,1.024)
  for k in range(1,f):
   z=4.04+(k-1)*floorH
   q(M,0,-.064,z+.231,L+.221,.216,.391)
   if off:q(alt,0,-.128,z+.149,L+.323,.274,.093)
   for j in range(N):
    x=-L*.5+s1*(j+.5);glasscol=bayglass()
    q(glasscol,x,-.026,z+floorH*.529,s1-(.107 if off else .394),.238,floorH-(.42 if off else .947))
    q(alt,x+.362,-.158,z+floorH*.53,.055,.091,floorH-(.456 if off else 1.02))
    if off:
     if k==1:q(alt,x-s1*.5,-.18,(H+4)/2,.112,.529,H-4)
     if (j//3+k)%4==0:q(metal,x,-.17,z+floorH-.568,s1-.19,.097,.537)
    elif yaw in [0,2] and (j+idx)%3!=0:
     q(M,x,-.556,z+.091,s1,.981,.182)
     q(pick(nightglass),x,-.998,z+.681,s1-.131,.066,.974)
     q(alt,x,-1,z+1.19,s1,.079,.056)
     for i in [-1,1]:q(alt,x+i*(s1*.5-.048),-.621,z+.667,.075,.857,1.159)
     if rnd()<.26:
      q(cream,x-.69,-.642,z+1.179,.688,.49,.413)
      q(foliage[3],x-.69,-.642,z+1.424,.68,.413,.151)
    elif k%2==0:
     q(alt,x-.861,-.331,z+.697,.944,.466,.675)
     for l in range(5):q(al,x-.861,-.58,z+.466+.104*l,.893,.055,.03)
  q(M,0,0,H+.235,L+.392,.396,.501)
  q(alt,0,-.095,H+.505,L+.499,.366,.068)
 box(cast,0,0,H+.071,w,d,.142)
 box(M,0,.22,H+1.501,w*.462,d*.485,2.805)
 for i in range(5):
  box(alt,0,-d*.249,H+.69+i*.308,w*.405,.22,.124)
  box(metal,-4.04+i*2.023,.6,H+3.333,1.657,2.792,.853)
  for j in [-1,1]:
   cyl(smoke,-4.04+i*2.023,.6+j*.669,H+3.735,.546,.092,16)
   cyl(al,-4.04+i*2.023,.6+j*.669,H+3.809,.176,.081,12)
 for j in [-1,1]:
  cyl(alt,j*w*.312,.185,H+.121,.092,U(3.6,8.8),8)
 asset('Neighbour '+str(idx))
for i,t in enumerate([(31,16,11,3.08,0),(34,17,15,3.16,0),(27,15,8,3.13,0),(24,21,13,3.82,1),(25,20,17,3.86,1),(24,15,5,3.34,0)]):envelope(i,*t)
# Former workshop with brick bays and roof monitors.
for colidx,m in enumerate([brick,cast]):
 box(m,0,0,3.454,25,16,6.908)
 for j in range(5):
  x=(j-2)*5
  for side in [-1,1]:
   box(pick(nightglass),x,side*8.03,3.54,4.482,.16,5.508)
   for k in range(6):box(smoke,x+(k-2.5)*.889,side*8.131,3.52,.065,.061,5.596)
   for k in range(5):box(smoke,x,side*8.119,1.085+k*1.287,4.503,.12,.051)
   box(m,x-2.398,side*8.116,3.51,.418,.405,7.02)
   box(m,x,side*8.133,.366,4.661,.292,.72)
  for a1 in range(1):
   y=8.27*(a1-1)
   for side in [-1,1]:F(m,[(x-2.5,side*8,6.901),(x+2.5,side*8,6.901),(x+2.5,side*8,8.682)])
  F(sky,[(x-2.556,-8.28,6.924),(x+2.55,-8.28,8.756),(x+2.55,8.28,8.756),(x-2.556,8.28,6.924)])
  box(pick(nightglass),x+2.494,0,7.828,.123,15.952,1.723)
  for i in range(10):box(metal,x+2.563,-7.362+i*1.626,7.818,.09,.065,1.747)
 for side in [-1,1]:
  box(smoke,12.55*side,0,2.052,.213,4.877,4.113)
  for i in range(18):box(metal,12.663*side,0,.16+.212*i,.123,4.849,.041)
  for y in [-6,6]:
   box(pick(nightglass),12.501*side,y,3.718,.095,2.92,3.42)
 box(smoke,0,-8.773,3.491,15.18,1.765,.203)
 box(lit,0,-9.61,3.429,13.976,.052,.048)
 asset('Works '+str(colidx))
def mass(n,x,y,a=0):
 slot(('Works '+str(n-6))if n>=6 else ('Neighbour '+str(n)),x,y,0,a)
# Eight perimeter addresses continue visually beyond the limits of the playable parcel.
zone('Outer')
for j,(x,y,t,rot) in enumerate([
 (-205,-151,1,1),(-206,-102,0,1),(-204,-30,4,1),(-203,10,3,1),(-203,38,6,1),
 (-202,96,0,1),(-204,143,1,1),(-147,-155,2,0),(-113,-151,5,0),
 (-59,-154,2,2),(-19,-151,6,2),(14,-150,7,2),(49,-152,3,2),
 (108,-154,0,2),(149,-155,2,2),
 (-150,136,0,0),(-114,134,2,0),(110,134.39,3,2),(145,134,4,2),
 (-68,166,2,0),(-22,166,0,0),(27,166,5,0),(54,165.8,2,0)]):
 mass(t,x,y,rot*pi/2)
# Secondary silhouettes set back from every outgoing street.
zone('Context')
for i,x in enumerate([-211,-163,-126,-57,-16,29,115,158,205]):
 for j,side in enumerate([-1,1]):
  mass([2,0,3,4,1][(i+j)%5],x,side*(254+random.randrange(12)),pi if side<0 else 0)
for i,y in enumerate([-168,-115,-29,13,104,151]):
 mass(i%5,-319,y,pi/2)
# Extend all four arterials beyond the backdrop so they don't end on the last kerb.
rectangle(cast,0,0,-.206,764,694)
for y in [-67,61]:
 for side in [-1,1]:
  rectangle(road,side*308,y,-.009,166,14)
  for j in range(21):roadline((225.5+j*7)*side,y,(228.66+j*7)*side,y,.145,yellow,-.005)
for x in [-92,76]:
 for side in [-1,1]:
  rectangle(road,x,side*256,-.009,14,162)
  for j in range(22):roadline(x,(175.5+j*7)*side,x,(178.66+j*7)*side,.145,yellow,-.005)
flush('Deep streets')
