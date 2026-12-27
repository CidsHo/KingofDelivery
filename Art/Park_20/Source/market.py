C=collection('Kiosk');Z=-6.12
o=b.data.objects['Shops | Bakery_7']
deletefaces(o,lambda p,m:m in ['crust','butter','bark','cocoa','toast','glaze','sand','Prices'])
# The narrow price holders match the tray order from the customer's right.
codes=matim('Case cards','Baked.png',.17)
for row,z in enumerate([.92,1.203]):
 for j in range(4):
  x=-11.113+(j-1.5)*.56
  p=panel(codes,(x,-.141,Z+z+.039),.293,.088,pi)
  for uv in p.data.uv_layers.active.data:uv.uv.x=((3-j)+uv.uv.x)*.25
  if j<2:
   for side in [-1,1]:
    if j==0 and side<0 and row:continue
    scale=U(.83,1.01)
    place(['strawberry_chocolate_cake','carrot_cake'][j],(x+side*.128,-.384+U(-.089,.065),Z+z+.001),U(0,tau),scale)
   if row==0:place('carrot_cake' if j else 'strawberry_chocolate_cake',(x,-.649,Z+z+.001),U(0,tau),.824)
  else:
   for u in range(3):
    for v in range(3):
     if rnd()<(.39 if j==2 and row else .135):continue
     isroll=j==2
     part=pick(['hamburger_buns_01','hamburger_buns_02','hamburger_buns_03']) if isroll else 'croissant'
     place(part,(x+(u-1)*.173+U(-.011,.011),-.46+(v-1)*.179+U(-.023,.023),Z+z+.001),U(-.37,.37)+(pi*.5 if not isroll else U(0,tau)),U(.97,1.25) if isroll else U(.74,.856))
# Replace the grey proxy at front of house. Two exposed groups, cup rails and steam arms.
shell=b.data.objects['Shops | Shops_shell_20']
deletefaces(shell,lambda p,m:m in ['black','alloy'] and -13.397<p.x<-12.625 and p.z>Z+1.011 and p.z<Z+1.568 and -.8<p.y<-.24)
for o in list(b.data.collections['P19 | Shops'].objects):
 if 'Mug' in o.name:b.data.objects.remove(o,do_unlink=True)
porcelain=mat('Enamel','ebe6d6',.205,.12)
steel=mat('Chromed','bec7cd',.133,.92)
tint=mat('Oxide','7c231e',.237,.37)
box(steel,0,-.165,.244,.689,.239,.377)
box(tint,0,-.041,.383,.71,.425,.211)
box(steel,0,.157,.381,.671,.047,.17);box(black,0,.184,.398,.626,.009,.061)
box(steel,0,0,.066,.705,.555,.065);box(dark,0,.109,.098,.654,.321,.007)
for j in range(38):box(steel,-.312+j*.01686,.113,.108,.006,.31,.01)
for x in [-.316,.316]:
 box(tint,x,-.092,.225,.046,.385,.333)
 for y in [-.227,.225]:cyl(black,x,y,0,.024,.041)
for i in [-1,1]:
 x=i*.123
 for z,r,h,m in [(.263,.066,.029,black),(.232,.054,.032,steel),(.204,.042,.032,steel),(.194,.026,.018,bronze)]:
  cyl(m,x,.092,z,r,h,32)
 for d in [-1,1]:rod(steel,(x,.092,.199),(x+d*.031,.098,.164),.006,12)
 rod(steel,(x,.132,.231),(x+i*.041,.191,.222),.013)
 rod(black,(x+i*.041,.191,.222),(x+i*.083,.311,.212),.019,18)
 rod(steel,(i*.281,.11,.292),(i*.311,.196,.194),.008)
 rod(steel,(i*.311,.196,.194),(i*.321,.204,.115),.008)
 for j in range(5):
  t=x+(j-2)*.032
  rod(steel,(t,.181,.398),(t,.196,.398),.011,18)
  rod(led if j==2 else dark,(t,.195,.398),(t,.198,.398),.008,12)
 for z,y,r,m in [(.387,.18,.038,steel),(.387,.21,.034,black),(.387,.238,.017,gold)]:
  rod(m,(i*.251,y,z),(i*.251,y+.028,z),r,28)
for i in range(3):rod(steel,(-.333,-.245+i*.179,.504),(.333,-.245+i*.179,.504),.005)
for i in range(5):
 for j in range(2):
  x=(i-2)*.12;y=-.166+j*.151
  if i==1 and j:continue
  rod(porcelain,(x,y,.488),(x,y,.559),.042,26,.029)
  for k in range(12):
   def h(a):return (x+.037+.018*cos(a),y,.524+.022*sin(a))
   rod(porcelain,h(k*tau/12),h((k+1)*tau/12),.0045,7)
exp=done('Espresso2',.0027,True);exp.location=(-13.009,-.534,Z+1.004)
# Consumables at the back of the worktop and team order for collection
for j in range(4):
 for i in range(3+j):
  rod(porcelain,(-12.642+j*.104,-2.536,Z+1.074+i*.023),(-12.642+j*.104,-2.536,Z+1.198+i*.023),.028,22,.044)
  cyl(porcelain,-12.642+j*.104,-2.536,Z+1.194+i*.023,.046,.006,22)
for i in range(3):place('Cup',(-12.067+i*.108,-2.547,Z+1.074),U(-.42,.27))
place('potted_plant_04',(-8.645,-2.76,Z+1.074),1.45,.92)
place('Bag',(-24.574,-.132,Z+1.038),-.25,.78)
place('Cup',(-24.38,-.134,Z+1.038),-.03)
for x in [-25.784+i*1.148 for i in range(-2,3)]:
 for j in [-1,1]:
  box(dark,x+j*.554,-2.637,Z+1.047,.032,.042,2.064)
  box(steel,x+j*.054,-2.593,Z+1.115,.022,.022,.514)
  for h in [.869,1.36]:box(black,x+j*.054,-2.61,Z+h,.033,.062,.019)
 box(dark,x,-2.633,Z+.086,1.093,.083,.131)
 for j in range(7):box(al,x,-2.59,Z+.038+.014*j,1.04,.009,.004)
 plane(pane,(x+.542,-2.631),(x-.542,-2.631),Z+.151,Z+1.977)
 box(led,x,-2.611,Z+1.975,1.096,.021,.014)
done('Station • compressors and dispensers',.002)
for x in [-26.62,-25.18,-12.77,-10.53]:light((x,-1.47,Z+2.812),27,1.24,(1,.87,.76),(x,-2.89,Z+1.19),9)
for o in b.data.collections['P19 | Shops'].objects:
 if o.type=='LIGHT':
  o.data.animation_data_clear();animate(o.data,'energy',o.data.energy,o.data.energy*.49)

