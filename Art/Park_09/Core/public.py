# Shared building details. Bounds in plan, Z relative to each finished landing.
def floor(l,b,r,t,k='limestone',roof=True,h=5.399,step=1.2):
 w=r-l;d=t-b
 if w<.001 or d<.001:return
 nx=math.ceil(w/step);ny=math.ceil(d/step)
 box('Screed',(l+r)/2,(b+t)/2,-.081,w,d,.144,'ash')
 for i in range(nx):
  for j in range(ny):
   box('Stone tile',l+w*(i+.5)/nx,b+d*(j+.5)/ny,-.0045,w/nx-.003,d/ny-.003,.009,k,.00065)
 if roof:
  box('Plenum',(l+r)/2,(b+t)/2,h+.063,w,d,.126,'stucco')
  for i in range(nx):
   box('Ceiling reveals',l+w*(i+.5)/nx,(b+t)/2,h-.002,.015,d,.004,'ash')
def rail(x,y,u,v,h=1.1):
 ang=math.atan2(v-y,u-x);d=math.hypot(u-x,v-y);n=math.ceil(d/1.47)
 for k in range(n+1):
  a=k/n
  box('Post',x+(u-x)*a,y+(v-y)*a,h/2,.042,.066,h,'steel',.003,ang)
 for z,w,ht,m in [(.081,.085,.154,'steel'),(h/2,.017,h-.11,'glass'),(h,.081,.078,'smoked')]:
  box('Guard',(x+u)/2,(y+v)/2,z,d,w,ht,m,.004,ang)
def wall(x,y,u,v,h=5.4,k='stucco',w=.137):
 ang=math.atan2(v-y,u-x);d=math.hypot(u-x,v-y)
 for z,wid,height,mat in [(h/2,w,h,k),(.083,w+.034,.16,'iron'),(.18,w+.007,.01,'brass')]:
  box('Wall lining',(x+u)/2,(y+v)/2,z,d,wid,height,mat,.002,ang)
def sign(key,x,y,z,deg=0,w=2,m='deep',scale=1):
 a=rad(deg)
 box('Enamel',x,y,z,w,.076,.568*scale,m,.016,a)
 box('Pinstripe',x+sin(a)*.038,y-cos(a)*.038,z-.237*scale,w-.1,.004,.012,'brass',.001,a)
 for j,txt in enumerate(textDB[key]):
  letters(key,txt,x+sin(a)*.04,y-cos(a)*.04,z+(.084 if j==0 else -.107)*scale,(.244 if j==0 else .164)*scale,deg,'paper' if j==0 else 'foam',['zh','en'][j])
def blade(key,x,y,deg=0,z=3.13,h=5.4):
 for d in (-.842,.842):
  rod('Hanger',(x+d*cos(rad(deg)),y+d*sin(rad(deg)),z+.19),(x+d*cos(rad(deg)),y+d*sin(rad(deg)),h),.013,'iron')
 sign(key,x,y,z,deg)
 sign(key,x-.078*sin(rad(deg)),y+.078*cos(rad(deg)),z,deg+180)
def gate(x,y,deg=0,w=2.6,h=5.4,key='North',closed=False):
 a=rad(deg)
 def bit(u,z,ww,ht,d,k,v=0):box('Storefront',x+cos(a)*u-sin(a)*v,y+sin(a)*u+cos(a)*v,z,ww,d,ht,k,.003,a)
 for j in [-1,1]:
  bit(j*(w/2-.047),1.65,.094,3.3,.212,'iron')
  u=j*(w*.25-.042 if closed else w*.75-.152)
  bit(u,1.53,w/2-.093,3.036,.021,'glass',.13)
  for dz in [.069,1.264,1.34,3.034]:
   bit(u,dz,w/2-.092,.086 if dz<.1 or dz>3 else .038,.038,'chrome' if dz<.1 or dz>3 else 'cream',.13)
  bit(u-j*(w*.25-.073),1.526,.045,3.028,.055,'brass',.13)
  if closed:bit(u-j*(w*.25-.214),1.16,.033,.67,.131,'iron',.127)
 bit(0,3.169,w-.172,.19,.285,'iron')
 bit(0,(3.26+h)/2,w,h-3.26,.176,'stucco')
 if key:sign(key,x+.098*sin(a),y-.098*cos(a),3.666,deg,min(w-.127,1.92),'deep',.77)
def curtain(x,y,u,v,h=5.4,sep=1.72,tint='glass'):
 d=math.hypot(u-x,v-y)
 n=math.ceil(d/sep);a=math.atan2(v-y,u-x)
 for i in range(n+1):
  f=i/n
  box('Mullions',x+f*(u-x),y+f*(v-y),h*.5,.081,.257,h,'iron',.002,a)
 for z,w,ht,k in [(h/2,.026,h-.12,tint),(.155,.185,.308,'brass'),(h-.388,.184,.776,'brass'),(3.082,.146,.073,'iron'),(1.133,.037,.022,'cream')]:
  box('Fenestration',(x+u)*.5,(y+v)*.5,z,d,w,ht,k,.002,a)
def lift(x,y,h,level,bays=2,open=False):
 for j in range(bays):
  c=x+2.42*j
  for side in (-1,1):
   box('Lift frame',c+side*.934,y,h*.5,.55,.215,h,'smoked',.008)
   box('Lift jamb',c+side*.674,y-.027,1.299,.149,.231,2.598,'steel',.008)
   box('Lift door',c+side*(.904 if open and not j else .304),y+.067,1.255,.598,.045,2.51,'steel',.005)
   box('Seam',c+side*(.623 if open and not j else .023),y+.042,1.257,.014,.011,2.504,'iron')
  box('Sill',c,y,.004,1.282,.3,.008,'steel')
  box('Lift casing',c,y,(2.503+h)/2,1.333,.19,h-2.503,'smoked')
  box('Lift head',c,y-.112,2.562,1.397,.075,.122,'steel')
  box('Display',c,y-.11,2.925,.531,.066,.292,'black',.015)
  letters('Mall.ID',f'{level:02}',c,y-.147,2.925,.261,0,luminous(),'data')
  box('Call panel',c+.934,y-.131,1.138,.123,.036,.432,'steel',.006)
  for z in (1.087,1.193):
   rod('Call',(c+.934,y-.143,z),(c+.934,y-.154,z),.034,'black',16)
   rod('Call',(c+.934,y-.154,z),(c+.934,y-.157,z),.022,luminous(),16)
  for side in (-1,1):
   wall(c+side*1.133,y+.072,c+side*1.133,y+2.718,h,'iron',.088)
   box('Cab wall',c+side*1.0,y+1.365,1.345,.055,2.54,2.69,'steel')
   rod('Cab rail',(c+side*.899,y+.28,1.04),(c+side*.899,y+2.481,1.04),.022,'brass')
  box('Cab back',c,y+2.612,1.338,2.041,.086,2.677,'iron')
  box('Mirror',c,y+2.561,1.672,1.864,.017,1.463,'chrome')
  box('Cab tray',c,y+1.365,2.701,2.101,2.66,.046,'steel')
  box('Lens',c,y+1.365,2.663,1.803,2.276,.034,luminous())
  if open and not j:area(c,y+1.301,2.58,55,1.66,1.8)
  box('Shaft back',c,y+2.736,h/2,2.42,.125,h,'iron')
def escalator(x,y,head,steps=36,run=11.52):
 # Two adjacent parallel flights, unobstructed comb plates and sole return below treads
 dz=head/steps;dy=run/steps
 for i in range(steps):
  z=(i+1)*dz;v=y+dy*(i+.5)
  box('Tread',x,v,z-dz*.5-.019,1.087,dy-.001,dz+.038,'steel',.003)
  box('Safety yellow',x,v-dy*.5+.02,z+.001,1.078,.034,.002,'honey')
  for j in range(-12,13):box('Tread fins',x+j*.0425,v+.012,z+.002,.009,dy-.043,.004,'iron')
 for u,z in [(y-.447,0),(y+run+.447,head)]:
  box('Landing plate',x,u,z-.019,1.224,.89,.045,'steel',.002)
  for i in range(-15,16):box('Comb',x+.034*i,u,z+.004,.011,.89,.002,'iron')
 for d in (-1,1):
  p=x+d*.598
  for a,c,height,k in [(-.34,.086,.51,'steel'),(.12,.021,.77,'glass'),(.835,.054,.049,'brass')]:
   vs=[(p+ox,v,z+a+oz) for ox in (-c/2,c/2) for v,z in [(y,0),(y+run,head)] for oz in (0,height)]
   geo('Inclined balustrade',vs,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],k)
  rod('Moving rail',(p,y,.939),(p,y+run,head+.939),.048,'black',14)
  rod('Edge light',(p,y,.206),(p,y+run,head+.206),.02,luminous())
  for yy,h,dir in [(y,0,-1),(y+run,head,1)]:
   box('Newel',p,yy+.364*dir,h+.447,.068,.731,.896,'glass',.019)
   box('Motor',p,yy+.364*dir,h+.084,.129,.731,.176,'steel',.009)
   rod('Moving rail',(p,yy,h+.939),(p,yy+.7*dir,h+.939),.048,'black')
   for i in range(10):
    a1=i*pi/10;a2=(i+1)*pi/10
    rod('Return',(p,yy+dir*(.7+.37*sin(a1)),h+.569+.37*cos(a1)),(p,yy+dir*(.7+.37*sin(a2)),h+.569+.37*cos(a2)),.048,'black')
def pot(x,y,h=1.36):
 cyl('Jar',x,y,.305,.244,.61,'limestone',24,.361,.005)
 cyl('Soil',x,y,.616,.326,.012,'coal',24)
 for i in range(25):
  a=i*2.4;d=rng.uniform(.066,.423);z=rng.uniform(.811,h)
  p=(x+cos(a)*d,y+sin(a)*d,z)
  rod('Stem',(x+.148*cos(a),y+.148*sin(a),.58),p,.009,'pine',5)
  f=V((.167*cos(a),.167*sin(a),rng.uniform(-.149,.202)));w=V((-.079*sin(a),.079*cos(a),0));v=V(p)
  geo('Ficus',[v-f*.15,v+.62*f-w,v+.58*f+V((0,0,.061)),v+.62*f+w,v+1.54*f],[(0,1,2),(0,2,3),(1,4,2),(2,4,3)],rng.choice(['pine','leaf','shoot']))
def bench(x,y,w=2.22,deg=0):
 a=rad(deg)
 def q(u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
 for u in [-w*.377,w*.377]:
  box('Shoe',*q(u,0),.21,.188,.526,.42,'iron',.012,a)
 for j in range(-3,4):
  box('Slats',*q(0,j*.091),.452,w,.081,.073,'oak',.009,a)
 for j in [-1,1]:
  box('Cushion',*q(j*.232*w,0),.536,w*.447,.588,.101,'latte',.035,a)
 for j in range(12):
  box('Distress',*q(rng.uniform(-w*.42,w*.42),-.314),.4888,rng.uniform(.012,.131),.002,.001,'foam',0,a+.11)
