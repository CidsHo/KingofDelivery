"""World grid in metres. Upper and lower points of all stairs are at the end of the finished surface."""
M=-6.12
P=-9.72
Q=-13.32
D=25.2
H=72.46
# key, frontage, direction into the unit, centre y, width along facade, depth, palette
units=[
 ('bread',-21.41,-1,-9.54,7.66,3.91,'clay'),
 ('bloom',-21.41,-1,-17.53,7.74,3.91,'pine'),
 ('fix',-21.41,-1,-25.58,7.76,3.91,'blue'),
 ('tea',-21.41,-1,-33.68,7.8,3.91,'leaf'),
 ('coffee',-16.04,1,-9.54,7.66,8.49,'walnut'),
 ('book',-16.04,1,-30.64,10.62,8.49,'wine'),
 ('market',1.22,1,-13.54,8.28,8.47,'blue'),
 ('food',1.22,1,-32.02,10.22,8.47,'clay')]
# x of entrance, direction, north and south lane y, upper floor, tread count per half, tread depth, rise, landing
stairs=[('Street',0,1,-4.65,-6.75,0.,18,.32,.17,1.64),('Fire 1',-13,-1,-43.8,-45.9,M,10,.31,.18,1.63),('Fire 2',-13,-1,-43.8,-45.9,P,10,.31,.18,1.63)]
def pit(f):
 n,x,d,y,t,z,count,r,h,l=f
 return (min(x,x+d*(count*r+l)),t-1.02,max(x,x+d*(count*r+l)),y+1.02)
def clip(rectangles,voids):
 for x,y,u,v in voids:
  new=[]
  for a,c,j,k in rectangles:
   if j<=x or a>=u or k<=y or c>=v:new.append((a,c,j,k));continue
   new.extend([(a,c,x,k),(u,c,j,k),(max(a,x),c,min(j,u),y),(max(a,x),v,min(j,u),k)])
  rectangles=[q for q in new if q[2]-q[0]>.0001 and q[3]-q[1]>.0001]
 return rectangles
def halfsteps(f):
 n,x,d,y,t,z,count,r,h,l=f
 for i in range(count):
  yield x+d*i*r,x+d*(i+1)*r,y,z-(i+1)*h
 for i in range(count):
  yield x+d*(count-i)*r,x+d*(count-1-i)*r,t,z-(count+i+1)*h
# Y and Z at successive slab breaks. 2 m transitions on each end.
drive=[(-40.4,[(-53.45,0),(-51.45,-.144),(-31.05,-3.0724521193092638),(-19.6,-4.716),(-17.6,-4.86)]),
       (-29.45,[(-17.6,-4.86),(-19.6,-5.016),(-48.6,-9.564),(-50.6,P)]),
       (7.6,[(-15.1,P),(-17.1,P-.132),(-42.4,Q+.132),(-44.4,Q)])]
