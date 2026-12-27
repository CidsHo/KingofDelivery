mix={
2:('Fashion Sport Salon Tech Bake Noodle','terra','Stage'),
3:('Tech Salon Sport Fashion Noodle Bake','navy','Studio'),
4:('Sport Fashion Bake Salon Tech Noodle','moss','Home'),
5:('Noodle Bake Tech Fashion Salon Sport','plum','Table')}
def deck(level):
 def surfaces(l,d,r,t,k,roof,h,tile=1.6):
  rects=[(l,d,r,t)]
  for xx,yy,uu,vv in [(-24,-41.69,0,-33.89),(-29.858,-30,-22.058,-14),(-2.026,-33.612,5.774,-25.612)]:
   for rect in rects.copy():
    a,c,e,f=rect
    if a>=uu or c>=vv or e<=xx or f<=yy:continue
    rects.remove(rect)
    for i,j,m,n in ((a,c,min(e,xx),f),(max(a,uu),c,e,f),(max(a,xx),c,min(e,uu),min(f,yy)),(max(a,xx),max(c,vv),min(e,uu),f)):
     if m-i>.006 and n-j>.006:rects.append((i,j,m,n))
  for a,c,e,f in rects:floor(a,c,e,f,k,roof,h,tile)

 def zone(label,power='Mall_Entry'):sect(f'{level:02} | '+label,power)
 def route(k,pts):paths[str(level)+'_'+k]=dict(z=round(Z,2),pts=pts)
 def camera(k,p,t,f=20,sy=.041):
  name=f'L{level}_'+k
  d=b.data.cameras.new(name);d.lens=f;d.clip_start=.022;d.clip_end=610;d.shift_y=sy
  o=obj('P09 '+name,d);o.location=(*p,Z+1.53)
  aim=V((*t[:2],t[2]+Z));o.rotation_euler=(aim-o.location).to_track_quat('-Z','Y').to_euler()
  cameras.append([name,*p,round(Z+1.53,2),*t[:2],round(Z+t[2],2),f,sy])
 kinds,accent,theme=mix[level]
 zone('Galleria')
 # Cut the escalator opening and the two switchback stairs out of the stone deck.
 for x1,y1,x2,y2 in [(-25,-41.96,3.36,-40.75),(-25,-40.75,3.45,-39.45),(-25,-39.45,4.67,-30.36),(-29.93,-30.36,5.927,-24),(-29.93,-24,-4.18,-13.61),(-24,-13.61,-4.18,-11),(.39,-24,5.927,-11),(-24,-11,5.927,-8.6),(-24,-8.6,3.38,-6.056)]:
  if y2-y1<.02:continue
  surfaces(x1,y1,x2,y2,'stone' if level in (3,5) else 'limestone',True,4.172,1.6)
 for l,d,r,t in [(4.67,-39.45,5.927,-30.36),(-29.93,-31.36,-25,-30.36),(-29.93,-13.61,-24,-12.63),(-25,-41.96,3.38,-40.75)]:
  if d> -40:surfaces(l,d,r,t,'limestone',True,4.172)
 for a,c,e,f in [(-29.93,-39.44,-28.395,-31.36),(-25.214,-39.44,-25,-31.36),(-28.395,-39.44,-25.214,-37.28),(-29.925,-12.63,-28.395,-8.55),(-25.214,-12.63,-24,-8.55),(-27.45,-41.94,-25,-39.44),(-27.45,-8.55,-24,-6.07),(-25.214,-8.55,-24,-6.07),(3.36,-41.95,3.45,-40.75),(3.38,-8.6,3.45,-6.05)]:
  if a==-27.45 and c==-8.55:continue

  surfaces(a,c,e,f,'limestone',True,4.172,1.6)
 # Structural soffits carry each shop floor. Unoccupied closets close off the curved returns.
 for aa,dd,uu,vv in [(-24,-41.69,0,-33.89),(-29.858,-30,-22.058,-14),(-2.026,-33.612,5.774,-25.612)]:
  box('Carrier',(aa+uu)/2,(dd+vv)/2,-.177,uu-aa,vv-dd,.11,'stone')
  box('Fire stop',(aa+uu)/2,(dd+vv)/2,4.209,uu-aa,vv-dd,.097,'stucco')
 # Fire stairs originate on the second deck. At intermediate floors the inside rail guards the descending flight.
 for yy,sy in [(-12.613,1),(-31.401,-1)]:
  if level==2:
   box('Bottom landing',-26.804,yy+sy*2.921,-.083,3.207,5.881,.159,'limestone')
  elif level==5:rail(-28.284,yy,-26.799,yy)
  if level<5:
   for t in range(4):
    a=yy+.18*sy+t*1.38*sy
    zz=.156+2.4*(a-yy)*sy/4.47
    rod('Inner rail',(-26.811,a,zz-.18),(-26.811,a,zz+.818),.028,'iron')
   rod('Inner rail',(-26.811,yy,.986),(-26.811,yy+sy*4.442,3.399),.037,'steel')
 # Rounded 2.55 m returns align to the same mullion datum as the office facade.
 for x,y,u,v in [(-27.45,-41.935,3.45,-41.935),(-27.45,-6.065,3.45,-6.065),(-29.935,-39.45,-29.935,-8.55),(5.935,-39.45,5.935,-8.55)]:
  curtain(x,y,u,v,4.8,1.86)
 for x,y,a in [(3.45,-39.45,-90),(3.45,-8.55,0),(-27.45,-8.55,90),(-27.45,-39.45,180)]:
  def corner(j,r=2.485):return x+r*cos(rad(a+15*j)),y+r*sin(rad(a+15*j))
  for i in range(6):curtain(*corner(i),*corner(i+1),4.8)
  points=[(x,y)]+[corner(j) for j in range(7)]
  for z,c in [(-.011,'stone'),(4.175,'stucco')]:
   geo('Rounded return',[(u,v,z) for u,v in points],[tuple(range(len(points)))],c)
 # Vertical shade blades on the staff-only window bay.
 wall(.118,-33.847,5.85,-33.847,4.177,'smoked',.079)
 for i in range(19):box('Shade blade',.247+i*.301,-33.971,2.08,.067,.224,4.158,'brass',.006,.148)
 for i in range(3):
  box('Plant enclosure',.943+1.819*i,-37.664,1.711,1.514,4.021,3.422,'iron',.048)
  for j in range(6):box('Louvre',.943+i*1.819,-39.695,.906+j*.338,1.401,.04,.125,'steel',.003)
 # Conceal residual non-public perimeter slots and return polished stone on the reveals.
 for x,y,u,v in [(-24,-41.912,-24,-33.889),(-29.96,-30.041,-22.066,-30.041),(-29.92,-13.956,-22.066,-13.956)]:
  wall(x,y,u,v,4.18,'stone',.089)
 wall(-29.91,-12.547,-28.406,-12.547,4.17,'stone')
 wall(-29.91,-31.457,-28.406,-31.457,4.17,'stone')
 for z in [.053,3.76,4.45]:
  box('South transom',-12,-41.999,z,30.946,.113,.074,'brass')
 for x in (-4.117,.326):rail(x,-23.867,x,-11.122)
 if level<5:
  for x in [-3.05,-1.235]:escalator(x,-23.08,4.8,30)
 else:
  rail(-4.118,-23.87,.326,-23.87)
  box('High clerestory',-1.93,-17.501,4.193,4.943,13.128,.11,'cream')
  for i in range(9):box('Lantern',-1.87,-23.14+i*1.467,4.112,4.568,.114,.092,luminous(),.006)
 for x1,y1,x2,y2 in [(-25,-32.932,-4.84,-32.932),(-21.104,-29.998,-21.104,-14),(-21.08,-13.2,-6,-13.2)]:
  a=math.atan2(y2-y1,x2-x1)
  for y,w,k in [(0,.203,accent),(.137,.026,'brass')]:
   box('Inlay',(x1+x2)/2-y*sin(a),(y1+y2)/2+y*cos(a),.001,math.dist([x1,y1],[x2,y2]),w,.001,k,0,a)
 # Twin shuttle, a perimeter passage and south landing.
 lift(2.036,-21.312,4.18,level,open=True)
 sign('Lifts',3.273,-21.455,3.539,0,1.993,accent)
 for y in [-26.1,-22.79]:
  if y==-26.1:continue
  panel(3.483,y,2.707,.216,211,4.102)
 blade('Esc' if level<5 else 'Event',-2.232,-25.532,0,3.235,4.176)
 blade(theme,-2.968,-9.291,180,3.228,4.176)
 # Back of the office lifts stays fixed through 2–5, even though these floors only stop at the shuttle.
 for l,v,r,w in [(-15,-19.98,-15,-16),(-9,-19.98,-9,-16),(-15,-16,-9,-16)]:
  wall(l,v,r,w,4.175,'smoked')
 for i in range(39):box('Sweep fins',-14.874+i*.151,-15.879,2.069,.068,.146,4.138,'oak',.009)
 box('Medallion',-11.876,-15.743,2.187,2.796,.163,2.728,accent,.036)
 letters('Mall.Level',f'0{level}',-11.876,-15.64,2.291,2.28,180,'paper','data')
 # Active family restroom, partition doors and a changing table.
 for x in [-14.997,-9.003]:wall(x,-26.093,x,-19.98,4.169,'stone')
 wall(-14.99,-19.98,-9.01,-19.98,4.169,'stone')
 wall(-14.99,-26.093,-12.942,-26.093,4.169,'stone')
 wall(-11.058,-26.093,-9,-26.093,4.169,'stone')
 box('Soffit',-12,-26.093,3.491,1.889,.134,1.36,'stone')
 sign('Wash',-12,-26.224,3.227,0,1.949,accent)
 for x in (-14.004,-12.308,-10.641):
  box('Cistern',x,-20.318,.563,.792,.424,1.126,'enamel',.04)
  cyl('Pan',x,-20.857,.234,.223,.468,'enamel',24,.313,.013);cyl('Seat',x,-20.863,.479,.331,.043,'cream',24)
  box('Button',x,-20.538,.901,.198,.042,.114,'steel')
  wall(x+.825,-22.244,x+.825,-20.001,2.337,'sand',.068)
  box('Cubicle',x+.47,-22.241,1.157,.684,.052,2.119,'oak',.007)
  box('Privacy leaf',x-.684,-22.709,1.157,.957,.052,2.119,'oak',.005,pi/2)
 box('Vanity',-9.514,-24.428,.855,.841,2.301,.198,'cream',.026)
 box('Mirror',-9.112,-24.428,1.644,.022,2.344,1.173,'chrome')
 for y in (-24.921,-23.94):
  cyl('Sink',-9.61,y,.933,.267,.159,'enamel',32)
  rod('Tap',(-9.226,y,.881),(-9.226,y,1.205),.027,'steel')
  rod('Tap',(-9.226,y,1.205),(-9.471,y,1.205),.022,'steel')
 box('Infant station',-14.484,-24.491,.83,.81,1.246,.108,'sage',.029)
 panel(-12,-24,2.717,.232,194,4.092)
 panel(-12,-21,3.267,.234,217,4.092)
 # Two enclosed stairs at opposite ends of the western return, independent of the escalator well.
 for north in (0,1):
  yy=-12.613 if north else -31.401;sy=1 if north else -1
  x=-26.809
  for i in [-1,1]:wall(x+i*1.624,yy,x+i*1.624,yy+sy*5.878,4.8,'stucco')
  wall(x-1.624,yy+sy*5.878,x+1.624,yy+sy*5.878,4.8,'stucco')
  for i in [-1,1]:wall(x+i*1.383,yy,x+i*1.8,yy,4.176,'terra')
  box('Upper return',x,yy,3.526,2.357,.139,1.301,'stucco')
  sign('Fire',x,yy-.113*sy,3.324,0 if north else 180,1.946,accent)
  if level<5:
   for i in range(15):
    for j,z in enumerate([.16*(i+1),4.8-.16*i]):
     cx=x-.756+j*1.512
     box('Stair',cx,yy+sy*(.192+.295*i),z-.097,1.388,.295,.194,'limestone')
     box('Nose',cx,yy+sy*(.059+.295*i),z+.002,1.381,.017,.004,'iron')
   box('Half landing',x,yy+sy*5.135,2.299,3.207,1.34,.202,'limestone')
   for j in [-1,1]:
    rod('Flight rail',(x+j*1.459,yy,1.12 if j<0 else 5.759),(x+j*1.459,yy+sy*4.45,3.369),.036,'steel')
   panel(x,yy+sy*4.683,2.243,.229,86,4.752)
  if level==5:box('Crown',x,yy+sy*2.908,4.202,3.367,6.125,.097,'stucco')
 # Six convertible 8 m bays.
 zone('Tenancies','Mall_Shops')
 bays=[(-16,-33.89,180),(-8,-33.89,180),(0,-33.89,180),(-22.058,-30,90),(-22.058,-22,90),(-2.026,-25.612,-90)]
 base=[[2.036,-20.4],[2.036,-24.72],[-6.236,-24.72],[-6.236,-30.422]]
 route('Lift',base)
 for j,((x,y,deg),kind) in enumerate(zip(bays,kinds.split())):
  id=str(level)+str(j+1).zfill(2)
  start,end=mount(id,kind,x,y,deg,(j,level) in [(2,2),(5,3),(0,4),(3,5)])
  if j<3:path=[base[-1],[start[0],-30.422],end]
  elif j<5:path=[base[-1],[-18.822,-30.422],[-18.822,start[1]],end]
  else:path=[[-6.236,-30.422],[-6.236,start[1]],end]
  route(id,path)
 route('North',[base[-1],[-6.236,-13.517],[-5.249,-13.517],[-5.249,-9.22],[-2.673,-9.22]])
 route('West',[base[-1],[-18.822,-30.422],[-18.822,-14.437],[-6.236,-14.437]])
 route('Wash',[base[-1],[-12,-30.422],[-12,-24.26]])
 zone('Gathering')
 for x,y in [(-20,-31.017),(-14,-31),(-8,-31),(-4,-27.772),(-24.732,-31.046),(-26,-13.543),(-18.381,-24),(-19.731,-17.325),(-12.414,-14.537),(-7.221,-18.423),(-6.194,-23.117),(-1.92,-8.752),(3.367,-10.466),(3.137,-15.716)]:
  panel(x,y,2.374,.222,322,4.09)
  for j in (-1,1):
   cyl('Reflector',x+j*1.363,y,4.141,.103,.068,'steel',18)
   cyl('Beam',x+j*1.363,y,4.092,.077,.039,luminous(),16)
 for x,y,a in [(-16.484,-20,90),(-7.656,-20,90),(-13.976,-27.576,180),(4.611,-13.227,90)]:
  bench(x,y,2.725,a);pot(x+1.872*cos(rad(a)),y+1.872*sin(rad(a)),1.424)
 for x,y in [(-16.333,-27.612),(-7.693,-27.562),(-16.377,-15.609),(-7.628,-15.602)]:
  cyl('Pier',x,y,2.08,.314,4.16,'limestone',32)
  for z,h,k in [(.2,.393,'brass'),(3.836,.413,accent),(3.614,.026,luminous())]:cyl('Ring',x,y,z,.328,h,k,32)
 for i in range(4):
  x=-20+4*i
  panel(x,-10.218,2.651,.202,211,4.081)
  for j in (-1,1):
   rod('Pendant cable',(x+.66*j,-10.217,4.128),(x+.66*j,-10.217,2.759),.014,'iron')
   cyl('Pendant',x+.66*j,-10.217,2.764,.224,.283,accent,28,.095)
   cyl('Lens',x+.66*j,-10.217,2.618,.191,.014,luminous())
 north_hall(level,theme,accent)
 blade(theme,-12,-12.916,180,3.019,4.17)
 camera('Main',(-6.19,-29.911),(-14.266,-32.721,1.663),20,.051)
 camera('Theme',(-7.078,-13.742),(-13.277,-10.167,1.415),21,.042)
 camera('Flight',(2.296,-24.899),(-2.381,-18.655,2.261),19,.097)
 camera('West',(-17.817,-23.656),(-21.013,-19.312,1.633),20,.052)
 camera('Lift',(1.71,-25.44),(3.16,-20.712,1.753),19,.06)
def north_hall(l,theme,accent):
 # Four distinct uses of the 16 m frontage.
 for i in range(4):
  x=-20.193+i*4.01
  for y in [-7.591]:
   box('Consoles',x,y,.442,3.935,.757,.884,accent,.009)
   box('Countertop',x,y,.919,3.949,.809,.079,'limestone',.006)
   for j in range(4):
    box('Cupboard',x-1.461+j*.967,y-.393,.473,.95,.022,.721,'smoked' if i%2 else 'oak',.003)
    box('Pull',x-1.461+j*.967,y-.414,.676,.249,.036,.03,'brass')
  if l==2:
   # Sand-cast ceramic sculptures, lithographs, pinspots and unframed colour studies
   box('Print cradle',x,-7.05,2.473,3.068,.14,2.741,'smoked',.006)
   box('Giclee',x,-7.136,2.476,2.956,.038,2.621,'paper')
   for j in range(14):
    c=rng.choice(['latte','terra','moss','sage','brass','navy'])
    box('Shapes',x+rng.uniform(-.886,.886),-7.162-j*.003,rng.uniform(1.75,3.22),rng.uniform(.113,.831),.002,rng.uniform(.11,1.009),c)
   box('Museum plinth',x,-10.455,.501,1.494,1.437,.994,'stone',.016)
   for j in range(4):
    cyl('Study',x+.117*sin(i+j),-10.431+.061*j,1.121+j*.242,.377-(j%2)*.157,.244,['moss','terra','ink','powder'][i],32,.315,.017)
   box('Label',x+.403,-11.029,1.011,.261,.148,.013,'cream',.005)
  if l==3:
   # Workshop peg boards, textile samples, stools, rolls and cutting mats.
   box('Pegboard',x,-7.115,2.242,3.921,.074,2.381,'oak')
   for j in range(9):
    u=x-1.581+j*.393
    for h in (1.632,2.651):
     q=rng.choice(['blue','cream','sand','navy','moss','ink','plum'])
     box('Samples',u,-7.176,h,.32,.048,.698,q,.005)
     box('Clip',u,-7.216,h+.296,.084,.08,.094,'steel')
   box('Craft table',x,-10.524,.824,2.517,1.327,.106,'birch',.012)
   for j in [-1,1]:
    for m in [-1,1]:
     box('Frame',x+j*1.129,-10.524+.521*m,.396,.088,.094,.792,'moss')
     cyl('Stool',x+.762*j,-10.524+1.131*m,.472,.214,.07,'oak')
     cyl('Stool',x+.762*j,-10.524+1.131*m,.224,.078,.448,'steel')
     box('Mat',x+.633*j,-10.524+.311*m,.881,.754,.499,.008,'moss')
     box('Card',x+.638*j,-10.524+.311*m,.891,.293,.188,.009,'cream',.001,.19)
    for n in range(3):
     cyl('Tube',x+j*.652+n*.14,-7.585,1.261,.067,.603,'dust')
  if l==4:
   for j in range(6):
    u=x-1.612+j*.635;t=rng.random()*.758+.458
    cyl('Base',u,-7.578,1.01,.189,.091,'coal')
    cyl('Socket',u,-7.578,1.01+t/2,.035,t,'brass')
    cyl('Shade',u,-7.578,1.066+t,.247,.307,'linen' if j%2 else luminous(),24,.144,.006)
   box('Woven rug',x,-10.653,.005,3.857,3.507,.009,'floor' if i%2 else 'wool',.003)
   box('Day bed',x,-9.771,.284,2.962,1.022,.498,'felt',.061)
   box('Day bed',x,-9.397,.735,2.964,.232,.716,'felt',.069)
   for j in (-1,0,1):box('Seat pad',x+.923*j,-9.81,.49,.913,.773,.25,'latte',.069)
   cyl('Coffee table',x,-11.317,.509,.552,.113,'oak',32,None,.009)
   cyl('Coffee table',x,-11.317,.229,.252,.458,'ink')
   pot(x+1.547,-11.213)
  if l==5:
   box('Hutch',x,-7.453,1.902,3.833,.662,1.759,'steel',.009)
   for j in range(4):
    u=x-1.56+j*1.02
    box('Cubby',u,-7.81,1.811,.926,.08,1.379,'ink')
    for k in range(4):
     box('Tray',u,-7.883,1.257+.311*k,.786,.169,.046,'sage')
     for m in range(2):cyl('Plate rim',u-.19+.371*m,-7.866,1.288+.312*k,.157,.038,'enamel')
   for j in [-1,1]:
    u=x+j*.962
    box('Table',u,-10.373,.759,1.411,1.863,.094,'oak',.016)
    for m in (-1,1):
     for n in (-1,1):
      box('Leg',u+.578*m,-10.373+.793*n,.379,.082,.079,.758,'iron')
      cx=u+.352*m;cy=-10.373+1.282*n
      box('Dining chair',cx,cy,.443,.487,.498,.071,'sage',.026)
      box('Seat back',cx,cy+.229*n,.677,.487,.056,.525,'oak',.022)
      for r in [-1,1]:box('Trestle',cx+.189*r,cy,.216,.033,.398,.432,'iron')
      if rng.random()<.63:
       box('Tray',cx,-10.373+.6*n,.822,.553,.398,.024,'moss',.006,rng.uniform(-.11,.11))
       cyl('Soup bowl',cx,-10.373+.6*n,.903,.078,.151,'cream',16,.146)
       cyl('Glaze',cx,-10.373+.6*n,.983,.143,.012,'smoked',16)
       cyl('Drink',cx+.184,-10.373+.671*n,.919,.047,.172,'paprika')
