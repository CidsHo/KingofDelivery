"""Electronics and repair. White product islands, soldering bays, anti-static work bench."""
group('10 Consumer devices')
blue=mat('Anodized cyan','12768b',.28,.35)
pcb=mat('Soldermask','287061',.28,.22,71)
foam=mat('ESD sheet','364759',.84,0,137)
purple=mat('Ultra violet','725cbd',.39,emit=.174)
def screen(k,w,h):
 p=Batch();p.cub(0,0,h/2,w,.034,h,char)
 b=[blue,book[8],purple][k%3]
 p.decal(0,-.0176,h*.5,w-.017,h-.017,b)
 p.disc(w*.181,-.018,h*.599,min(w,h)*.298,[oled,book[10],book[7]][k%3])
 for i in range(6):
  p.flat(-.0188-.00045*i,[(-.462*w,.082*h),(.47*w,.082*h),(.47*w,h*(.36-.038*i)),(-.24*w,h*(.57-.056*i)),(-.462*w,h*(.437-.055*i))],[foam,purple,char,blue,book[7],foam][(i+k)%6])
 for j in range(5):p.decal((j-2)*.087*w,-.022,.111*h,w*.052,h*.045,[milk,book[3],oled,book[6],book[10]][j])
 return p.end('Demo screen '+str(k))
mon=[screen(k,.761,.444) for k in range(3)]
lap=[screen(k,.335,.217) for k in range(3)]
phone=[screen(k,.089,.176) for k in range(3)]
def notebook(x,y,z,k):
 box('Unibody',x,y,z+.009,.348,.247,.018,silver,.006)
 b=Batch();b.cub(0,.027,.003,.317,.127,.006,char)
 b.cub(0,-.072,.002,.136,.062,.004,book[7])
 for i in range(5):b.cub(0,-.021+i*.024,.008,.306,.019,.005,dark)
 put('Keyboard',b.end('Keyboard'),x,y,z+.018)
 put('Laptop display',lap[k%3],x,y+.113,z+.019).rotation_euler.x=-.219
def monitor(x,y,z,k):
 box('Stand',x,y,z+.014,.295,.198,.028,silver,.004)
 box('Arm',x,y,z+.169,.079,.041,.312,bronze,.002)
 put('Demo display',mon[k%3],x,y-.063,z+.121)
 arc('Input cable',[(x+.047,y-.056,z+.294),(x+.092,y+.061,z+.242),(x+.06,y+.082,z+.026),(x-.184,y+.099,z+.004)],.004,char)
def handset(x,y,z,k):
 put('Demo handset',phone[k%3],x,y,z+.019).rotation_euler.x=-.41
 box('Holder',x,y+.064,z+.041,.083,.054,.082,light,.004)
 box('Tether',x,y+.021,z+.01,.117,.167,.02,light,.003)
 arc('Security lead',[(x,y+.104,z+.043),(x+.068,y+.137,z+.013),(x+.039,y+.162,z+.013),(x,y+.205,z+.014)],.0026,dark)
for j,x in enumerate([1.688,6.312]):
 box('Showcase',x,.808,.472,1.774,.735,.944,pine,.018)
 box('Crown',x,.808,.973,1.836,.751,.058,light,.009)
 monitor(x,.826,1.002,j)
 for i in [-1,1]:notebook(x+i*.651,.764,1.002,i+j)
 x=2+j*4
 box('Dark toe',x,3.446,.128,1.087,1.88,.256,char,.009)
 box('Dock',x,3.446,.554,1.171,1.989,.837,pine,.03)
 box('Lower ribbon',x,3.446,.904,1.183,1.995,.038,oled,.007)
 box('Cast tabletop',x,3.446,.995,1.368,2.17,.09,light,.029)
 for i in range(3):
  handset(x+(i-1)*.312,2.583,1.04,j+i)
  notebook(x+(.352 if j==1 else -.352),3.014+i*.512,1.04,i+j)
  if i!=1:handset(x+(.296 if j==0 else -.296),2.983+i*.512,1.04,j+i)
 monitor(x,4.265,1.04,j+1)
 box('Retractor',x,3.549,1.052,.052,1.651,.025,bronze,.003)
 for k in range(13):
  box('Finger wear',x+U(-.538,.56),2.433+U(-.034,.034),1.04028,.019,.048,.0005,patina,.0001,U(-.81,.67))
group('11 Accessories')
for side in [-1,1]:
 x=4+side*3.792
 box('Merchandise wall',x,3.414,1.611,.175,4.542,3.173,pine,.01)
 for j in range(4):
  y=1.731+j*1.117
  box('Shelving',x-side*.127,y,1.598,.142,1.088,2.629,plaster,.019)
  for k in range(5):
   z=.459+.451*k
   box('Shelf',x-side*.294,y,z,.309,1.061,.033,silver,.005)
   if k in [2,4]:box('Accent',x-side*.421,y,z-.02,.051,1.022,.013,warm)
   # Four retail packs with a folded euro slot and an illustrated product silhouette.
   batch=Batch()
   for i in range(4):
    t=(i-1.5)*.239;r=choice([milk,book[7],book[8],blue,dark]);h=choice([.231,.264,.305])
    batch.cub(t,0,h/2,.198,.076,h,r)
    batch.cub(t,0,h+.024,.091,.006,.049,r)
    batch.cub(t,-.005,h+.031,.041,.004,.008,char)
    batch.cub(t,-.039,h*.566,.109,.004,.115,book[(i+3*k+j)%12])
    batch.disc(t,-.042,h*.58,.037,bronze if k%2 else ink)
    batch.decal(t,-.042,.03,.093,.014,light if r!=milk else pine)
   put('Retail packs',batch.end('Accessory group'),x-side*.317,y,z+.0165,angle=-side*pi/2)
group('12 Repair')
for side in [-1,1]:
 x=4+side*2.914
 box('Rolling cabinet',x,7.144,.422,1.582,.773,.844,foam,.004)
 box('Bench',x,7.111,.873,1.641,.829,.058,maple,.005)
 box('ESD pad',x,7.024,.905,1.235,.605,.006,blue)
 box('Tool wall',x,7.592,1.93,.0+1.739,.12,1.891,foam,.006)
 for i in range(7):
  y=7.455;a=x+(i-3)*.18
  rod('Hook',(a,7.557,1.992),(a,7.42,1.992),.012,silver)
  tube('Grip',a,y,1.886,.035,.192,choice([book[3],book[10],blue,light]),.029,.002)
  tube('Driver bit',a,y,1.696,.01,.22,silver,k=10)
  box('Bin',a,7.429,1.283,.156,.139,.157,pine,.004)
  box('Label',a,7.357,1.288,.084,.006,.042,milk)
 for i in range(3):
  box('Parts drawer',x,6.741,.221+.224*i,1.508,.049,.213,silver,.005)
  box('Wide pull',x,6.71,.231+.224*i,.458,.022,.027,char,.003)
 for j in range(2):
  u=x+.22*(j-1)
  box('Control board',u,7.027,.914,.194,.289,.011,pcb)
  for i in range(3):box('Chipset',u,6.944+.086*i,.926,.09,.055,.015,ink)
 # Articulated inspection light.
 for a,v in [((x+.64,7.369,.902),(x+.57,7.095,1.556)),((x+.57,7.095,1.556),(x+.119,6.925,1.415))]:
  rod('Arm',a,v,.019,silver)
  rod('Joint',(v[0],v[1]-.024,v[2]),(v[0],v[1]+.024,v[2]),.037,char)
 tube('Inspection lamp',x+.119,6.925,1.374,.084,.086,pine,.063,.004)
 tube('Lens',x+.119,6.925,1.33,.071,.007,bulb)
 tube('Seat base',x,6.162,.026,.326,.052,bronze,.284,.003)
 tube('Adjustment',x,6.162,.282,.046,.481,silver)
 tube('Stool',x,6.162,.531,.294,.103,dark,.294,.021,28)
for i in range(5):
 box('Awaiting collection',4.509+i*.17,7.253,1.069,.149,.296,.334,[kraft,light,book[8]][i%3],.005)
 box('Ticket',4.509+i*.17,7.103,1.094,.104,.006,.039,milk)
