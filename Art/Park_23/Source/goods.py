# Small objects with a common floor pivot. Shelf gaps and wrapping variants are generated per run.
for j in range(4):
 sleeve=[rust,green,canvas,teal][j]
 lathe(ceram,0,0,[(0,.028),(.004,.032),(.118,.045),(.124,.045),(.124,.041),(.117,.041),(.01,.028)])
 lathe(sleeve,0,0,[(.024,.0355),(.027,.036),(.087,.0425),(.09,.0423)])
 lathe(smoke if j%2 else cream,0,0,[(.115,.047),(.126,.047),(.127,.044),(.138,.041),(.138,.036),(.13,.035),(.13,0)])
 box(black,.0,-.038,.138,.011,.005,.001)
 stock('Lidded cup '+str(j))
for j in range(5):
 m=[cream,green,kraft,rust,choc][j]
 for side in [-1,1]:
  x=side*.064
  F(m,[(x,-.045,.003),(x,.045,.003),(x,.037,.126),(x,.004,.206),(x,-.004,.206),(x,-.037,.126)])
  y=side*.045
  F(m,[(-.064,y,.003),(.064,y,.003),(.067,y*.83,.126),(-.067,y*.83,.126)])
  F(m,[(-.067,y*.83,.126),(.067,y*.83,.126),(.064,side*.004,.206),(-.064,side*.004,.206)])
  box(gold,0,side*.004,.207,.132,.003,.014)
 box(canvas,0,-.049,.083,.081,.005,.074)
 for i in range(5):box(metal,0,-.052,.058+.008*i,.051 if i<4 else .034,.001,.002)
 box(palette[j],0,-.053,.103,.045,.002,.014)
 stock('Pinch pouch '+str(j))
for j in range(4):
 z=.173+.052*(j%3);dia=.038+.009*(j%2)
 lathe([green,choc,cream,teal][j],0,0,[(0,dia*.85),(.004,dia),(.69*z,dia),(.72*z,dia*.963),(.82*z,.018),(.94*z,.017)],24)
 cyl([gold,smoke,metal,rust][j],0,0,z*.931,.021,z*.067,24)
 cyl(canvas,0,0,z*.12,dia+.0004,z*.426,28)
 for r in [.12,.518]:cyl(palette[j],0,0,z*r,dia+.001,.005,28)
 stock('Bottle '+str(j))
for j in range(7):
 box(palette[j],0,0,.111,.042,.166,.223)
 box(canvas,.002,0,.111,.036,.159,.214)
 for i in [-1,1]:box(gold,0,-.084,.11+i*.089,.041,.004,.003)
 for i in range(4):box(canvas if j!=3 else bronze,0,-.084,.101+i*.013,.023,.003,.005)
 stock('Spine '+str(j))
for j in range(3):
 # Folded shopping sacks with twisted handles. The receipt patch has no baked type.
 q=[canvas,kraft,green][j];h=[.26,.293,.227][j]
 for i in [-1,1]:
  box(q,i*.132,0,h*.5,.005,.164,h)
  box(q,0,i*.083,h/2,.265,.005,h)
  box(q,0,i*.083,h-.023,.267,.009,.032)
  for t in range(16):
   a=t*pi/16;A=(t+1)*pi/16
   rod(bronze,(.067*cos(a),i*.072,h-.027+.112*sin(a)),(.067*cos(A),i*.072,h-.027+.112*sin(A)),.004)
 box(cream,.033,-.087,h*.79,.109,.003,.074,-.04)
 for k in range(7):box(metal,.03,-.091,h*.733+k*.006,.056 if k%2 else .071,.002,.002)
 box([teal,rust,gold][j],0,-.09,.068,.151,.003,.04)
 stock('Takeout '+str(j))
# Fluted glazed planters in different sizes.
for j,h in enumerate([.304,.474,.627]):
 r=.153+j*.048
 lathe([pot,ceram,green][j],0,0,[(0,r*.67),(.017,r*.71),(h*.91,r),(h*.92,r*1.035),(h,r*1.035),(h,r*.92),(h*.947,r*.92)])
 cyl(choc,0,0,h*.936,r*.944,.012,36)
 for i in range(41):
  a=i*tau/41
  rod([pot,ceram,green][j],(r*.71*cos(a),r*.71*sin(a),.021),(r*cos(a),r*sin(a),h*.91),.005,5)
 stock('Ribbed pot '+str(j))
# Clear bakery cases with stainless flip covers, rails and hinges.
for z in [.018,.247,.492]:
 slab(smoke if z<.1 else glaze,0,0,z,1.59,.594,.018,.029)
 for y in [-.282,.282]:box(al,0,y,z+.016,1.59,.023,.038)
for side in [-1,1]:
 for y in [-.282,.282]:box(bronze,side*.777,y,.264,.026,.024,.49)
 plane(glaze,(side*.78,-.28),(side*.78,.28),.03,.496)
plane(glaze,(-.78,-.284),(.78,-.284),.03,.494)
box(lit,0,-.254,.476,1.508,.027,.012)
for x in [-.411,.411]:
 for z in [.041,.272]:
  slab(bronze,x,0,z,.728,.44,.014,.04)
  slab(canvas,x,0,z+.014,.701,.412,.004,.035)
  box(smoke,x,-.262,z+.055,.156,.034,.087);box(cream,x,-.283,z+.055,.133,.003,.058)
stock('Two tier case')
# Bean hoppers and dosing mill.
slab(smoke,0,0,0,.26,.347,.053,.039)
slab(metal,0,.06,.051,.208,.178,.292,.043)
cyl(smoke,0,.021,.259,.136,.101);cyl(black,0,0,.359,.11,.028)
lathe(glaze,0,0,[(.385,.067),(.46,.13),(.64,.132),(.647,.127),(.469,.125),(.39,.065)])
lathe(choc,0,0,[(.386,.062),(.462,.119),(.568,.122),(.568,0)])
for j in range(67):cyl(choc,U(-.074,.074),U(-.074,.074),.566,.007,U(.004,.013),7)
cyl(smoke,0,0,.642,.137,.023)
rod(al,(0,-.094,.27),(0,-.147,.202),.025)
for i in [-1,1]:box(al,i*.031,-.117,.125,.009,.104,.012)
stock('Dosing grinder')
# Patinated equipment stand, stacked seed trays, public card reader.
for x in [-.54,.54]:
 for y in [-.191,.191]:box(smoke,x,y,.43,.022,.022,.86)
for z in [.098,.459,.836]:
 for i in range(5):box(wood,0,(i-2)*.086,z,1.14,.081,.042)
 box(bronze,0,-.213,z-.021,1.14,.028,.062)
stock('Potting stand')
for i in [-1,1]:
 rod(smoke,(i*.174,-.121,.018),(i*.174,.09,1.067),.021)
 rod(smoke,(i*.174,.122,.018),(i*.174,-.09,1.067),.021)
 for y in [.112,-.112]:cyl(al,i*.174,y,0,.031,.045)
for z in [.213,.773]:box(bronze,0,0,z,.362,.093,.064)
stock('Sign easel')
# Short pavement route stud.
cyl(al,0,0,0,.019,.004,12);rod(gold,(0,0,.003),(0,0,.009),.019,12,.015)
stock('Stud')
def crop(k,X,Y,Z,w,d,h,ang=0):
 # A bound book flattened on a desk.
 box(palette[k%len(palette)],X,Y,Z+h*.5,w,d,h,ang)
 box(canvas,X,Y-.002,Z+h*.5,w-.002,d+.001,h-.005,ang)
def runbooks(x,y,z,amount,hue):
 pos=x
 for j in range(amount):
  h=U(.74,1.53);w=U(.42,1.17);rot=U(-.052,.052)
  use('Spine '+str((j//3+hue+random.randrange(3))%7),pos+.023*w,y+U(-.024,.024),z,rot,(w,U(.915,1.28),h))
  pos+=w*.0444+.0036
 return pos
