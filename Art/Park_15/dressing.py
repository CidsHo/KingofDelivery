"""Portable objects kept out of the central through route. Small deliberate offsets break up the built grid."""
group('04 Public details')
# Bronze floor plan, directory blades and threshold lamps physically facing entrants from both directions.
for i,(key,x,d,y,w,depth,color) in enumerate(units):
 ma=palette[color]
 yy=y+w*.5-.644
 xx=x-d*.535
 box(x-d*.317,yy,M+2.96,.616,.092,.095,cham)
 box(xx,yy,M+2.752,.662,.147,.736,ma)
 for a in (-1,1):
  box(xx,yy+a*.077,M+2.442,.647,.026,.021,brass)
  pair(key,xx,yy+a*.078,M+2.781,(0,a),.193)
 # ceramic planters and a hand truck or a menu stand at alternating ends
 u=x-.591*d;v=y-w*.5+.884
 if key in ['bread','food','coffee','tea','book']:
  for j in [-1,1]:
   for t in [-1,1]:tube((u+.298*j,v+.244*t,M+.016),(u+.298*j,v,M+1.12),.023,cham)
   box(u,v+j*.131,M+.574,.626,.047,.939,blackwood)
   box(u,v+j*.162,M+.59,.562,.017,.819,ivory)
   for t in range(3):
    box(u-.051,v+j*.179,M+.323+t*.221,.249,.014,.019,ma)
    box(u-.079,v+j*.179,M+.268+t*.221,.187,.014,.011,steel)
    tube((u+.133,v+j*.183,M+.33+t*.221),(u+.133,v+j*.189,M+.33+t*.221),.069,hues[(i+t)%9],14)
   pair(key,u,v+j*.182,M+.901,(0,j),.152,ma)
 else:
  for k in range(2):crate(u,v,M+.012+k*.363)
 # one wing keeps a clear edge around the open leaf
 u=x-d*.413;v=y+w*.5-.929
 if key=='fix':
  firebox(u,v,M,-d);continue
 post(u,v,M+.008,.092,.239,black,20)
 tube((u,v,M+.082),(u,v,M+.472),.206,cream,24,.267)
 post(u,v,M+.469,.023,.248,blackwood,24)
 for j in range(31):
  angle=U(0,2*pi);dx=cos(angle);dy=sin(angle);h=U(.336,1.24);r=U(.124,.415);a=U(.022,.058)
  geom([(u,v,M+.48),(u+dx*.55*r-a*dy,v+dy*.55*r+a*dx,M+.48+h*.79),(u+dx*r,v+dy*r,M+.48+h),(u+dx*.55*r+a*dy,v+dy*.55*r-a*dx,M+.48+h*.79),(u+dx*.55*r,v+dy*.55*r,M+.48+h*.84)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],leafs[j%4])
flush('Personal menu frames and heading signs',.003)
# Exposed grilles, rain mats and lighting to keep the aisle legible when viewed in reverse.
for i,(key,x,d,y,w,depth,color) in enumerate(units):
 for j in range(2):
  yy=y+(1 if j else -1)*(w*.5-1.49)
  for k in range(10):box(x-.108*d,yy-.49+k*.111,M+.238,.19,.044,.115,ink)
  if (i+j)%3!=0:continue
  # painted conduit, cleaning sockets and screws
  u=x-.223*d
  box(u,yy,M+.497,.062,.223,.19,zinc)
  for n in [-1,1]:
   tube((u-.04*d,yy+n*.056,M+.50),(u-.065*d,yy+n*.056,M+.50),.038,steel,12)
   for t in [-1,1]:box(u-.068*d,yy+n*.056+t*.011,M+.493,.009,.005,.022,black)
for i in range(11):
 u=2.288+i*.214
 box(u,-10.904,M+.837,.183,.536,1.67,hues[i%7])
 box(u,-11.177,M+1.31,.163,.016,.15,paper)
# Worn cafe waiting bench and two nested parcel trolleys
for idx,(xx,yy) in enumerate([(-9.03,-15.592),(-8.703,-36.967)]):
 for j in range(7):box(xx,yy+j*.073,M+.473,2.44,.067,.056,oak if j%3 else blackwood)
 for dx in [-.983,.983]:box(xx+dx,yy+.154,M+.224,.088,.57,.446,steel)
 for i in range(3):box(xx+.266,yy+.18,M+.512+.008*i,.209,.239,.008,ivory,.447*i)
for i in range(2):
 x=-23.114+i*1.129;y=-4.148
 for j in [-1,1]:
  for k in [-1,1]:
   tube((x+j*.37-.051,y+k*.57,M+.101),(x+j*.37+.051,y+k*.57,M+.101),.093,black,12)
   post(x+j*.37,y+k*.57,M+.123,.936,.018,zinc)
  for q in range(4):tube((x+j*.37,y-.567,M+.32+q*.238),(x+j*.37,y+.567,M+.32+q*.238),.016,zinc)
 box(x,y,M+.24,.766,1.182,.077,steel)
 crate(x,y-.245,M+.282)
 crate(x,y+.177,M+.282)
 if i==0:crate(x,y-.11,M+.649)
flush('Shop spill and receiving trolleys')
