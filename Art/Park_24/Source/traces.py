"""Shopfront work, cleanup props and small residual marks. Positions are in metres."""
C=collection('Shift equipment')
chrome=mat('Handrail','B8B8B4',.23,.85);gum=mat('Moulded tire','282A29',.84)
oak=mat('Beech','AB7348',.44);umber=mat('Water stained wood','754932',.62)
apron=mat('Apron','35605C',.87);linen=mat('Unbleached cloth','D1BA98',.81)
brick=mat('Bistro red','AC4E2E',.54);cream=mat('Soft white ceramic','F8F5EC',.24)
cocoa=mat('Coffee residue','633E28',.246);paper=mat('Thermal sheet','EBE6D9',.76)
glassjar=mat('Jade glaze','739789',.24);foam=mat('Milk foam','C69560',.47)
wrap=mat('Creased carton','B18B65',.81);binding=mat('Tape','E4C78D',.39)
slip=mat('Order ticket','DCAA43',.67);green=mat('Cuttings','526439',.63)
fade=mat('Dust','817C70',.73);scrape=mat('Scuffs','605E56',.69)
enamel=mat('Granite glaze','545E64',.28,.1)
def ring(m,x,y,z,rad,t,first=0,last=40):
 for j in range(first,last):
  ang=j*tau/40;nx=(j+1)*tau/40
  F(m,[(x+r*cos(a),y+r*sin(a),z) for r,a in [(rad,ang),(rad,nx),(rad-t,nx),(rad-t,ang)]])
def hoop(m,p,r,thick,n=32,ar=(0,tau)):
 x,y,z=p
 for j in range(n):
  a=ar[0]+(ar[1]-ar[0])*j/n;t=a+(ar[1]-ar[0])/n
  rod(m,(x+r*cos(a),y,z+r*sin(a)),(x+r*cos(t),y,z+r*sin(t)),thick,7)
def caddy():
 for f in [-1,1]:
  for g in [-1,1]:
   x,y=f*.372,g*.204
   rod(gum,(x-.019,y,.072),(x+.019,y,.072),.061,18)
   rod(chrome,(x-.023,y,.072),(x+.023,y,.072),.033,18)
   box(enamel,x,y,.123,.058,.046,.089)
   cyl(chrome,x,y,.159,.017,.832,14)
   cyl(gum,x,y,.968,.021,.038,14)
  rod(chrome,(f*.372,-.204,.993),(f*.372,.204,.993),.016)
  rod(gum,(f*.372,-.14,.993),(f*.372,.14,.993),.022)
 for z in [.176,.526,.879]:
  slab(enamel,0,0,z-.035,.829,.502,.035,.039)
  slab(oak,0,0,z,.767,.437,.008,.022)
  for g in [-1,1]:box(chrome,0,g*.234,z+.009,.787,.017,.021)
 box(apron,0,-.228,.732,.631,.029,.192)
 prefab('Work trolley')
caddy()
for v,m in enumerate([cream,glassjar,enamel]):
 rod(m,(0,0,0),(0,0,.078),.033,32,.047)
 cyl(m,0,0,.078,.047,.008);cyl(cocoa,0,0,.086,.043,.0005)
 ring(foam,0,0,.0866,.043,.003,2,33)
 hoop(m,(.048,0,.046),.022,.0055,18,(-1.94,1.76));prefab('Mug '+str(v))
for i,m in enumerate([oak,apron,brick]):
 slab(m,0,0,0,.299,.213,.012,.017)
 for j in [-1,1]:
  box(m,0,j*.102,.017,.284,.008,.019);box(m,j*.145,0,.017,.008,.202,.019)
 ring(umber,0,0,.0125,.045,.003,1,18);prefab('Tray '+str(i))
def parcel(w,d,h):
 box(wrap,0,0,h/2,w,d,h)
 for i in [-1,1]:box(linen,0,i*d*.245,h+.001,w-.005,d*.484,.002)
 box(binding,0,0,h+.003,w,.047,.002)
 for i in [-1,1]:box(binding,i*(w+.001)*.5,0,h*.759,.002,.047,h*.477)
 box(paper,.066,-d/2-.001,h*.624,.137,.002,.104)
 rr=rand(w)
 for j in range(25):
  box(gum,.023+j*.0034,-d/2-.0024,h*.624-.012,rr.uniform(.0005,.0028),.0005,.027)
 for j in range(3):box(enamel,.056,-d/2-.0025,h*.624+.031-j*.007,.092-j*.022,.0006,.0023)
 prefab('Taped parcel '+str(w))
for u in [.324,.437]:parcel(u,.27,u*.586)
def put(k,part,x,y,z,tw=0,sc=1):
 return timed(place(part,spot(k,x,y,z),yaw(k)+tw,sc),k)
def wipe(x,y,z,seed):
 rng=rand(seed)
 for j in range(3):
  u=x+rng.uniform(-.071,.071);v=y+rng.uniform(-.037,.036)
  ring(umber,u,v,z+j*.00014,.033+rng.random()*.012,.0017,j+5,j*3+25)
 for j in range(22):
  u=x+rng.gauss(0,.052);v=y+rng.gauss(0,.044)
  cyl(cocoa,u,v,z,.0007+rng.random()*.003,.00038,7)
def paperroll(x,y,z):
 slab(enamel,x,y,z,.139,.176,.119,.018)
 box(gum,x,y-.05,z+.119,.113,.022,.011)
 pts=[(-.05,.125),(-.058,.173),(-.076,.182),(-.093,.176),(-.11,.146),(-.12,.096),(-.122,.017),(-.134,-.02)]
 for (v,h),(V2,H2) in zip(pts,pts[1:]):
  F(paper,[(x+i*.042,y+j,z+k)for i,j,k in [(-1,v,h),(1,v,h),(1,V2,H2),(-1,V2,H2)]])
 for j in range(13):box(enamel,x-.003,y-.121-j*.00023,z+.093-j*.005,.027 if j%3 else .063,.001,.0014)
def towel(x,y,z):
 for i in range(14):
  q=i*.012
  def pt(t,r):
   return (x+t+.01*sin(r*21+t*12),y+r,z+.006*(1+sin(93*t+5*r))+.003*cos(189*t))
  for u,v in [(-.063,-.038),(-.038,.12),(.12,.125),(.125,.151)]:
   F(linen if .12!=u else brick,[pt(q,u),pt(q+.012,u),pt(q+.012,v),pt(q,v)])
C=collection('Cafe returns')
# Returned drinks, nested trays, printer and towel by the window.
k='Cafe';cx=2.139;cy=-2.91
put(k,'Work trolley',cx,cy,0)
for j in range(5):put(k,'Tray '+str(j%3),cx-.169,cy,.536+.027*j,-.047+j*.032)
for j in range(4):put(k,'Mug '+str((j+2)%3),cx+.085+j%2*.148,cy-.079+j//2*.14,.536,j*2.359)
put(k,'Taped parcel 0.437',cx+.093,cy,.184,.073)
put(k,'Tray 0',cx-.171,cy+.019,.887,.159)
for j in range(2):put(k,'Mug '+str(j),cx-.24+j*.126,cy+.021,.899,2.56-j*.411)
panelobj=panelat(k,'Label_return',cx,cy-.244,.732,.459,.174);timed(panelobj,k)
wipe(cx+.055,cy-.069,.888,k);towel(cx+.126,cy-.083,.889)
cyl(cream,cx+.156,cy+.123,.889,.064,.013)
rod(chrome,(cx+.104,cy+.114,.903),(cx+.235,cy+.148,.928),.0037,10)
timed(emit('Returns spills',spot(k,0,0),yaw(k)),k)
paperroll(.762,.001,1.024);wipe(-.028,.009,1.025,'pass');towel(-1.487,-.016,1.025)
for j in range(2):
 rod(paper,(.011+j*.168,.09,1.025),(.011+j*.168,.09,1.158),.031,24,.043)
 for i in range(9-j*3):cyl(cream,.011+j*.168,.09,1.154+.008*i,.045,.003)
for j in range(18):cyl(cocoa,-1.025+.062*sin(j*5.73),.084+.05*cos(1.28*j),1.025,.0025,.0019,7)
emit('Pass and printer',spot(k,0,0),yaw(k),.0007)
# Open & closed terrace states. Replace the original moulded tables (baked props)
# with cleaned tables, stacked chairs and strapped parasols on the same anchors.
slab(gum,0,0,.022,.469,.469,.039,.074);cyl(chrome,0,0,.06,.049,.649)
cyl(umber,0,0,.708,.569,.05,54);cyl(oak,0,0,.758,.552,.004,54);ring(chrome,0,0,.763,.56,.007)
prefab('Cleared patio table')
cyl(gum,0,0,.017,.224,.059);cyl(enamel,0,0,.076,.032,2.744)
for j in range(44):
 def vertex(j,i):
  a=tau*j/44;rad=[.123,.081,.16,.142,.054,.035][i]*(1. if j%2 else 1.36)
  return (rad*cos(a),rad*sin(a),[1.058+(j%2)*.075,1.58,1.964,2.346,2.756,2.801][i])
 for i in range(5):F(apron if j//4%2 else linen,[vertex(j,i),vertex(j+1,i),vertex(j+1,i+1),vertex(j,i+1)])
cyl(umber,0,0,1.541,.119,.059);cyl(chrome,0,0,2.796,.039,.054)
prefab('Tied parasol')
for j in range(4):
 z=.441+j*.093
 slab(apron if j%2 else brick,0,-.029*j,z,.418,.405,.046,.08)
 for i in [-1,1]:
  for f in [-1,1]:rod(chrome,(i*.209,.211*f-.029*j,z-.426),(i*.171,.173*f-.029*j,z),.011)
  rod(chrome,(i*.181,.172-.029*j,z),(i*.181,.216-.029*j,z+.398),.012)
 box(umber,0,.212-.029*j,z+.326,.387,.033,.099)
prefab('Banded chairs')
for ob in prev:
 if ob.type!='MESH':continue
 x,y,z=ob.matrix_world.translation;n=ob.name
 if -22<x<-11 and -118<y<-105 and n.startswith(('Willow','Apricot','Sunshade','Coffee table','office_notepads_4','Takeout ')):
  timed(ob,'Cafe')
  if n.startswith(('Coffee table','Sunshade')):
   timed(place('Cleared patio table' if n.startswith('Coffee') else 'Tied parasol',(x,y,z)),'Cafe',rev=True)
   if n.startswith('Coffee'):timed(place('Banded chairs',(x+.61,y-.41,z),-.12),'Cafe',rev=True)
 if n=='P23 Market bouquets' or (-110.1<x<-108.25 and 11.14<y<20.36 and (ob.users_collection[0].name=='P23 | Garden' and x>-109.762 or n.startswith(('Rose ','watering_can')))):
  timed(ob,'Garden')
# Pushcarts: stock waiting for collection, repair wheels and thin stacks of archive jobs.
for k,label,cx in [('Parcel','packing',-2.192),('Desk','labels',2.192),('Read','hold',2.306),('Ride','repair',-2.246),('Fresh','local',2.17)]:
 C=collection(k+' service');cy=-2.821;rr=rand('shift'+k)
 put(k,'Work trolley',cx,cy,0)
 timed(panelat(k,'Label_'+label,cx,cy-.244,.732,.464,.176),k)
 for j in range(2):put(k,'Taped parcel 0.324',cx-.183+j*.344,cy,.184,rr.uniform(-.17,.17))
 if k=='Parcel':
  put(k,'Taped parcel 0.437',cx-.084,cy,.536,-.05)
  put(k,'Taped parcel 0.324',cx-.174,cy,.887,-.086)
  put(k,'Taped parcel 0.324',cx+.151,cy,.887,.116,.872)
  put(k,'Taped parcel 0.324',cx-.123,cy,1.081,.181,.803)
 elif k in ['Desk','Read']:
  palette2=[enamel,brick,apron,linen,slip,glassjar]
  for j in range(6):
   x=cx-.218+j%3*.224;y=cy;z=[.536,.887][j//3]
   for i in range(rr.randint(3,9)):
    thick=rr.uniform(.019,.044);w=rr.uniform(.128,.195);d=rr.uniform(.218,.307);rot=rr.uniform(-.122,.122);m=rr.choice(palette2)
    box(m,x,y,z+.001,w,d,.002,rot);box(paper,x,y,z+thick*.5,w-.005,d-.006,thick-.004,rot)
    box(m,x,y,z+thick-.001,w,d,.002,rot)
    X,Y=offset(x,y,rot,0,-d*.5);box(m,X,Y,z+thick*.5,w,.004,thick,rot)
    if rr.random()<.27:box(slip,x+.04,y-.103,z+thick-.003,.027,.168,.001,rot)
    z+=thick
 elif k=='Ride':
  for j in range(2):
   y=cy-.112+j*.19;x=cx-.049
   hoop(gum,(x,y,1.213),.301,.024,52);hoop(chrome,(x,y,1.213),.282,.009,52)
   rod(chrome,(x,y-.048,1.213),(x,y+.048,1.213),.024)
   for i in range(30):
    ang=tau*i/30;rod(chrome,(x,y-.034+.068*(i%2),1.213),(x+.288*cos(ang),y,1.213+.288*sin(ang)),.0016,6)
   rod(enamel,(x+.212,y,.88),(x+.217,y,1.079),.015)
  box(brick,cx,cy,.646,.52,.329,.217);box(gum,cx,cy,.763,.546,.35,.031)
 else:
  for j in range(2):
   z=.536+j*.351
   for f in [-1,1]:
    for h in [.032,.098,.164]:box(oak,cx,cy+f*.186,z+h,.683,.016,.052)
    box(umber,cx+f*.338,cy,z+.103,.026,.383,.207)
   box(wrap,cx,cy,z+.054,.655,.359,.107)
   apples=[t for t in prev if t.name.startswith(('food_apple','food_orange','orange_','pear_')) and t.type=='MESH']
   for i in range(15):
    if i in [0,2,5] and j:continue
    x=cx+(i%5-2)*.119;y=cy+(i//5-1)*.118
    if apples:
     src=rr.choice(apples);timed(obj('24 Orchard',src.data,spot(k,x,y,z+.117),rr.uniform(0,tau),src.scale),k)
    else:cyl(slip,x,y,z+.116,.044,.086)
 if B.f:timed(emit(k+' sorted goods',spot(k,0,0),yaw(k),.001),k)
# Florist trimmings and traces under the removed displays.
for k in storefront:
 C=collection(k+' footfall')
 rr=rand('clean'+k)
 for j in range(32):
  f=rr.choice([-1,1]);x=f*rr.uniform(1.64,2.86);y=rr.uniform(-3.24,-2.68)
  if k=='Garden':
   rod(green,(x,y,.02),(x+rr.uniform(-.08,.02),y+rr.uniform(.02,.122),.022),.0018,6)
   for a in range(rr.randint(1,4)):
    ang=rr.uniform(0,tau)
    F(rr.choice([brick,linen,green,foam]),[(*offset(x,y,ang,u,v),.02+h) for u,v,h in [(0,0,0),(.014,-.01,.002),(.031,.002,.008),(.013,.009,.006)]])
  elif j%2==0:box(rr.choice([fade,scrape]),x,y,.017,rr.uniform(.002,.005),rr.uniform(.018,.139),.0006,rr.uniform(-.63,.63))
 if k=='Garden':
  emit("Florist trimmings",spot(k,0,0),yaw(k))
  for f in [-1,1]:
   for i in range(3):
    ring(fade,f*2.402+.36*(i-1),-2.769,.02,.118,.007,rr.randint(0,11),rr.randint(21,39))
   if i==2:box(apron,f*2.402,-3.008,.727,.516,.017,.157)
   timed(panelat(k,'Label_cut',f*2.402,-3.019,.727,.381,.145),k)
  timed(emit('Florist placards',spot(k,0,0),yaw(k)),k)
 if B.f:emit(k+' wheel scuffs',spot(k,0,0),yaw(k))
