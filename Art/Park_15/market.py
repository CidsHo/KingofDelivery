"""B1 pedestrian interchange. Produce each bay in local coordinates, keep service aisles and hardware."""
from pathlib import Path
TAG='Market'
R=Path(__file__).resolve().parent
for script in ['kit.py','design.py','common.py']:exec(compile((R/script).read_text(),script,'exec'))
Z=M
s.view_settings.exposure=-.12
group('01 Concourse')
# North neck through the real opening in the south wall of the metro.
for x in [-21.15,-16.29]:
 box(x,-1.158,Z+1.755,.115,2.181,3.51,wall)
 for y in [-.66,-1.76]:box(x,y,Z+1.731,.147,.052,3.41,brass)
block(-21.15,-2.31,-16.29,-.298,Z-.212,.212,slate)
block(-21.15,-2.126,-16.29,-.104,-2.72,.25,steel)
for y in [-.377,-1.849]:
 for x in [-21.022,-16.417]:box(x,y,Z+1.685,.209,.141,3.37,steel)
 box(-18.72,y,Z+3.34,4.81,.178,.149,zinc)
 box(-18.72,y,Z+3.222,4.42,.094,.034,warmlight)
fixedsign('via',-18.72,-.148,Z+2.894,0,1,4.756,.63,ink,.506)
fixedsign('metro',-18.72,-2.199,Z+2.902,0,-1,4.73,.64,ink,.511)
light(-18.72,-1.1,Z+3.155,4,.69,152)
floor=(-25.58,-51.87,11.71,-2.01)
islands(floor,[pit(stairs[1])],Z,.27,slate)
islands(floor,[pit(stairs[0])],Z+4.34,.194,ceilmat)
for x in [-25.55,11.68]:
 box(x,-26.94,Z+2.307,.219,49.93,4.614,wall)
 for y in range(-50,-2,2):box(x,y,Z+1.956,.258,.032,3.912,zinc)
for a,c,y in [(-25.58,-21.15,-2.081),(-16.29,11.71,-2.081),(-25.58,11.71,-51.78)]:
 box((a+c)/2,y,Z+2.17,c-a,.141,4.34,wall)
 box((a+c)/2,y,Z+.09,c-a,.21,.18,steel)
for x in [-20.915,-16.498,-6.931,.542]:
 box(x,-23.13,Z+.001, .164,38.01,.002,deep)
 box(x+.123,-23.13,Z+.001,.025,38.01,.002,cham)
for y in [-4.2,-14.01,-23.94,-38.438,-41.49]:
 for o,k in [(-.11,deep),(0,brass),(.11,deep)]:box(-6.95,y+o,Z+.001,36.45,.024,.002,k)
for yy in [-4.724,-16,-24,-37.848,-40.11]:
 scars(-18.72,yy,Z,39,1.71)
# wayfinding spine and drainage grate
for j in range(6):
 box(-18.78+.047*j,-2.949,Z+.004,.021,4.976,.008,brass)
for n in range(17):
 y=-4.426-n*2.14
 for x in [-21.043,-16.373]:
  box(x,y,Z+.004,.164,2.111,.008,zinc)
  for j in range(31):box(x,y+j*.067-.99,Z+.0089,.108,.027,.0018,black)
flush('Stone charcoal bands and brass')
for x in [-18.72,-3.42]:
 for i in range(27):
  xx=x+(i-13)*.144
  for c,d in [(-41.5,-2.91)]:
   box(xx,(c+d)/2,Z+4.033,.074,d-c,.215,oak if i%5 else blackwood)
 for dx in [-1.97,1.97]:
  box(x+dx,-22.211,Z+4.009,.18,38.644,.272,steel)
  box(x+dx,-22.211,Z+3.861,.092,38.644,.038,warmlight)
 for j in range(17):
  yy=-4-j*2.18
  box(x,yy,Z+3.916,3.78,.041,.038,steel)
  for i in [-1,1]:
   xx=x+i*.975
   post(xx,yy,Z+3.73,.203,.104,steel,18)
   post(xx,yy,Z+3.715,.022,.081,glo,18)
 for j in range(8):
  y=-5.26-j*4.785
  light(x,y,Z+3.672,3.47,3.557,218,(1,.87,.71))
for x in [-24,-14,-10,2.5,6.5,10]:
 for y in [-40.096,-48.407,-23.947,-4.421]:
  if y< -42 and x==-14 or x>0 and y>-7 and x<9:continue
  box(x,y,Z+4.019,3.62,.17,.121,steel)
  box(x,y,Z+3.95,3.533,.112,.021,glo)
  light(x,y,Z+3.86,2.92,1.97,213)
for x,y in [(-6.512,-12.15),(-6.512,-19.718),(-6.512,-28.3),(-6.512,-36.167),(-15.75,-15.61),(-15.72,-38.42),(.6,-26.41),(.6,-36.93)]:
 for h0,h1,r,m in [(0,.264,.443,steel),(.264,2.72,.42,cream),(2.72,2.804,.424,cham),(2.804,3.92,.43,wall),(3.92,4.156,.49,oak)]:post(x,y,Z+h0,h1-h0,r,m,40)
 for i in range(5):post(x,y,Z+.62+.42*i,.008,.423,brass,40)
for x,y,w,key in [(-18.72,-5.07,3.185,'office'),(-18.72,-21.16,3.08,'mall'),(-3.59,-9.251,3,'car'),(-3.63,-38.603,3,'staff')]:
 overhead(key,x,y,Z+3.157,0,1,w,.463)
 fixedsign('metro',x,y-.079,Z+3.157,0,-1,w,.688,ink,.471)
# Reusable inset MEP fixtures
for x,y in [(-9.784,-23.631),(-14,-4.173),(-18.684,-37)]:
 for j in range(15):box(x-.643+j*.081,y,Z+4.11,.042,.669,.064,ink)
 for dx in [-.73,.73]:post(x+dx,y,Z+4.031,.093,.079,pearl)
flush('Lighting fins grilles')
group('02 Vertical interchange')
for x,y,key in [(-13.46,-20,'office'),(2.036,-21.312,'car')]:
 elevator(x,y,Z,key,'b1');elevator(x+2.82,y,Z,key,'b1',True)
 box(x+1.409,y+1.433,Z+3.71,5.649,2.99,.986,wall)
 box(x+1.409,y+2.959,Z+1.64,5.652,.179,3.29,blackwood)
 for j in range(54):box(x-1.366+j*.104,y+3.062,Z+1.713,.058,.046,3.426,oak)
 for xx in [x-1.467,x+4.271]:box(xx,y+1.35,Z+1.69,.157,3.357,3.388,blackwood)
 light(x+1.38,y-.895,Z+3.95,3.1,1.5,165)
firebox(-15.03,-18.32,Z,-1)
for x,y in [(-18.73,-18.85),(-8.475,-23.17),(-3.986,-8.131)]:paint(x,y,Z+.004,-pi/2 if y>-21 else pi,.64,brass)
flush('Car and jambs',.005)
flight(stairs[0])
# Shop fittings
hues=[mat('Stock '+str(i),h,.395,.06,35) for i,h in enumerate(['d6b082','708477','996651','c7944d','b05a4d','dedcbd','556d82','72383c','cca371','847c70','42615d','e5dac3'])]
leafs=[mat('Leaf '+str(i),c,.58,0,9) for i,c in enumerate(['4a6e38','789349','354f3d','839943'])]
bread=mat('Sourdough','c78b41',.636,.01,18);crust=mat('Crust','9c5a2e',.64,0,27)
def make_unit(index,rec):
 key,x,d,y,w,depth,color=rec
 group('Bay '+str(index)+' '+key)
 theme=palette[color];half=w*.5
 def B(u,v,z,a,c,h,m,rot=0):
  box(x+d*u,y+d*v,Z+z,a,c,h,m,rot)
 def T(u,v,z,h,r,m,n=12,r2=None):
  a=x+d*u;c=y+d*v;tube((a,c,Z+z),(a,c,Z+z+h),r,m,n,r2)
 def A(u,v,z):return (x+d*u,y+d*v,Z+z)
 def L(u,v,z,l,q,h,r,m):tube(A(u,v,z),A(l,q,h),r,m,8)
 B(depth*.5,0,.003,depth-.05,w,.006,basalt if key in ('fix','market','bloom') else slate)
 for v in [-half,half]:
  B(depth*.5,v,1.957,depth,.11,3.914,wall if key!='fix' else pore)
  B(depth*.5,v-d*.0,.113,depth,.145,.219,steel)
 # Two deep units also open onto a rear service route.
 if key in ['book','coffee','market','food']:
  for j in [-1,1]:B(depth,j*(half+.898)/2,1.89,.104,half-.898,3.78,theme)
  B(depth,0,3.062,.147,1.823,1.484,theme)
  fixedsign('staff',x+d*(depth+.085),y,Z+2.68,d,0,1.831,.459,ink,.258)
  B(depth-.702,-.844,1.163,1.42,.059,2.326,blackwood)
  B(depth-.942,-.786,1.021,.239,.038,.027,brass)
 else:B(depth,0,1.897,.147,w,3.794,theme)
 B(depth/2,0,3.708,depth,w,.148,ink if key in ['coffee','book','fix'] else wall)
 B(0,0,3.338,.373,w,.847,theme)
 B(-.22,0,2.949,.092,w,.051,warmlight)
 B(-.198,0,3.741,.073,w,.053,brass)
 pair(key,x-d*.198,y,Z+3.348,(-d,0),.756)
 for v in [-1,1]:
  t=(half+1.112)*.5
  B(0,t*v,1.458,.029,half-1.112,2.91,smoke)
  B(0,t*v,.184,.165,half-1.112,.358,theme)
  B(0,t*v,1.025,.046,half-1.112,.067,brass)
  B(.081,v*1.117,1.456,.16,.118,2.91,zinc)
  B(.787,v*1.134,1.342,1.32,.04,2.685,smoke)
  for u in [.17,1.396]:B(u,v*1.134,1.342,.036,.052,2.664,brass)
  for u in [.803,.891]:B(u,v*1.079,1.145,.031,.039,.518,zinc)
  for h in [.291,2.238]:B(.161,v*1.134,h,.131,.139,.194,steel)
  for i in range(5):B(.01,v*(half-.034-i*.076),1.493,.26,.043,2.986,oak if key in ['tea','coffee','bread'] else theme)
 # Recessed roller blind, exposed track, mat with narrow welts.
 B(.109,0,2.758,.336,2.322,.29,zinc)
 for i in range(5):B(-.073,0,2.667+i*.047,.04,2.291,.012,steel)
 B(.715,0,.009,1.331,1.956,.005,char)
 for i in range(22):B(.136+i*.053,0,.012,.012,1.903,.001,steel)
 for j in [-1,1]:
  u=1.032
  for k in range(3):
   v=j*(1.281+k*.913)
   T(u,v,2.906,.73,.012,steel)
   T(u,v,2.754,.197,.144 if key!='fix' else .075,brass if key!='fix' else steel,16,.057)
   T(u,v,2.736,.027,.133 if key!='fix' else .067,warmlight)
 for u in ([1.89] if depth<5 else [1.94,5.694]):
  light(*A(u,0,3.45),2.75,w*.66,228,(.79,.91,1) if key in ('market','fix') else (1,.765,.529))
 flush('Unit '+key+' frame',.008)
 # A pick-up till with card terminal, paper slips, receipt roll, handset and cable.
 v=half-1.22
 B(1.823,v,.512,1.245,1.767,1.001,theme)
 B(1.823,v,1.04,1.333,1.834,.082,cream)
 for t in range(19):B(1.192,v-.776+t*.086,.531,.03,.045,.824,blackwood if index%2 else oak)
 B(1.798,v,1.103,.321,.412,.039,steel)
 B(1.898,v,1.243,.056,.107,.32,zinc)
 B(1.855,v,1.407,.066,.46,.34,ink)
 B(1.816,v,1.407,.017,.419,.269,teal)
 for j in range(4):B(1.798,v-.021,1.482-j*.042,.011,.229-j*.035,.011,glo)
 B(1.746,v-.467,1.151,.212,.242,.145,ink)
 B(1.743,v-.467,1.228,.163,.184,.012,paper)
 B(1.896,v-.464,1.202,.137,.143,.023,ivory,-.18)
 for i in range(4):L(1.91+i*.071,v+.041,1.247-i*.042,1.98+i*.071,v+.041,1.205-i*.042,.011,black)
 if key in ['bread','coffee','tea','food']:
  for j in range(2):
   u=1.49+j*.389
   B(u,v+.555,1.271,.304,.206,.381,paper,.041*j)
   for side in [-1,1]:
    L(u-.076,v+.547+side*.08,1.455,u+.076,v+.547+side*.08,1.516,.009,ivory)
    L(u+.076,v+.547+side*.08,1.516,u+.085,v+.547+side*.08,1.45,.009,ivory)
   B(u-.154,v+.55,1.341,.004,.098,.146,ivory)
  fixedsign('pickup',x+d*1.19,y+d*v,Z+.719,-d,0,1.14,.43,ink,.246)
 flush('Unit '+key+' counter',.006)
 # Back bar and product assortment
 def shelf(u,v,len0,count,kind):
  for t in [-1,1]:B(u,v+t*len0/2,1.179,.574,.054,2.328,blackwood if kind=='book' else steel)
  B(u+.264,v,1.17,.035,len0,2.327,theme)
  for j in range(count):
   z=.22+j*1.907/count
   B(u,v,z,.615,len0,.045,oak if kind!='fix' else zinc)
   B(u-.301,v,z,.027,len0,.054,brass)
   if j>0:B(u-.233,v,z-.035,.03,len0,.018,warmlight)
   amount=int(len0/(.078 if kind=='book' else .176))
   for i in range(amount):
    q=v+(i+.5-amount/2)*len0/amount
    if rng.random()<(.15 if kind!='book' else .066):continue
    ma=rng.choice(hues)
    if kind=='book':
     h=U(.208,.321);l=U(.203,.308);c=U(.041,.076)
     B(u-.109,q,z+.022+h/2,l,c,h,ma);B(u-.111-l/2,q,z+h-.029,.003,c*.63,.016,tape)
    elif kind in ['tea','coffee','market','food']:
     if j%2==1:
      T(u-.102,q,z+.023,.213,.057,ma)
      T(u-.102,q,z+.23,.06,.057,ma,10,.029)
      T(u-.102,q,z+.286,.031,.029,rng.choice(hues))
      T(u-.102,q,z+.071,.115,.058,ivory,10)
     else:
      B(u-.121,q,z+.159,.176,.147,.267,ma)
      B(u-.212,q,z+.179,.009,.102,.086,cream)
    else:
     B(u-.095,q,z+.132,.241,.141,.218,ma)
     B(u-.218,q,z+.157,.012,.092,.032,ivory)
    if i%3==0:B(u-.32,q,z,.009,.087,.049,ivory)
 if depth>5:
  for sign in [-1,1]:shelf(depth-.49,sign*(half+1.29)*.5,half-1.59,5,key)
  for j in range(3):crate(*A(depth-1.559-j*.529,-half+.497,.014))
 elif key!='bloom':shelf(depth-.441,0,w-.62,5 if key!='fix' else 4,key)
 flush('Unit '+key+' inventory')
 if key=='bloom':
  for j in range(12):
   u=1.04+(j%3)*.82;v=-half+.614+(j//3)*.697
   h=.412+.249*(j%3)
   T(u,v,.009,h,.173,blackwood,16,.269)
   T(u,v,h,.025,.263,deep)
   for q in range(18):
    r=U(-.287,.287);t=U(-.285,.285);k=U(.266,.759)
    L(u,v,h,u+r,v+t,h+k,.009,leafs[q%4])
    for m in [1,-1]:
     pts=[A(u+r*.48,v+t*.48,h+k*.48),A(u+r*.72+.086*m,v+t*.63-.042,h+k*.77),A(u+r*.85+.163*m,v+t,h+k*.886),A(u+r*.72+.068*m,v+t*.63+.059,h+k*.72)]
     geom(pts,[(0,1,2,3)],leafs[(j+q)%4])
    T(u+r,v+t,h+k,.074,.023,[ivory,hues[4],hues[8],hues[7]][j%4],6,.072)
  # Fit out the entire back wall. Work surface, discarded trimmings, bands, individual rolls of paper.
  state=rng.getstate()
  B(3.437,1.389,.477,.785,4.327,.941,deep)
  B(3.408,1.389,.964,.861,4.404,.068,oak)
  for j in range(8):
   v0=-.511+j*.546
   for h0 in [.311,.714]:
    B(3.036,v0,h0,.067,.521,.39,theme if j%3 else oak)
    L(2.995,v0-.101,h0+.13,2.995,v0+.101,h0+.13,.015,brass)
  B(3.783,1.162,1.859,.067,4.78,1.751,blackwood)
  for j in range(51):B(3.744,-1.176+j*.093,1.856,.058,.046,1.764,oak)
  for h0 in [1.825,2.579]:
   B(3.552,1.179,h0,.436,4.861,.063,theme)
   B(3.386,1.179,h0-.034,.066,4.795,.016,warmlight)
  for j in range(23):
   v0=-.973+j*.201
   if j in [2,3,10,15,18]:continue
   if j%4==0:
    for k in range(5):T(3.512,v0,1.858+k*.061,.061,.085,hues[(k+j)%10],18)
   else:
    h0=U(.209,.531)
    T(3.511,v0,1.858,h0,.072,hues[(j//3)%10],20)
    T(3.511,v0,1.858+h0,.004,.043,ink,16)
    T(3.511,v0,1.968,.054,.073,ivory,18)
  for j in range(7):
   v0=1.966+j*.17;h0=U(.38,.62)
   T(3.486,v0,1,h0,.076,paper if j>3 else ivory,16)
   T(3.486,v0,1+h0,.002,.046,deep,16)
  for j in range(9):B(3.33,.76,1.009+j*.003,.5,.617,.003,paper if j>5 else leafs[2],U(-.29,.26))
  for j in range(32):
   v0=U(-.294,.077);off=U(-.241,.241)
   L(3.581,v0-.216,1.021,3.303+off,v0+.354,1.08,.006,leafs[j%4])
   T(3.303+off,v0+.354,1.081,.037,.025,hues[j%9],7,.056)
  for j in range(6):
   v0=-3.273+.445*j
   h0=U(.248,.827)
   T(3.451,v0,.011,h0,.159,zinc,16,.196)
   for k in range(12):
    dx=U(-.163,.163);dv=U(-.204,.204);dh=U(.28,.574)
    L(3.451,v0,h0,3.451+dx,v0+dv,h0+dh,.007,leafs[0])
    T(3.451+dx,v0+dv,h0+dh,.057,.031,hues[(j*2+1)%11],6,.068)
  # Hanging planters with tapering ivy.
  for j in range(5):
   u0=1.108+.491*j;v0=-3.409+.341*(j%2);h0=2.008+.314*(j%3)
   T(u0,v0,h0,.302,.122,cream,18,.207)
   for k in range(3):
    a=2*pi*k/3
    L(u0+.187*cos(a),v0+.187*sin(a),h0+.251,u0,v0,3.635,.009,brass)
   for k in range(13):
    a=2*pi*k/13
    prev=(u0,v0,h0+.268)
    for m in range(rng.randint(4,11)):
     cur=(u0+cos(a)*(.246+.009*m),v0+sin(a)*(.246+.009*m),h0+.422-m*.074)
     L(*prev,*cur,.004,leafs[0]);prev=cur
     u1,v1,h1=cur
     geom([A(*cur),A(u1-.058,v1-.029,h1-.021),A(u1+.029,v1-.083,h1-.136),A(u1+.062,v1-.027,h1-.038),A(u1+.003,v1-.069,h1-.059)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],rng.choice(leafs))
  for j in range(51):B(U(2.37,2.911),U(-1.66,.521),.009,.093,.015,.002,leafs[j%4],U(-3,3))
  light(*A(2.751,.402,2.779),1,3.064,114,(1,.81,.626))
  rng.setstate(state)
 elif key=='bread':
  B(1.667,-2.397,.342,1.28,2.449,.683,blackwood)
  for i in range(3):
   z=.731+i*.304
   B(1.65,-2.41,z,1.202,2.39,.032,brass)
   for j in range(7):
    for k in range(3):
     u=1.28+k*.341;v=-3.36+j*.319
     T(u,v,z+.017,.067,.123,bread,10,.111)
     T(u,v,z+.078,.053,.111,crust if j%2 else bread,10,.062)
     for m in [-1,0,1]:B(u+m*.035,v,z+.131,.016,.082,.005,paper,-.39)
  B(1.031,-2.41,1.182,.03,2.396,1.015,smoke)
  B(1.657,-2.41,1.692,1.246,2.396,.027,smoke)
 elif key=='fix':
  B(2.079,-2.386,.921,1.815,1.072,.094,oak)
  for q in [-1,1]:
   B(2.079+q*.67,-2.386,.445,.08,1.002,.896,steel)
   T(2.037+q*.63,-2.401,.996,.198,.191,black)
  for j in range(10):B(1.482+j*.135,-2.079,1.009,.054,.222,.068,rng.choice(hues),U(-.27,.27))
  for j in range(24):L(1.228+j*.06,-3.49,2.411,1.228+j*.06,-3.49,1.452+U(-.29,.37),.014,copper if j%4 else zinc)
 elif key in ['tea','coffee']:
  B(1.994,-2.269,.54,1.281,2.426,1.066,blackwood)
  B(1.994,-2.269,1.085,1.35,2.472,.043,brass)
  B(2.003,-2.735,1.425,.68,1.182,.652,steel)
  for j in range(3):
   T(1.954,-3.149+j*.387,1.734,.351,.121,smoke,16,.162)
   T(1.954,-3.149+j*.387,1.733,.24,.115,blackwood)
   for k in range(9):T(1.624,-1.392-j*.18,1.114+k*.036,.087,.046,ivory,14,.063)
  for j in range(6):B(1.651,-2.991+j*.114,1.451,.041,.066,.113,brass)
 elif key=='book':
  for i in range(3):
   v=-3.46+i*.47
   B(3.84,v,.414+i*.137,3.733,.528,.853+i*.273,oak)
   for k in range(7):
    for j in range(5):B(2.46+k*.452,v,.866+i*.274+.045*j,.303,.239,.04,rng.choice(hues),U(-.14,.14))
 elif key=='food':
  for i in range(3):
   for j in [-1,1]:
    u=2.69+1.811*i;v=j*2.63
    T(u,v,.011,.718,.056,zinc);T(u,v,.717,.057,.503,oak,24)
    for k in [-1,1]:
     T(u,v+.762*k,.014,.409,.077,steel);T(u,v+.762*k,.419,.058,.227,theme,16)
     T(u,v+.22*k,.776,.108,.08,ivory,16,.139)
     for q in [-1,1]:L(u+.12,v+.21*k+q*.017,.892,u-.146,v+.21*k+q*.017,.89,.004,blackwood)
 elif key=='market':
  for j in [-1,1]:shelf(4.57,j*2.231,2.36,5,key)
  for j in range(5):B(2.131+j*.119,-2.617,.54,.078,.649,1.064,theme)
 flush('Unit '+key+' signature')
 scars(x+d*.41,y,Z+.011,26,.489)
 flush('Unit '+key+' wear')
for i,t in enumerate(units):make_unit(i+1,t)
group('03 Dispatch and staff')
for x in [-22.29,6.38]:
 for offset in [-1,1]:
  y=-40.15+offset*.909
  for q in range(9):box(x,y+q*.048,Z+.441,4.93,.046,.068,oak)
  for a in [-1,0,1]:box(x+a*1.921,y+.18,Z+.225,.09,.472,.45,steel)
 for u in [-1,1]:
  xx=x+u*2.176;post(xx,-39.968,Z,.582,.35,deep,20)
  for i in range(19):
   dx=U(-.463,.463);dy=U(-.47,.47);h=U(.2,1.042)
   geom([(xx,-39.968,Z+.58),(xx+dx*.6+.101,-39.968+dy*.7,Z+.58+h*.6),(xx+dx,-39.968+dy,Z+.58+h),(xx+dx*.4-.063,-39.968+dy*.7,Z+.56+h*.72)],[(0,1,2,3)],leafs[i%4])
for x in [-23,-21,-19,-17,-15,-13,-11,-9,-7,-5,-3]:
 for i in range(4):
  for j in range(5):
   xx=x+(i-1.5)*.451;zz=Z+.298+j*.391
   box(xx,-51.263,zz,.441,.754,.381,green if (i+j)%7 else steel)
   box(xx,-50.861,zz,.424,.042,.362,palette['pine'] if j!=3 else teal)
   box(xx+.147,-50.831,zz,.049,.011,.061,zinc)
   box(xx-.127,-50.832,zz+.122,.098,.006,.036,tape)
 box(x,-51.236,Z+2.038,1.894,.819,.124,oak)
for x in [-20,-7]:
 fixedsign('rider',x,-51.436,Z+2.924,0,1,4.6,.788,ink,.436)
 light(x,-49.85,Z+3.558,3.896,.82,204)
for a,c in [(-25.45,-11.95),(-9.846,.19),(2.617,11.55)]:
 box((a+c)/2,-42.061,Z+1.97,c-a,.113,3.94,pore)
 box((a+c)/2,-42.061,Z+1.107,c-a,.171,.265,palette['blue'])
 box((a+c)/2,-42.061,Z+.198,c-a,.187,.328,steel)
for x,key in [(-10.89,'stairs'),(1.39,'staff')]:
 fixedsign(key,x,-41.948,Z+2.88,0,1,2.866,.551,green,.368)
 box(x,-42.059,Z+3.28,2.46,.109,1.778,wall)
 for side in [-1,1]:
  box(x+side*1.021,-42.083,Z+1.254,.099,.292,2.49,zinc)
  box(x+side*1.01,-42.62,Z+1.208,.078,1.041,2.416,palette['blue'])
  box(x+side*.939,-42.588,Z+1.052,.075,.941,.052,zinc)
for x in [-24.388,-22.59,-20.78,4.903,7.142,9.43]:
 for z in [.181,1.026,1.831,2.667]:
  box(x,-47.533,Z+z,1.77,.979,.064,steel)
  for i in range(3):
   if rng.random()>.18:crate(x+(i-1)*.51,-47.533,Z+z+.04,.483,.75,U(.253,.644))
 for i in [-1,1]:
  for j in [-1,1]:box(x+.863*i,-47.533+.447*j,Z+1.357,.054,.054,2.687,zinc)
firebox(-25.317,-43.193,Z)
for y in [-49.242,-48.915,-48.615,-45.226,-44.859]:
 tube((-25.33,y,Z+3.562),(11.462,y,Z+3.562),.081,copper if y< -48 else zinc)
 for x in range(-25,12,3):box(x,y,Z+3.84,.044,.052,.619,steel)
for y in [-44.2,-46.417,-48.84]:
 line(-18.4 if y< -47 else -12.959,y,-11.9,y,Z+.006,.054,safety)
for x in [-10.7,-8.3,1.46]:
 for i in range(7):box(x,-43.19-i*.99,Z+.003,.096,.568,.006,tape)
paint(-11.335,-45.714,Z+.003,pi,1,tape)
for i in range(4):
 x=4.613+i*1.111;y=-49.75
 box(x,y,Z+.227,.787,1.271,.098,blue if 'blue' in globals() else green)
 for j in [-1,1]:
  for q in [-1,1]:tube((x+j*.31-.036,y+.447*q,Z+.09),(x+j*.31+.036,y+.447*q,Z+.09),.09,black,14)
  post(x+j*.328,y+.564,Z+.251,.877,.026,zinc)
 tube((x-.32,y+.564,Z+1.127),(x+.32,y+.564,Z+1.127),.027,zinc)
 if i%2:crate(x,y,Z+.279)
flush('Lockers receiving racks exit and staff carts')
for x,y in [(-22.83,-4.049),(-17.91,-15.015),(-4.44,-17.42),(-2.58,-34.78),(-7.761,-43.496),(7.3,-43.64)]:scars(x,y,Z+.001,53,1.487)
flush('Service cart scuffs')
exec(compile((R/'dressing.py').read_text(),'dressing','exec'))
cameras([
 ('Arcade',(-18.614,-3.21,Z+1.53),(-19.395,-12.153,Z+1.71),20,.036),
 ('Counter',(-19.749,-11.274,Z+1.53),(-22.35,-9.083,Z+1.43),20.4,.066),
 ('Flowers',(-17.635,-15.28,Z+1.53),(-21.65,-17.471,Z+1.463),22,.044),
 ('Books',(-18.716,-28.086,Z+1.53),(-14.076,-31.138,Z+1.681),21,.026),
 ('Back',(-4.79,-34.122,Z+1.53),(-6.385,-25.768,Z+1.435),20,.09),
 ('Lift',(-17.81,-23.857,Z+1.53),(-11.927,-19.792,Z+1.734),22,.037),
 ('Receiving',(-11.208,-44.72,Z+1.53),(-17.88,-49.92,Z+1.505),20,.063),
 ('North',(-18.82,-12.641,Z+1.53),(-18.15,-2.106,Z+1.733),20,.082),
 ('Lobby',(-4.324,-7.818,Z+1.53),(.332,-5.915,Z+1.483),19,.062)])
save()
