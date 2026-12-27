# The blind end panel and bench now terminate the south cross aisle.
sect('01 | Commons','Core')
stop=('Wayfinding end wall','Lower boards','End cap','Wall wash','Return bench','Bench bracket','P06 End wash','P06 label floor.')
for o in list(s.objects):
 if o.location.y<-35.99 and o.name in b.data.collections['02 | Fixed east passage'].objects:
  if o.dimensions.z>2.7:o.location.y-=5.50
 if o.name.startswith(stop) and -36.21<o.location.y<-35.51:o.location.y-=5.50
# Round the structural plinth and actual curtain wall. Preserve the 1206 window and east end.
for o in list(b.data.collections['00 | A fixed plate'].objects):b.data.objects.remove(o,do_unlink=True)
rim=[]
for x,y,base in [(3.45,-8.55,0),(-27.45,-8.55,90),(-27.45,-39.45,180),(3.45,-39.45,270)]:
 for step in range(9):
  a=rad(base+step*11.25);rim.append((x+2.55*cos(a),y+2.55*sin(a)))
def clip(v):
 for i,p in enumerate(rim):
  u=rim[(i+1)%len(rim)]
  dist=lambda q:(u[0]-p[0])*(q[1]-p[1])-(u[1]-p[1])*(q[0]-p[0])
  h=[]
  for j,s0 in enumerate(v):
   s1=v[(j+1)%len(v)];d0,d1=dist(s0),dist(s1)
   if d0>=0:h.append(s0)
   if d0*d1<0:h.append(tuple((s0[t]*d1-s1[t]*d0)/(d1-d0) for t in [0,1]))
  v=h
 return v
def plate(key,x1,y1,x2,y2,z,h,mat):
 poly=clip([(x1,y1),(x2,y1),(x2,y2),(x1,y2)])
 if len(poly)<3:return
 n=len(poly);geo(key,[(x,y,t) for t in (z,z+h) for x,y in poly],[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)],mat)
# Core slab interrupted at stairwells and elevator shafts.
for y1,y2,voids in [(-42,-40.1,[]),(-40.1,-36.1,[(-19,-13)]),(-36.1,-20,[]),(-20,-16,[(-21,-9)]),(-16,-6,[])]:
 a=-30
 for lo,hi in voids+[(6,6)]:
  plate('Floor slab',a,y1,lo,y2,-.231,.231,'limestone');a=hi
for i,p in enumerate(rim):
 q=rim[(i+1)%len(rim)];u,v=q[0]-p[0],q[1]-p[1]
 d=math.hypot(u,v);a=math.atan2(v,u);n=math.ceil(d/1.98)
 ranges=[(0,d)]
 if abs(p[0]-6)<.01 and abs(q[0]-6)<.01:ranges=[(0,-30-p[1]),(-22-p[1],d)]
 for lo,hi in ranges:
  n=math.ceil((hi-lo)/1.96);span=(hi-lo)/n
  for j in range(n):
   c=lo+(j+.5)*span
   def rail(t,deep,z,w,depth,h,mat):
    box('Curtain wall',p[0]+t*cos(a)-deep*sin(a),p[1]+t*sin(a)+deep*cos(a),z,w,depth,h,mat,.0015,a)
   rail(c,.043,1.68,span,.013,2.32,'glass')
   rail(c,.073,.286,span,.138,.572,'stucco')
   rail(c,.091,.58,span,.21,.039,'ash')
   rail(c,.055,2.92,span,.108,.272,'iron')
   rail(c,.06,2.736,span,.122,.054,'iron')
   rail(c-span/2,.087,1.514,.064,.174,3.05,'iron')
   rail(c-span/2,-.027,1.52,.035,.054,3.04,'brass')
# hall-west and hall-east pass-throughs, north circulation
for x1,y1,x2,y2 in [(-23,-22,-15,-14),(-15,-16,-9,-14),(-9,-22,-1,-14),( -13,-41.6,-11,-36.10)]:
 # ceilings and finishes left open over enclosed cores below
 if x1==-23 or x1==-9:
  room(x1,-16,x2,-14,'limestone',1)
  room(x1,-22,x2,-20,'limestone',1)
  if x1==-23:room(-23,-20,-21,-16,'limestone',1)
  else:room(-3,-20,-1,-16,'limestone',1)
 else:room(x1,y1,x2,y2,'limestone',1)
for x in [-22,-19.5,-17,-14.5,-12,-9.5,-7,-4.5,-2]:
 panel(x,-15,.93,.29,34)
 if x<-15 or x>-9:panel(x,-21,.97,.22,39)
for y in [-19,-17]:
 for x in [-22,-2]:panel(x,y,.32,1,40)
for y in [-37.09,-39.03,-40.71]:panel(-12,y,.36,.92,30)
for x,a in [(-21,-1),(-3,1)]:
 for j in range(25):
  box('Acoustic baffle',x+.05*a,-19.92+j*.16,1.53,.035,.109,2.934,'smoked',.002)
for x in [-15,-9]:wall(x,-20,x,-16,'charcoal')
wall(-15,-16,-9,-16,'moss')
for x in [-13.46,-10.54]:
 wall(x-1.4,-19.817,x+1.4,-19.817,'iron')
box('Info board',-12,-15.92,1.524,4.10,.108,1.348,'deep',.012)
letters('Room.DisplayId','12',-10.7,-15.861,1.558,.96,180,'foam')
for j,(txt,key) in enumerate([('1201   /   1202','North'),('1203   /   1204','West'),('1205   /   1206','Lift')]):
 letters('range',txt,-12.006,-15.86,1.88-j*.372,.222,180,'cream')
 letters(key,textDB[key][0],-13.384,-15.86,1.89-j*.372,.158,180,'foam','zh')
 letters(key,textDB[key][1],-13.384,-15.86,1.758-j*.372,.072,180,'cream','en')
for x in (-15.074,-8.934):
 for j in range(4):
  box('Oxidized cladding',x,-19.5+j,1.585,.044,.991,2.784,'moss',.001)
# Northern twins and lateral suites
sect('11 | 1201','1201')
portal(-19,-14,0,10.86,7,'Studio','1201','moss','stucco',glazed=True)
wall(-12,-14,-12,-6,'stucco')
room(-30,-14,-12,-6)
sect('12 | 1202','1202')
portal(-5,-14,0,7,10.88,'Accounts','1202','navy','stone',glazed=True)
room(-12,-14,6,-6,'felt')
sect('13 | 1203','1203')
portal(-23,-17.8,90,4.2,3.8,'Library','1203','smoked','sage',glazed=True)
room(-30,-22,-23,-14,'oak')
wall(-30,-22,-23,-22,'stucco')
sect('14 | 1204','1204')
portal(-1,-17.8,-90,3.8,4.2,'Photo','1204','charcoal','charcoal',glazed=True)
wall(-1,-22,6,-22,'stucco')
room(-1,-22,6,-14,'limestone')
# West company, file room and project bays
sect('15 | Projects','West')
portal(-20.1,-22,180,5,2.9,'West','1211','moss','stucco',glazed=True)
room(-30,-31.46,-19.2,-22)
room(-19.2,-24.78,-15.1,-22)
room(-19.2,-31.46,-13.1,-29)
room(-15.1,-29,-13.1,-28)
room(-30,-36.1,-16.2,-31.46,'felt')
room(-30,-42,-19,-36.1,'felt')
wall(-16.2,-36.12,-16.2,-35.68)
wall(-16.2,-36.1,-13,-36.1,'moss')
wall(-15.05,-28.019,-13.06,-28.019)
wall(-15.053,-27.981,-15.053,-27.724)
# Southeast coworking office and breakout
sect('16 | Coworking','Lounge')
portal(-11,-38.28,-90,2.762,3.39,'South','1212','smoked','stucco',glazed=True)
room(-11,-42,6,-35.546,'oak')
room(-4.8,-35.546,6,-30.1,'felt')
room(-19,-42,-13,-40.1,'limestone')
wall(-13,-41.62,-13,-41.91)
wall(-11,-41.60,-11,-41.91)
portal(-13,-41.02,90,.94,.92,'Staff','','sage','stucco',glazed=True)
# Supplement ceiling between galleries and tenant backs
box('Wardrobe reveal',-8.96,-21.987,1.51,.10,.13,3,'stucco')
# Trim all new tile and grid edges against the real 2.55 m facade radius.
for (co,label,be,pa),(vs,fs,mi,lookup) in batches.items():
 if label not in ('Flooring','Ceiling','Ceiling grid'):continue
 # Rebuild only perimeter panels where a corner intersects the curve.
 old=(vs[:],fs[:],mi[:]);vs.clear();fs.clear();mi.clear()
 for i in range(0,len(old[0]),8):
  vv=old[0][i:i+8]
  poly=[p[:2] for p in vv[:4]]
  if any(abs(x+12)>15.45 and abs(y+24)>15.45 for x,y in poly):poly=clip(poly)
  if len(poly)<3:continue
  n=len(poly);base=len(vs)
  vs.extend([(x,y,z) for z in [vv[0][2],vv[4][2]] for x,y in poly])
  ff=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]
  fs.extend([tuple(a+base for a in f) for f in ff]);mi.extend([old[2][6*(i//8)]]*len(ff))
flush()
