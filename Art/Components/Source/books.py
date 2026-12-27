# Millimetre editions, using finished spine as the front, XY centered at the tail.
for i,(t,d,h) in enumerate([(42,167,236),(18,130,192),(34,186,249),(27,149,211),(51,217,294),(24,142,206),(31,154,232),(16,123,178),(47,193,258),(38,162,239),(24,155,212),(21,137,202),(58,212,301),(29,165,241),(37,178,271),(19,211,279)]):
 t/=1000;d/=1000;h/=1000;g=Geometry();cloth='Cloth%02d'%i;foil=['Brass','Soot','Wine','Ivory','Brass','Ivory'][i%6]
 paper='Tooth' if i%4==0 else 'Ivory';cb=.0026 if t>.026 else .00094
 for sign in [-1,1]:
  g.box(cloth,sign*(t-cb)/2,.001,h*.5,cb,d-.002,h)
  if t>.026:g.pipe(cloth,[(sign*t*.499,-d*.5+.009,.002),(sign*t*.499,-d*.5+.009,h-.002)],.00071,7)
 g.box(paper,0,.001,h/2,t-2*cb-.001,d-.009,h-.0054)
 # Gathered signatures at the top edge. Some titles have head bands.
 for j in range(1,max(2,int(t/.005))):
  x=(t-2*cb-.001)*(j/int(t/.005)-.5)
  g.box('Kraft',x,.001,h-.002662,.00021,d-.011,.0001)
 def back(m,lo,hi,w,offset):
  g.grid(m,[[(t*.5*u,-d/2-.0034*(1-u*u)-offset,z) for u in np.linspace(-w,w,13)] for z in [lo,hi]])
 back(cloth,0,h,1.,0)
 for z in [0,h]:
  g.grid(cloth,[[(t*.5*u,-d/2-.0034*(1-u*u)+delta,z) for u in np.linspace(-1,1,13)] for delta in [0,.006]])
 if i%3==0:
  for a in [.046,.072,.21,.71,.905,.919]:back(foil,h*a,h*a+.00124,.997,.00038)
  back('Soot' if i!=6 else 'Wine',h*.552,h*.695,.95,.00025)
  for a in [.568,.674]:back('Brass',a*h,a*h+.00092,.742,.00051)
 elif i%3==1:
  back(foil,h*.795,h*.875,1,.00018);back(foil,h*.068,h*.15,.779,.0003)
  back(cloth,h*.084,h*.135,.59,.00051)
 else:
  back(foil,h*.21,h*.65,.048,.00018)
  for a in [.705,.753,.801]:back(foil,h*a,h*a+.004,.18,.00048)
 # Publisher's circle, non-linguistic decoration.
 g.pipe(foil,[(0,-d*.5-.0034,.164*h),(0,-d*.5-.0038,.164*h)],min(.004,t*.172),16)
 # Graphic plate on the recto for stacked copies
 side=-t/2-.00019
 g.box(foil,side,0,h*.69,.0004,d*.64,h*.273)
 g.box(cloth,side-.00028,0,h*.69,.0003,d*.62,h*.255)
 g.pipe(foil,[(side-.00048,0,h*.69),(side-.00068,0,h*.69)],d*.113,30)
 g.box(foil,side,0,h*.253,.0004,d*.51,.0022)
 g.save('Book%02d'%i)
g=Geometry()
for j in [-1,1]:
 g.box('Soot',j*.582,0,1.069,.036,.368,2.138)
 g.box('Oak',j*.572,-.19,1.069,.026,.014,2.137)
 for y in [-.129,.106]:
  for k in range(25):g.face('Nickel',tuple(range(len(g.v),len(g.v)+8)));g.points([(.563*j,y+cos(u*pi/4)*.003,.214+k*.074+.003*sin(u*pi/4)) for u in range(8)])
g.box('Oak',0,.168,1.086,1.128,.021,2.09)
g.box('Soot',0,-.118,.054,1.131,.049,.108)
for j in range(6):
 z=.125+j*.393
 g.box('Oak',0,-.007,z,1.128,.329,.034)
 g.box('Brass',0,-.1745,z+.009,1.127,.007,.005)
 if j>0:
  g.box('Soot',0,-.124,z-.028,1.081,.024,.022)
  g.box('Milk',0,-.124,z-.04,1.032,.017,.003)
g.save('Bay120',.0009)
g=Geometry()
g.box('Brass',0,.026,.001,.079,.125,.002)
g.box('Brass',.039,.026,.076,.002,.125,.151)
g.save('BookEnd',.0007)
# Open book with stitched gutter, splayed edges and turned leaf
g=Geometry()
for k in [-1,1]:
 g.box('Wine',k*.099,0,.002,.198,.27,.004)
 for j in range(11):
  def page(p,t):
   a=p/16;u=t/8-.5
   return (k*(.001+a*(.19-.003*j/10)),u*.258,.0044+.002*j+(.006+j*.0011)*sin(a*pi)**.63+.006*(1-a)+.004*a*u)
  g.grid('Tooth' if j%3==0 else 'Ivory',[[page(p,t) for t in range(9)] for p in range(17)])
 for j in range(8):
  g.grid('Grout',[[V(page(p,1.3+j*.28+t)) + up*.00028 for t in [0,.052]] for p in range(3,13 if j!=7 else 9)])
 g.grid('Enamel' if k>0 else 'Clay',[[V(page(p,4.2+t))+up*.00042 for t in [0,2.6]] for p in range(3,14)])
g.save('ReadingCopy')
