"""Removable street retail. Each base mesh is shared by businesses of the same trade."""
fir=mat('Oak frame','98613E',.55);nut=mat('End grain','694934',.81)
strap=mat('Band','B7B5A5',.31,.74);rub=mat('Heel','25282B',.84)
olive=mat('Crate','42695F',.53);rust=mat('Crate orange','BC582C',.46)
stock=mat('Card stock','DECC9E',.83);black=mat('Chalkboard','273032',.81)
grey=mat('Traction','686560',.72);peel=mat('Apple','B83524',.29)
pad=mat('Buffer','806F61',.74);paste=mat('Seal','C2A15E',.65)
C=collection('Shopfront fittings')
def part(base,fn):
 if base not in kit:fn();prefab(base)
def easel():
 for side in [-1,1]:
  x=side*.263
  for f in [-1,1]:
   p=(x,.252*f,.025);q=(x,0,1.124)
   rod(fir,p,q,.026,8);cyl(rub,x,.252*f,0,.029,.049)
  rod(strap,(x,-.155,.437),(x,.155,.437),.006)
  rod(strap,(x-.038,0,1.099),(x+.038,0,1.099),.014,16)
  box(fir,0,.101*side,.967,.533,.041,.045)
 box(nut,0,-.112,.62,.512,.042,.759)
 box(black,0,-.137,.622,.479,.012,.706)
 for h in [.282,.907]:box(paste,0,-.147,h,.411,.006,.005)
 box(fir,0,-.153,.209,.562,.154,.04)
 for j in range(3):box(stock,.113+j*.038,-.171,.236,.013,.082,.013,-.26+j*.24)
def bins():
 for j in range(5):
  m=[olive,rust,olive,olive,rust][j];z=j*.106
  box(m,0,0,z+.017,.613,.428,.032)
  for i in [-1,1]:
   x=.296*i;y=.202*i
   for h in [.036,.069,.114,.162,.181]:box(m,0,y,z+h,.61,.017,.011)
   for t in range(21):box(m,(t-10)*.029,y,z+.098,.007,.012,.151)
   box(m,x,0,z+.093,.019,.411,.162)
   for t in [-1,1]:box(m,x,y*t,z+.098,.031,.031,.176)
   box(m,0,y,z+.18,.621,.046,.015)
  box(stock,-.102,-.221,z+.114,.163,.003,.052)
def wheel():
 for i in [-1,1]:
  x=i*.242;rod(black,(x,.181,.017),(x,-.18,.017),.017,10)
  rod(strap,(x,0,.018),(x,0,.425),.012,10)
 rod(black,(-.25,0,.03),(.25,0,.03),.018)
 for j in range(3):
  y=-.125+j*.118;z=.385;x=-.051+j*.039
  for i in range(48):
   a=tau*i/48;t=tau*(i+1)/48
   for r,w,m in [(.334,.026,rub),(.306,.011,strap)]:
    rod(m,(x+r*cos(a),y,z+r*sin(a)),(x+r*cos(t),y,z+r*sin(t)),w,8)
   if j==1 and i%2==0:rod(strap,(x,y-.041,z),(x+.306*cos(a),y,z+.306*sin(a)),.0017,7)
  for h in [-1,1]:box(rust,x+.318*h,y,.384,.059,.061,.037)
def drop():
 for i in range(3):
  box(nut,0,0,.026+.345*i,.634,.407,.042)
  for side in [-1,1]:
   box(fir,0,side*.194,.11+.345*i,.608,.022,.144)
   box(fir,side*.304,0,.116+.345*i,.024,.369,.186)
  for j in range(12):
   x=-.252+.046*j
   if j+i in (5,6):continue
   h=.222+.058*cos(j*i*7+2*j)
   box([paste,olive,stock,nut,black,rust][(j+2*i)%6],x,0,.053+.345*i+h/2,.036,.24,h,.03*sin(j*7))
   box(stock,x,0,.054+.345*i+h,.029,.227,.002)
 for f in [-1,1]:
  for g in [-1,1]:box(fir,.315*f,.181*g,.461,.029,.03,.914)
for kind,fn in [('Swing sign',easel),('Return bins',bins),('Repair tyres',wheel),('Return shelf',drop)]:part(kind,fn)
for k in storefront:
 C=collection(k+' sidewalk')
 stamp={'R01':'local','R02':'bake','R03':'repair','R04':'hold','R05':'pickup','R06':'cut','R07':'local','R08':'bake','R09':'offer','R10':'labels','R11':'pickup','R12':'repair','R13':'offer','R14':'cut','R15':'bake','S01':'offer','S02':'repair','S03':'pickup','S04':'local','S05':'pickup'}[k]
 item={'repair':'Repair tyres','local':'Return bins','hold':'Return shelf','labels':'Return shelf'}.get(stamp,'Swing sign')
 rr=rand('perimeter'+k);sign=-1 if k in ('S02','R02','R12','R11','R06','R14','R04') else 1
 u=sign*rr.uniform(2.176,2.59);v=-rr.uniform(.498,.724)
 rot=rr.uniform(-.28,.316)
 # Both frontages share their pavement with an approach route.
 # Use a removable wall rail rather than placing feet across that approach.
 if k in ('S05','R11'):
  box(black,0,0,0,.552,.067,.61)
  for g in [-1,1]:
   box(fir,g*.276,0,0,.027,.083,.652)
   box(fir,0,0,g*.312,.573,.083,.026)
   rod(strap,(g*.201,.023,.31),(g*.201,.023,.414),.008,10)
  timed(emit(k+' hanging board',spot(k,u,-.074,1.429),yaw(k),.004),k)
  timed(panelat(k,'Label_'+stamp,u,-.11,1.573,.469,.178),k)
  timed(panelat(k,k+'_Hours',u,-.11,1.308,.443,.284),k)
  continue
 timed(place(item,spot(k,u,v,.008),yaw(k)+rot),k)
 def transfer(x,y,z,w):
  X,Y=offset(u,v,rot,x,y)
  timed(panelat(k,'Label_'+stamp,X,Y,z,w,w*.379,rot),k)
 if item=='Swing sign':
  transfer(0,-.15,.764,.428)
  # Match the standing board with another reversible, bilingual hours insert.
  X,Y=offset(u,v,rot,0,-.15)
  timed(panelat(k,k+'_Hours',X,Y,.481,.381,.245,rot),k)
 elif item=='Return shelf':transfer(0,-.21,.812,.321)
 elif item=='Repair tyres':
  box(stock,0,-.174,.654,.32,.012,.131)
  timed(emit(k+' repair tag',spot(k,u,v),yaw(k)+rot),k);transfer(0,-.182,.654,.316)
 else:transfer(0,-.231,.502,.327)
 for j in range(18):
  x=u+rr.uniform(-.353,.351);y=v+rr.uniform(-.261,.268)
  box(grey if j%3 else pad,x,y,.0096,.004,rr.uniform(.015,.111),.0007,rot+rr.uniform(-.31,.251))
 emit(k+' equipment scuffs',spot(k,0,0),yaw(k))
