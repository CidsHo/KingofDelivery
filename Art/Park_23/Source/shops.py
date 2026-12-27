# Preserve the P22 floor plates, revise the actual counter and replace the repeated window fillers.
def clean(x,y,z,n):
 if abs(x)<3.1 and 1.604<y<2.099 and 1.26<z<2.982:return True
 if abs(x)>1.315 and -2.15<y<-1.55 and .746<z<1.232:return True
 if -.18<y<.591 and 1.029<z<2.07 and x<.799:return True
 return False
def shade(x,width,typ,m):
 depth=1.07 if typ!='Garden'else 1.244
 v=-2.294-depth
 count=13 if typ!='Garden'else 11
 for j in range(count):
  matl=m if j%2==0 or typ in ['Garden','Read'] else canvas
  X=x-width*.5+j*width/count;Y=X+width/count
  F(matl,[(X,-2.294,2.685),(X,v,2.412),(Y,v,2.412),(Y,-2.294,2.685)])
  mid=(X+Y)*.5;w=(Y-X)/2
  F(matl,[(X,v,2.414),(X,v,2.303)]+[(mid-w*cos(pi*i/12),v,2.303-.048*sin(pi*i/12))for i in range(1,13)]+[(Y,v,2.414)])
  if typ in ['Garden','Read']:rod(metal,(X,-2.32,2.688),(X,v,2.417),.006,6)
 for i in [-1,1]:
  u=x+i*(width/2-.073)
  rod(smoke,(u,-2.214,2.14),(u,v+.049,2.39),.021)
  rod(al,(u,-2.263,2.666),(u,v+.04,2.391),.014)
  box(bronze,u,-2.23,2.364,.033,.04,.497)
 rod(bronze,(x-width*.5,v+.012,2.387),(x+width*.5,v+.012,2.387),.014)
def flowers(x,y,z,h,j):
 j%=3
 use('Ribbed pot '+str(j),x,y,z,sc=h)
 z+=[.294,.456,.601][j]*h
 use('shrub_02_'+str(random.randrange(4)),x,y,z-.035,U(0,tau),h*[.278,.449,.563][j])
 for q in range(4):
  ang=q*pi*.5+U(-.22,.22);u=x+h*(.092+j*.041)*cos(ang);v=y+h*(.092+j*.041)*sin(ang)
  use('periwinkle_plant_'+str(random.randrange(4)),u,v,z-.028,U(0,tau),h*U(.56,1.23))
  use('flower_ursinia_'+str(random.randrange(3)),u,v,z+.023,U(0,tau),h*U(.64,1.182))
def bakery(x):
 use('Two tier case',x,-1.801,.744,bev=.003)
 for i in range(2):
  for j in range(2):
   X=x-.411+i*.822;z=.803+j*.231
   if j==1:
    for a in [-1,1]:use('carrot_cake' if (i+a)%2 else 'strawberry_chocolate_cake',X+.165*a,-1.823,z,U(-.7,.5),1.14)
   else:
    for n in range(3):
     for u in [-1,1]:
      use('croissant' if i==0 else 'hamburger_buns_'+str((n+u)%3),X+(n-1)*.211,-1.8+u*.087,z,U(-.319,.315),U(.89,1.05))
def produce(x,y,z,idx):
 k=['food_apple_01','lemon','bananas_2','sweet_potato'][idx%4]
 use('plastic_crate_02',x,y,z,sc=(1.048,1.055,.822))
 box(kraft,x,y,z+.075,.471,.365,.132)
 n,m=(4,3) if k!='bananas_2'else(3,2)
 for j in range(n):
  for i in range(m):
   use(k,x+(j-(n-1)*.5)*(.116 if n==4 else .15)+U(-.012,.012),y+(i-(m-1)*.5)*(.112 if m==3 else .164)+U(-.012,.012),z+.142+U(0,.026),U(0,6.18)if n==4 else U(-.25,.25),U(.96,1.14)if n==4 else .827,(U(-.14,.14),U(-.21,.21)))
 if n==4:
  for j in range(3):use(k,x+(.11*j-.118),y-.013,z+.219+U(-.006,.012),U(0,6.2),.974,(U(-.32,.29),U(-.31,.32)))
 box(black,x,-.231+y,z+.176,.166,.018,.089);box(canvas,x,-.242+y,z+.176,.146,.001,.069)
 for j in range(3):box(smoke,x-.015,-.245+y,z+.155+j*.016,.087 if j==1 else .062,.001,.005)
def row(o,k):
 global origin
 groupname(k);origin=(*o.location[:2],o.rotation_euler.z)
 trim(o,clean)
 main=mat('Brand '+k,labels[k][6],.46,.162)
 patina(main,.16,23)
 # Continuous fascia with a thin seam, reveal and warm lower wash.
 box(main,0,-2.387,3.055,6.989,.081,.772)
 for z in [2.697,3.416]:box(gold,0,-2.444,z,7.018,.048,.027)
 sign('Header'+k,0,-2.432,3.052,4.233,.706,glow=.72)
 for i in [-1,1]:
  x=i*2.226
  if k in ('Cafe','Garden','Fresh','Read'):shade(x,1.916,k,main)
  for a in range(11):
   box(main,i*3.61,-2.016+a*.397,1.777,.151,.342,3.308)
   box(gold,i*3.69,-1.836+a*.397,1.787,.017,.016,3.328)
  # Side poster under a wall wash. Front faces outwards in both directions.
  box(black,3.708*i,-.568,1.718,.093,1.271,1.799)
  box(gold,3.754*i,-.568,1.718,.028,1.237,1.756)
  sign('Poster'+k,3.773*i,-.568,1.718,1.19,1.64,i*pi/2,.315)
  box(smoke,3.793*i,-.563,2.697,.301,1.272,.092)
  box(lit,3.892*i,-.563,2.646,.039,1.213,.013)
  for z in [.216,.323,2.97]:box(al,i*3.701,.101,z,.032,4.212,.04)
  # Transom, jambs, laminated kick strips, latches and recessed sill tracks.
  box(smoke,x,-2.19,.217,1.91,.087,.397)
  for z in [.445,.691,2.586]:box(gold,x,-2.216,z,1.942,.038,.042)
  for j in range(19):box(main,x+(j-9)*.097,-2.243,.213,.058,.011,.391)
  for z in [1.364,1.385]:box(canvas,x,-2.194,z,1.835,.006,.004)
  for j in range(10):box(canvas,x+(j-4.5)*.183,-2.194,1.416,.096,.004,.019)
  for z in [.163,2.551]:box(bronze,1.261*i,-2.24,z,.139,.09,.155)
  box(smoke,1.244*i,-2.2,1.378,.071,.108,2.661)
  box(al,1.237*i,-2.261,1.402,.019,.017,2.051)
  box(main,x,-2.214,.551,1.867,.079,.234)
  sign('Band'+k,x,-2.258,.551,1.136,.201,glow=.31)
  # A fabric panel for queuing, with a blackened spring bracket.
  box(smoke,i*3.13,-2.531,2.771,.053,.54,.054)
  box(gold,i*3.13,-2.731,2.437,.047,.55,.566)
  sign('Mark'+k,i*3.164,-2.731,2.437,.522,.521,pi*.5*i,.46)
  sign('Mark'+k,i*3.096,-2.731,2.437,.522,.521,-pi*.5*i,.46)
  for v in [-1.872,-1.235,-.562,.112,.796,1.518]:
   box(wood,i*3.354,v,1.632,.031,.057,3.147)
 for y in [-2.26,-2.195,-2.133]:box(metal,0,y,.019,2.547,.028,.032)
 slab(rubber,0,-2.709,.013,2.181,.835,.017,.082)
 for j in range(39):box(black,(j-19)*.054,-2.71,.031,.022,.739,.004)
 sign('Hours'+k,1.68,-2.203,1.773,.578,.348,glow=.239)
 sign('Poster'+k,-2.911,-2.195,1.876,.514,.704,glow=.238)
 # Replace generic rear stock with themed fixtures. Keep the actual door opening clear.
 box(tile,0,2.061,1.975,6.263,.029,1.973)
 for i in range(5):box(smoke,-2.892+i*1.446,1.983,1.951,.041,.128,1.971)
 for j in range(4):
  for bay in range(4):
   x=-2.166+bay*1.444;z=1.316+j*.409
   if k=='Cafe' and bay in [1,2]:continue
   if k=='Ride' and bay==1:continue
   box(wood,x,1.877,z,1.411,.317,.038)
   box(lit,x,1.759,z-.024,1.318,.009,.012)
   if j==3:continue
   if k=='Read' or (k=='Desk'and bay%2):
    runbooks(x-.631,1.854,z+.021,random.randint(20,30),bay+j)
   elif k=='Parcel':
    for n in range(3):
     use('cardboard_box_01',x+(n-1)*.441,1.832,z+.021,pi/2+U(-.03,.03),(.753,.753,U(.53,1.048)))
   elif k=='Garden':
    # Change stock in each bay, keep random streams in other shops stable.
    for n in range(4):
     a,sc=U(-.2,1.7),U(.69,1.26)
     code=[[1,2,0,3],[0,3,1,2],[2,0,3,1]][j][bay]
     px=x+(n-1.5)*.328+.028*cos(a*7);py=1.854+.033*sin(a*3)
     if code==0:
      if n!=2:use('potted_plant_04',px,py,z+.021,a,sc*.96)
     elif code==1:
      if n==3:continue
      use('Ribbed pot 0',px+.109,py,z+.021,sc=.503)
      use('flower_ursinia_'+str((j+bay+n)%3),px+.109,py,z+.16,a,.84)
     elif code==2:
      if n!=1:use('potted_plant_02',px,py,z+.021,a,.319+.053*cos(8*a))
      if n==1:use('Ribbed pot 1',px,py,z+.021,sc=.546)
     else:
      if n==2:use('plastic_crate_01',px,py,z+.021,1.57,.889)
      if n==0:use('potted_plant_01',px+.122,py,z+.021,a,.251)
      if n==3:use('Pinch pouch 2',px,py,z+.021,.02,.91)
   elif k=='Ride':
    for n in range(10):use('spray_paint_bottles_'+str((n//4)%2),x+(n-4.5)*.121,1.814,z+.023,U(-1,1),U(.88,1.115))
   else:
    for n in range(8):
     if rnd()<.102:continue
     thing='Pinch pouch '+str((bay+j+n//4)%5) if k in ['Cafe','Desk']else 'Bottle '+str((bay+n//4)%4)
     use(thing,x+(n-3.5)*.16,1.836+U(-.043,.038),z+.02,U(-.15,.15),U(.956,1.16))
 for i in [-1,1]:
  wash(1.426*i,-1.164,2.85,64,1.25,(1.528*i,.395,1.123),68)
  wash(1.89*i,-2.017,2.402,24,1.136,(2.125*i,-1.775,.834),29)
  wash(1.487*i,1.058,2.99,30,1.061,(1.54*i,1.91,1.65),42)
 # Fixed terminal and receipt printer at pickup.
 box(black,1.051,.073,1.241,.38,.014,.228)
 box(teal,1.05,.06,1.241,.339,.012,.194)
 for j in range(4):box(lit,.997,.051,1.292-j*.029,.174-.026*j,.002,.004)
 box(cream,1.483,.115,1.103,.193,.235,.167)
 box(smoke,1.483,.062,1.191,.153,.018,.015)
 box(cream,1.486,.063,1.24,.097,.006,.101)
 use('office_notepads_7',1.773,.161,1.024,.184)
 if k=='Cafe':
  for i in [-1,1]:
   box(bronze,.703*i,1.871,1.999,1.369,.122,1.297)
   sign('Menu' if i<0 else 'PosterCafe',.704*i,1.801,2.0,1.271 if i<0 else .893,1.213,glow=.429)
  bakery(-2.235)
  for j in range(6):use('Pinch pouch '+str(j%5),1.55+j*.265,-1.965,.744,U(-.087,.136),1.292)
  for j in range(3):use('Takeout '+str(j),1.74+j*.477,-1.622,.744,U(-.11,.125),U(.93,1.15))
  # Original unbranded twin group espresso machine.
  slab(smoke,-1.948,.243,1.029,1.071,.572,.081,.042)
  for i in [-1,1]:box(main,-1.948+.51*i,.229,1.301,.091,.544,.47)
  slab(metal,-1.948,.223,1.413,1.115,.603,.182,.052)
  box(choc,-1.948,-.088,1.509,.967,.019,.108)
  for z in [1.605,1.697]:
   for y in [-.036,.457]:rod(al,(-2.46,y,z),(-1.441,y,z),.008)
  for j in range(3):
   x=-2.268+.32*j
   cyl(al,x,.035,1.298,.074,.134);rod(black,(x,.021,1.324),(x+.091,-.162,1.29),.021)
   cyl(ceram,x,.042,1.109,.052,.092)
   for n in range(5):rod(lit,(x-.087+n*.041,-.106,1.505),(x-.087+n*.041,-.111,1.505),.009)
   for i in range(3):use('Lidded cup '+str((i+j)%4),x,.126+i*.119,1.601,0,.857)
  use('Dosing grinder',-1.146,.205,1.024,bev=.004)
  for i in range(3):use('Lidded cup '+str(i),-.663+i*.171,.062,1.023,U(-.32,.32))
  use('Takeout 1',.41,.157,1.023,-.06);sign('Slip1',.36,-.18,.738,.62,.227,glow=.29)
 elif k=='Fresh':
  for i in [-1,1]:
   for j in range(3):produce(i*2.246+.588*(j-1),-1.779,.746,j+(i+1))
  for j in range(5):produce(-2.511+.61*j,.203,1.024,j)
 elif k=='Garden':
  for i in range(5):flowers(-2.373+i*.624,.187,1.026,.633,i%2)
  use('watering_can_metal_01',.475,.115,1.025,pi/2)
  for i in [-1,1]:
   use('Potting stand',i*2.402,-2.767,0,bev=.003)
   for j in range(3):
    for l in range(3):
     a,h=U(0,tau),U(.68,1.05)
     xx=i*2.398+(l-1)*.356+.017*sin(a);yy=-2.746+.036*cos(a)
     if j==2:
      use('Ribbed pot 0',xx,yy,.861,sc=.548)
      use('flower_heliophila_2' if l!=1 else 'flower_ursinia_0',xx,yy,1.011,a,h)
     elif j==0 and l==1:use('plastic_crate_01',xx,yy,.121,0,.898)
     elif not (i==1 and j==1 and l==0):use('potted_plant_02' if l==0 else 'potted_plant_04',xx,yy,[.121,.482][j],a,h*(.364 if l==0 else 1))
   for j in range(3):flowers(i*2.22+(j-1)*.488,-1.697,.748,U(.75,.97),j%2)
 elif k=='Ride':
  for j in range(3):
   x=-1.357+j*.764
   for i in range(48):
    a=i*tau/48;t=a+tau/48
    rod(rubber,(x+.316*cos(a),1.651,2.038+.316*sin(a)),(x+.316*cos(t),1.651,2.038+.316*sin(t)),.028,8)
  use('metal_toolbox',-1.779,.201,1.025,.11)
  for j in range(6):use('spray_paint_bottles_'+str(j%2),-.805+.12*j,U(-.021,.19),1.026,U(0,2))
  use('binder_notebook_0',.357,.143,1.024,-.25)
 elif k in ['Parcel','Read','Desk']:
  for i in [-1,1]:
   x=2.243*i
   if k=='Parcel':
    for j in range(4):use('cardboard_box_01',x+(.25 if j%2 else -.25),-1.84,.746+j//2*.342,U(-.08,.08))
    use('Takeout 0',x+.623,-1.836,.744)
   else:
    for j in range(2):
     z=.743+.368*j
     if j:box(wood,x,-1.828,z-.024,1.757,.476,.045)
     runbooks(x-.788,-1.892,z,34,j*3)
  if k=='Parcel':
   for j in range(4):use('cardboard_box_01',-2.49+.604*j,.171,1.024,pi/2+U(-.1,.1),U(.768,1.027))
   use('Takeout 1',.09,.05,1.025);use('Takeout 2',.446,.19,1.026)
  else:
   for i in range(4):
    for j in range(i+2):crop(i+j,-2.349+i*.435,.17,1.024+j*.037,.234,.298,.037,U(-.186,.184))
   use('office_notepads_8',-.317,.151,1.024,.169);use('binder_notebook_0',.31,.133,1.024,-.187)
  sign('Slip1',.18,-.18,.748,.63,.232)
 emit('Tenant '+k,.0024)
 origin=(0,0,0)
for o in old:
 if o.name.startswith('Pavilion '):row(o,o.name.split()[1])
for o in old[:]:
 if o.name.startswith('22 Print ')and o.name.split()[-1]in ('Cafe','Garden','Fresh','Ride','Read','Desk','Parcel'):
  old.remove(o);toss(o)
