"""Batch runs of unique hardcover silhouettes, colour printing and illustrated dust jackets."""
def jacket(k):
 a=Batch();bg,fg,spot,accent=[book[j] for j in [(8,0,3,7),(0,5,3,9),(2,1,0,15),(5,0,10,6),(11,3,8,2),(7,9,3,0),(3,0,1,12),(12,10,3,0),(0,13,3,7),(14,8,0,5),(9,7,10,8),(8,3,0,1)][k%12]]
 a.cub(0,.001,.5,.68,.084,.982,milk)
 for y in [-.046,.046]:a.cub(0,y,.5,.7,.01,1,bg)
 a.cub(-.339,0,.5,.025,.098,1,bg)
 a.decal(-.306,-.0518,.5,.004,.927,fg)
 if k%3==0:
  a.disc(.092,-.052,.582,.183,spot)
  for j,m in enumerate([fg,accent,bg,fg]):
   start=.202+.04*(3-j)
   knot=[(-.257,.182),(-.257,start),(-.093+j*.08,start+.198-.024*j),(.23,start+.012),(.3,start+.037),(.3,.182)]
   a.flat(-.053-.001*j,list(reversed(knot)),m)
  for j in range(4):a.decal(.022,-.057,.22+j*.026,.51,.006,bg)
 elif k%3==1:
  for i in range(7):
   x=(i-3)*.077+.022;h=.28+.213*math.sin(.22+i*.36)
   a.decal(x,-.052,.22+.5*h,.062,h,fg)
   a.disc(x,-.052,.22+h,.031,fg)
  a.disc(.069,-.053,.47,.127,spot)
  for j in range(3):a.decal(.01,-.054,.321+j*.021,.422,.008,accent)
 else:
  a.disc(.02,-.052,.499,.267,accent)
  for j in range(12):
   x=.042+.17*math.sin(j*.32);z=.296+j*.037
   a.flat(-.053-j*.0001,[(x-.113,z-.13),(x+.034,z+.05),(x+.063,z+.12),(x-.059,z+.048)],spot if j%2 else fg)
 # Abstract publisher's rule, not language.
 for j in range(2):a.decal(-.097+j*.059,-.057,.9-.024*j,.31+.118*j,.012,fg)
 for j in range(3):a.decal(.147+j*.046,-.057,.114,.034,.018,fg)
 return a.end('Illustration '+str(k))
jackets=[jacket(k) for k in range(12)]
def bookface(k,x,y,z,h=.339,angle=0):
 o=put('Featured book',jackets[k%12],x,y,z,angle=angle);o.scale=(h,)*3
 return o
def pile(x,y,z,count,h=.358):
 for j in range(count):
  o=bookface((int(x*7)+j*3)%12,x+U(-.012,.012),y+.5*h,z+(j+.5)*.102*h,h,U(-.089,.103));o.rotation_euler.x=-pi/2
 return z+count*.102*h
# Width of each bay 1.096 m. Leave gaps and group second copies by series.
def run(seed):
 a=Batch();i=0;px=-.485
 while px<.445:
  n=choice([1,2,2,3,4,5]);m=choice(book);tag=choice([milk,book[10],book[12],kraft])
  w=U(.026,.056);h=U(.203,.313);d=U(.155,.218)
  for j in range(n):
   if px+w>.493:break
   x=px+w/2;y=-.129+U(-.018,.032)
   a.cub(x,y+.5*d,h/2,w-.001,d,h,m)
   a.decal(x,y-.00046,.85*h,w*.61,.008,tag)
   a.decal(x,y-.00043,.115*h,w*.54,.014,tag)
   if (seed+j)%3!=0:a.decal(x,y-.00041,.506*h,.005,.418*h,tag)
   if (seed+i)%5==0:a.decal(x,y-.00045,.228*h,w-.0016,.031,tag)
   a.decal(x,y-.00064,.972*h,w-.011,.003,tag)
   a.add([(x+r*(w/2-.004),y+d*u,h+.0002) for r,u in [(-1,.044),(1,.044),(1,.99),(-1,.99)]],[(0,1,2,3)],milk)
   i+=1;px+=w
  if px+w>.493:break
  px+=choice([.001,.001,.002,.02])
 m=a.end('Bound volumes '+str(seed));m['Copies']=i;return m
runs=[run(j) for j in range(24)]
def bay(x,y,yaw,k):
 def at(u,v,z):return (x+u*cos(yaw)-v*sin(yaw),y+u*sin(yaw)+v*cos(yaw),z)
 def board(n,u,v,z,w,d,h,m,bv=0):
  return box(n,*at(u,v,z),w,d,h,m,bv,yaw)
 board('Shelf back',0,.148,1.465,1.08,.029,2.81,walnut)
 board('Kick',0,.032,.092,1.073,.245,.184,char)
 for j in [-1,1]:
  board('Upright',j*.532,0,1.458,.027,.345,2.838,veneer,.002)
  board('Edge brass',j*.532,-.174,1.484,.009,.004,2.774,bronze)
 for j in range(7):
  h=.167+j*.389
  board('Veneer shelf',0,-.015,h,1.056,.353,.029,maple,.002)
  board('Front rail',0,-.19,h-.004,1.046,.014,.019,bronze)
  if j in [3,6]:board('Recessed LED',0,-.153,h-.016,1.023,.027,.005,warm)
  if j==6:continue
  z=h+.0145
  if j==(2+k%3) or (k%3==0 and j==4):
   for i in range(4):
    u=(i-1.5)*.246
    board('Bookrest',u,.026,z+.104,.075,.074,.208,walnut)
    bookface(k+i+j,*at(u,-.032,z),.302+.012*(i%3),yaw).rotation_euler.x=-.097
   board('Stop',0,-.147,z+.013,.958,.011,.022,bronze)
  else:
   put('Stock',runs[(k*7+5*j)%len(runs)],*at(0,0,z),angle=yaw)
 board('Cornice',0,0,2.7,1.095,.342,.33,veneer,.002)
 board('Header',0,-.178,2.697,.836,.017,.195,pine,.004)
 for j in [-1,0,1]:
  board('Index bars',j*.042,-.191,2.698,.022,.011,.1-.011*j,bronze)
 board('Crown',0,-.02,2.884,1.097,.452,.069,walnut,.005)
def indoor_tree(x,y,z,r=.225,height=1.28):
 tube('Glazed planter',x,y,z+.853*r,r*.788,1.706*r,ecru,r,.003,32)
 tube('Soil',x,y,z+1.707*r,.948*r,.006,ink,k=26)
 p=Batch()
 for j in range(24):
  a=j*2.4;L=U(.35,1.08)*height;w=U(.18,.42)*r
  d=U(.54,1.54)*r
  def arr(t,i):
   b=.27*d+d*t*t;u=w*i*sin(pi*t)**.73
   return (b*cos(a)-u*sin(a),b*sin(a)+u*cos(a),L*(1.65*t-.84*t*t)+abs(u)*.4)
  f=[]
  for t in range(7):
   for i in [0,1]:
    h=t*3+i;f.append((h,h+1,h+4,h+3))
  p.add([arr(t/7,i) for t in range(8) for i in [-1,0,1]],f,choice(leaf))
 put('Indoor foliage',p.end('Indoor foliage'),x,y,z+1.704*r)
