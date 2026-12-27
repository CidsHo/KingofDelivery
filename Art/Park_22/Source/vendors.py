# Open pavilions. Frontage 7.24 m. Three open customer bays; back workbench, sides and display kit vary.
def merchandise(label,tint,idx):
 for j in [-1,1]:
  box(tint,j*3.45,0,1.736,.154,4.413,3.476)
  for k in [-2.23,-.682,1.077,2.22]:
   box(bronze,j*3.535,k,1.799,.047,.109,3.592)
  box(gold,j*3.45,-2.248,1.672,.122,.086,3.334)
  box(tint,j*3.295,-2.27,1.704,.169,.244,3.415)
  plane(glaze,(j*3.18,-2.18),(j*1.276,-2.18),.1,3.12)
  box(smoke,j*1.276,-2.184,1.559,.058,.078,3.114)
  box(wood,j*2.26,-1.801,.353,1.86,.688,.706)
  box(stone,j*2.26,-1.801,.719,1.891,.704,.043)
 box(cast,0,2.173,1.784,6.987,.136,3.56)
 box(cream,0,0,3.39,6.981,4.548,.163)
 slab(tint,0,-.51,3.504,7.69,5.918,.273,.443)
 slab(gold,0,-.51,3.757,7.723,5.934,.043,.44)
 slab(cast,0,-.43,3.8,7.522,5.643,.096,.385)
 for k in range(35):
  box(wood,(k-17)*.2,-2.866,3.44,.10,1.206,.123)
 box(lit,0,-3.202,3.359,6.94,.074,.016)
 for i in [-1,1]:
  for j in range(4):
   x=i*(.559+j*.79)
   rod(dark,(x,-.376,3.379),(x,-.376,2.87),.009,6)
   rod(tint,(x,-.376,2.726),(x,-.376,2.901),.18,24,.066)
   cyl(led,x,-.376,2.721,.139,.021)
 box(tint,0,-2.267,3.054,7.041,.181,.784)
 box(gold,0,-2.357,2.69,6.899,.033,.018)
 # Till at the right, customer counter shifted left for a staff return.
 box(tint,-.385,.221,.493,4.92,.67,.946)
 for j in range(49):box(wood,-2.802+j*.101,-.13,.498,.048,.053,.813)
 box(stone,-.385,.22,.989,5.022,.767,.066)
 box(lit,-.384,-.15,.926,4.901,.015,.018)
 box(metal,1.062,.165,1.043,.261,.201,.038)
 box(dark,1.062,.174,1.121,.053,.043,.161)
 box(smoke,1.062,.128,1.245,.426,.062,.275)
 box(black,1.062,.161,1.245,.408,.008,.236)
 for i in range(7):
  x=-2.66+i*.886
  box(wood,x,1.866,.475,.872,.431,.912);box(bronze,x,1.623,.782,.271,.035,.022)
 box(stone,0,1.839,.954,6.452,.525,.063)
 for i in range(5):
  box(tint,-2.888+i*1.444,1.915,1.906,.052,.336,1.919)
 for i in range(4):
  z=1.401+i*.44
  box(wood,0,1.908,z,5.823,.366,.043)
  box(lit,0,1.75,z-.026,5.823,.021,.017)
  if i==3:continue
  for j in range(25):
   x=-2.718+j*.225
   if j%6==0 or rnd()<.097:continue
   h=U(.162,.36);q=pick([gold,sky,cream,rust,wood,jade,linen,bronze]);y=1.821+U(-.046,.04)
   if idx in (1,2,5):
    cyl(q,x,y,z+.024,.074,h,12);cyl(cream,x,y,z+h,.08,.024,12)
    cyl(linen,x,y,z+.081,.075,.067,12)
   else:
    box(q,x,y,z+.022+h*.5,.167,.176,h,U(-.088,.09))
    box(paint,x,y-.09,z+.111,.104,.006,.042)
 # Window vignettes and hand-height merchandise.
 if label=='Cafe':
  box(smoke,-1.896,.219,1.279,1.103,.539,.505)
  box(metal,-1.896,-.065,1.443,1.093,.115,.136)
  for i in range(3):
   x=-2.24+.336*i
   cyl(al,x,-.059,1.308,.061,.094);cyl(cream,x,-.087,1.041,.062,.128)
   for k in range(4):cyl(cream,x,.167,1.534+k*.034,.074,.097)
  for j in range(4):
   x=-.834+j*.224
   cyl(bronze,x,.15,1.035,.078,.242);cyl(gold,x,.15,1.26,.085,.034)
 if label in ['Fresh','Garden']:
  for j in range(4):
   x=-2.425+j*.697
   box(wood,x,.156,1.087,.657,.557,.132)
   for i in range(28):
    xx=x+U(-.255,.255);yy=.166+U(-.194,.194);zz=1.155+U(0,.069)
    rod(pick([rust,yellow]if j%2 else foliage), (xx,yy,zz),(xx,yy,zz+.113),.068,10,.041)
    rod(jade,(xx,yy,zz+.105),(xx+.021,yy,zz+.151),.007,5)
 if label in ['Read','Desk','Parcel']:
  for j in range(8):
   x=-2.48+j*.339
   for k in range(random.randint(1,5)):
    box(pick([cream,limestone,linen,jade,bronze,gold]),x,.238,1.034+k*.033,.267,.354,.031,U(-.11,.11))
 for x in [-2.76,-2.27,-1.77,1.77,2.27,2.76]:
  if label not in ('Garden','Ride'):
   for j in range(3):
    xx=x+.108*(j-1);h=U(.125,.314)
    box(pick([tint,jade,linen,pot,gold]),xx,U(-1.91,-1.681),.75+h/2,.091,.203,h,U(-.25,.25))
    box(cream,xx,-2.008,.788,.076,.021,.055)
 asset('Pavilion '+label,.004)
for i,(k,m) in enumerate([('Parcel',jade),('Cafe',bronze),('Garden',jade),('Fresh',rust),('Read',bronze),('Ride',sky),('Desk',sky)]):
 merchandise(k,m,i)
def booth(key,x,y,a=0):
 slot('Pavilion '+key,x,y,0,a)
 board(key,x,y,a,0,-2.37,3.057,3.021,.685)
 for j in [-1,1]:
  lamp(*offset(x,y,a,1.724*j,-.616),2.704,163,1.74)
  if key=='Garden':
   for u in range(3):put('Vessel'+str(u),x,y,a,j*(1.72+.553*u),-1.792,.745,0,.727)
   for u in range(6):
    put('Vessel'+str(u%3),x,y,a,j*(4.114+u%2*.794),-1.343-(u//2)*.79,0,U(-.52,.52),U(.746,1.34))
  elif key=='Ride':
   put('Yellow bicycle' if j==1 else 'Teal bicycle',x,y,a,j*2.244,-1.788,.748)
  else:put('Vessel'+str(random.randrange(3)),x,y,a,j*3.579,-2.8,0,U(-.61,.62),U(.86,1.15))
 if key=='Parcel':
  for j in range(2):put('Pickup locker',x,y,a,5.126+j*2.45,-1.44)
 register(key,x,y,a,'counter',4.77,-.917)
# Café umbrellas are the existing mesh. Round tables and curved-back stools are new.
cyl(smoke,0,0,.02,.312,.048);cyl(dark,0,0,.044,.078,.646);cyl(wood,0,0,.684,.577,.069,44)
for j in range(9):
 x=U(-.367,.367);y=U(-.325,.325)
 if j<3:
  cyl(cream,x,y,.758,.059,.153);cyl(dark,x,y,.904,.062,.021)
 else:box(linen,x,y,.757+j*.0004,.148,.109,.004,U(-.51,.51))
asset('Coffee table',.006)
for m,n in [(jade,'Willow'),(rust,'Apricot')]:
 cyl(m,0,0,.429,.224,.051,32)
 for i in [-1,1]:
  for j in [-1,1]:rod(dark,(i*.196,j*.196,.012),(i*.139,j*.139,.443),.017)
  rod(m,(i*.151,.162,.446),(i*.192,.16,.8),.019)
 for i in range(14):
  t=i*.155+.485
  plane(m,(.225*cos(t),.225*sin(t)),(.225*cos(t+.155),.225*sin(t+.155)),.674,.842)
 asset(n,.004)
def terrace(x,y):
 for i in [-1,1]:
  for j in [-1,1]:
   u=x+i*1.925;v=y+j*1.876
   slot('Coffee table',u,v)
   if i==j:slot('Sunshade',u-.38,v+.312)
   for k in range(random.randint(2,4)):
    t=k*pi/2+U(-.21,.21)
    slot(pick(['Willow','Apricot']),u+cos(t)*.85,v+sin(t)*.85,0,t-pi/2+U(-.13,.13))
