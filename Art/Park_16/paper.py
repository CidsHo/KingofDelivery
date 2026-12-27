space('B');shell(False)
section('B / perimeter')
for sign in [-1,1]:
 for j in range(7):place('Lining_Lime',sign*5.209,.633+j*1.19,1.856,-sign*pi/2)
 for j in range(3):place('Lining_Oak',sign*(1.937+j*1.204),8.259,1.347)
 for j in range(12):block16(sign*(1.361+.315*j),8.189,2.788,.024,.108,.646,oak)
 block16(sign*3.163,8.147,2.453,3.71,.298,.073,blackwood)
 block16(sign*3.163,7.997,2.428,3.572,.072,.031,warmlight)
for sign in [-1,1]:
 for y in [1.227,4.41,7.311]:
  block16(sign*5.149,y,2.996,.042,2.956,.481,palette['wine'])
  block16(sign*5.12,y,2.778,.034,2.941,.029,brass)
flush('16 B oak trim',.003)
section('B / circulating stock')
size16={}
for key in reg:
 if not key.startswith('Book') or key=='BookEnd':continue
 vv=[v.co for v in parts[key].vertices];size16[key]=[max(abs(q.x) for q in vv)*2,max(q.y for q in vv)-min(q.y for q in vv),max(q.z for q in vv)]
def pile(x,y,z,num,a=0,theme=(12,4,14,8),straight=False):
 for i in range(num):
  name='Book%02d'%pick(theme);t,d,h=size16[name]
  ang=a+J(-.045,.045) if straight else a+J(-.23,.23)
  place(name,x-h/2*cos(ang),y-h/2*sin(ang),z+t*.5,ang,1,pi/2)
  z+=t+.00017
 return z
def bay(x,y,ang,index):
 place('Bay120',x,y,.006,ang)
 def at(u,v):
  return (x+cos(ang)*u-sin(ang)*v,y+sin(ang)*u+cos(ang)*v)
 for j in range(5):
  bottom=.148+.393*j;variant=(index*4+j*3)%11
  left=-.549;limit=.548;pull=rand.randrange(3,8)
  if variant in (0,4,9):
   pile(*at(-.378,-.036),bottom,rand.randrange(3,6),ang,straight=True);left=-.166
  elif variant==3:
   place(fixture('AmberPair'),*at(.397,-.018),bottom,ang+.104);limit=.202
  elif variant==7:
   place(fixture('RibbedCarafe'),*at(-.414,-.031),bottom,ang+.51);left=-.25
  elif variant==8:
   # Spare section for face-out stock
   for ix,n in enumerate([6,2]):
    t,d,h=size16['Book%02d'%n]
    place('Book%02d'%n,*at(-.412+.226*ix,.086),bottom,ang+pi/2)
   left=-.047
  # Runs of matching bindings, then a varied selection by subject.
  k=0;title=pick([0,6,11,9,13,1,2,8,5]);copies=rand.randint(2,7)
  btype=pick([[0,3,13,6,7,10],[4,12,11,2,8,14],[7,1,3,10,5,15],[6,8,11,9,2,13,4],[8,15,4,11,14,12]])
  stop=limit-(.114 if variant%2 else .033)
  while left<stop:
   name='Book%02d'%(title if k<copies else pick(btype))
   t,d,h=size16[name];scale=1 if k<copies else J(.88,1.081);thick=1 if k<copies else J(.835,1.149)
   size=t*thick
   if left+size>stop+.004:break
   pulled=k==pull and variant not in (0,8)
   v=d*scale*.5-.143+(J(.0,.003) if k<copies else J(-.012,.043))-(.059 if pulled else 0)
   place(name,*at(left+size/2,v),bottom,ang,(thick,scale,scale))
   left+=size+J(.00041,.00221);k+=1
   if k==copies and variant in (3,7,8):left+=.045
  if variant%2 and k:
   name='Book%02d'%pick([2,10,3,4,14,6]);t,d,h=size16[name];tilt=J(.235,.329)
   while h*sin(tilt)+t*cos(tilt)>limit-left:tilt*=.91
   xx=left+h*sin(tilt)+t*.5*cos(tilt)+.00064
   place(name,*at(xx,d*.5-.141),bottom+t*.5*sin(tilt),ang,1,-tilt)
  elif k and left<.549:
   place('BookEnd',*at(left-.037,-.048),bottom,ang)
 if index%4==1:potted(*at(-.283,.002),2.113,J(-1,1),.71)
 if index%4 in (0,2):
  place(fixture('SeaBowl'),*at(.291,-.014),2.113,ang)
for idx in range(6):bay((-1 if idx<3 else 1)*(1.942+(idx%3)*1.205),8.036,0,idx)
for k in [-1,1]:
 for i in range(4):bay(4.977*k,2.804+i*1.215,-k*pi/2,6+i+(4 if k==1 else 0))
section('B / browse')
for k in [-1,1]:
 for v in [2.96,5.456]:
  x=k*2.665
  place('Desk172',x,v,.006)
  for i in range(3):
   for j in [-1,1]:
    px=x+(i-1)*.535;py=v+j*.197
    if (i,j)==(2,1):
     place('ReadingLamp',px,py,.841);spot(px,py,1.096,.306,.306,3.9)
    elif i==1 and j==-1:place('ReadingCopy',px,py,.841,J(-.16,.18))
    elif i==0 and j==1 and k==1:place(fixture('Cup_Lite'),px,py,.841,-.59)
    else:pile(px,py,.841,rand.randint(2,6),J(-.15,.22))
  for i in range(rand.randint(1,3)):pile(x+(i-1)*.374,v-.087,.2445,rand.randint(3,8))
for k in [-1,1]:
 place('Service_Wine',3.513*k,.996,.006)
 if k==-1:
  place(fixture('Bag_Lite'),-3.889,.817,.926,.218);place(fixture('Cup_Lite'),-3.014,.819,.926,1.35)
 else:bunch(3.365,.924,.926,'Garden Gum','Ash',False,.882)
 for v in [1.,2.984,5.545]:
  for x in [2.116,3.126]:pendent(k*x,v)
 spot(k*2.76,6.847,3.378,3.26,.532,145,(1,.819,.609),(k*3.043,7.991,1.181))
 spot(k*3.89,4.724,3.269,4.26,.527,123,(1,.86,.655),(k*4.96,4.121,1.153))
 spot(k*2.45,3.484,3.42,2.42,4.714,226,(1,.845,.683))
 spot(k*2.52,.481,2.73,2.433,.531,58,(1,.731,.42),(k*3.028,1.581,1.458),True)
spot(0,6.457,3.371,2.83,2.535,134,(1,.91,.793))
place('Till',-3.549,.879,.926,.016)
place('Cartons',-3.771,1.188,.926)
place('ReadingCopy',3.813,1.04,.926,.13)
# Lay a cable to each reading lamp from the near grommet
for k in [-1,1]:
 for v in [2.96,5.456]:
  x=k*2.665+.535
  bar((x+.066,v+.211,.846),(x+.155,v+.308,.846),.004,char)
  bar((x+.155,v+.308,.841),(x+.155,v+.308,.848),.018,steel)
flush('B cables')
