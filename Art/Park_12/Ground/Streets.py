"""Crossing coordinates are shared with plan.py. P05's south approach remains a physical hole."""
group('01 Pavement blocks')
for n,(x,y,u,v) in enumerate(plan['ground']):
 # Keep world-position UV phase across split blocks.
 g=Batch();g.cub((x+u)*.5,(y+v)*.5,-.047,u-x,v-y,.094,pave)
 put('Block '+str(n),g.end('Street paving'),0,0,0)
# P05's actual surface tiles start at X=-83 although their bedding extends farther west.
for y,d in [(-80,6),(-60,8)]:
 box('West closure',-83.5,y+d*.5,-.006,1,d,.012,pave)
group('02 Carriageways')
for j,(x,y,u,v) in enumerate(plan['roads']):
 box('Base course '+str(j),.5*(x+u),.5*(y+v),-.083,u-x,v-y,.154,tarmac)
def at(x,y,t,o,V):return (x+o,y+t) if V else (x+t,y+o)
def seg(g,x,y,t,o,w,d,z,m,V):
 u,v=at(x,y,t,o,V);a,c=(d,w) if V else (w,d)
 flat(g,u-a/2,v-c/2,u+a/2,v+c/2,z,m)
def intersects(t,w,ex):return any(a<t+w/2 and t-w/2<c for a,c in ex)
def strip(g,x,y,start,end,o,d,z,m,V,skip):
 cuts=[(start,end)]
 for a,b in skip:
  spans=[]
  for p,q in cuts:
   if b<=p or a>=q:spans.append((p,q));continue
   if a>p:spans.append((p,a))
   if b<q:spans.append((b,q))
  cuts=spans
 for p,q in cuts:seg(g,x,y,(p+q)/2,o,q-p,d,z,m,V)
def road(x,y,a,b,V):
 g=Batch()
 crossings=[ly if V else lx for lx,ly,v in plan['crossings'].values() if v==V and (lx==x if V else ly==y)]
 exclusions=[(i-7,i+7) for i in ([-67,61] if V else [-92,76])]
 if y==-67:exclusions.append((-84,68))
 curb_skip=exclusions+[(c-3.2,c+3.2) for c in crossings]
 strip_skip=exclusions+[(c-4.54,c+4.54) for c in crossings]
 for side in [-1,1]:
  strip(g,x,y,a,b,side*.136,.114,-.0035,yellow,V,strip_skip)
  strip(g,x,y,a,b,side*6.646,.129,-.0035,white,V,curb_skip)
  outer_skip=exclusions+([(-80,-52)] if V and (x==76 and side<0 or x==-92 and side>0) else [])
  strip(g,x,y,a,b,side*7.616,1.208,.0006,edging,V,outer_skip)
  strip(g,x,y,a,b,side*8.617,.284,.0018,ochre,V,outer_skip)
  for j in [-1,0,1]:strip(g,x,y,a,b,side*8.617+.078*j,.028,.004,granite,V,outer_skip)
  for t in range(a+2,b,6):
   if not intersects(t,2.917,strip_skip):seg(g,x,y,t,side*3.47,2.917,.128,-.0034,white,V)
  # Kerb stones in material runs, with 6.4 m breaks at accessible crossings.
  for t in range(a,b,4):
   if intersects(t+2,4,curb_skip):continue
   u,v=at(x,y,t+2,side*7.071,V)
   g.cub(u,v,.018,.188 if V else 3.983,3.983 if V else .188,.051,granite)
  for c in crossings:
   seg(g,x,y,c+side*3.782,side*3.421,.314,6.67,-.0031,white,V)
   # Non-slip nosing descends six millimetres to the road. Edge blocks flank the ramp.
   def corner(t,r,z):return (*at(x,y,t,side*r,V),z)
   plane=[corner(c-3.1,6.849,-.00568),corner(c+3.1,6.849,-.00568),corner(c+3.1,7.252,.0014),corner(c-3.1,7.252,.0014)]
   if (side<0)^V:plane.reverse()
   g.add(plane,[(0,1,2,3)],granite)
   for j in [-1,1]:
    t=c+j*3.242
    if intersects(t,.228,exclusions):continue
    u,v=at(x,y,t,side*7.091,V)
    g.cub(u,v,.026,.186 if V else .229,.229 if V else .186,.061,granite)
   seg(g,x,y,c,side*7.459,5.51,.379,.0037,ochre,V)
   for j in range(-16,17):
    for l in [-1,1]:seg(g,x,y,c+j*.161,side*(7.459+l*.067),.061,.054,.0068,yellow,V)
   # Turn indicator field.
   seg(g,x,y,c,side*8.05,.39,1.057,.0038,ochre,V)
   for k in [-1,0,1]:seg(g,x,y,c+k*.087,side*8.04,.033,.912,.0064,granite,V)
  # Galvanized drain plates and gratings.
  for i in range(a+7,b-2,24):
   if intersects(i,.887,curb_skip):continue
   seg(g,x,y,i,side*6.862,.773,.248,-.0021,steel,V)
   for j in range(13):seg(g,x,y,i+(j-6)*.054,side*6.866,.034,.212,-.001,iron,V)
  for t in range(a+19,b-5,36):
   if intersects(t,1.27,strip_skip):continue
   u,v=at(x,y,t,side*2.743,V)
   cyl(g,(u,v,-.0057),(u,v,-.0018),.395,steel,k=18)
   cyl(g,(u,v,-.0018),(u,v,.0002),.316,iron,k=18)
   for j in range(7):seg(g,x,y,t,side*2.743+(j-3)*.065,.416,.018,.00082,steel,V)
 for c in crossings:
  for i in range(-8,9):seg(g,x,y,c,.799*i,5.6,.408,-.003,white,V)
 for t in range(a+5,b-5,21):
  if intersects(t,3.1,strip_skip):continue
  # Narrow cold-patch seams.
  z=U(-5.7,5.7)
  seg(g,x,y,t,z,2.776,.027,-.005,seal,V)
  seg(g,x,y,t+1.374,z+.443,.027,.886,-.005,seal,V)
 put('Markings and ramps',g.end('Street details'),0,0,0)
group('03 Crossing surfaces')
for y in [-67,61]:road(0,y,-225,225,False)
for x in [-92,76]:road(x,0,-175,175,True)
group('04 Promenades')
for i in range(2):
 x=[-61,43][i]
 g=Batch()
 for a,b,w,d in [(x-1.59,109,3.18,34),(x-14.6,116.56,29.2,2.88),(x-14.6,124.56,29.2,2.88),(x-14.6,137.56,29.2,2.88),(x-14.39,119.44,2.78,5.12),(x+11.61,119.44,2.78,5.12),(x-14.39,127.44,2.78,10.12),(x+11.61,127.44,2.78,10.12)]:
  flat(g,a,b,a+w,b+d,.0016 if d>5 else .0023,brick)
 for y in [118,126,139]:
  cyl(g,(x,y,.0026),(x,y,.004),1.29,edging,k=36)
  cyl(g,(x,y,.004),(x,y,.0049),.99,granite,k=36)
 put('Garden passages',g.end('Walk and inlays'),0,0,0)
