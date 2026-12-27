"""Low-cost tree meshes, dense planting beds, street-tree wells and court borders."""
group('20 Green plots')
for x,y,u,v in plan['plots']:
 g=Batch()
 g.cub((x+u)*.5,(y+v)*.5,.0025,u-x,v-y,.005,grass)
 for i in [x,u]:
  g.cub(i,(y+v)*.5,.017,.124,v-y,.033,edging)
 for i in [y,v]:
  g.cub((x+u)*.5,i,.017,u-x,.127,.033,granite)
 # Loose groups of broad grasses and low foliage.
 for j in range(min(300,int((v-y)*(u-x)*1.02))):
  a=U(x+.331,u-.331);c=U(y+.331,v-.331)
  h=U(.116,.476)
  for k in range(3):
   t=k*2.094+j;w=.193*cos(t);d=.193*sin(t)
   g.add([(a-w,c-d,.005),(a+w,c+d,.005),(a+.016-w*.22,c+.031-d*.22,h)],[(0,1,2)],leaves[(j+k)%6])
 put('Meadow',g.end('Pocket lawn'),0,0,0)
def crown(g,x,y,z,w,h,seed):
 p=[];f=[]
 for j in range(5):
  t=pi*j/4
  for k in range(7):
   a=k*2*pi/7;d=w*sin(t)*U(.631,1.231)
   p.append((x+d*cos(a),y+d*sin(a),z+h*cos(t)*U(.68,1.041)))
   if j:
    s=(j-1)*7+k;t2=(j-1)*7+(k+1)%7
    f.append((s,s+7,t2+7,t2))
 g.add(p,f,leaves[seed%6])
 for j in range(12):
  a=j*2.399;d=U(.593,1.148);v=U(-.561,.618);r=w*d*math.sqrt(1-v**2)
  u=x+cos(a)*r;q=y+sin(a)*r;m=z+h*v
  g.add([(u-.135,q-.074,m+.018),(u-.063,q+.131,m+.086),(u+.158,q+.074,m-.025),(u+.064,q-.099,m-.037)],[(0,2,1),(0,3,2)],choice(leaves))
def tree(j):
 g=Batch()
 cyl(g,(0,0,0),(.008,.004,3.47),.17,wood,.097,8)
 for i in range(7):
  a=2.39*i+j;d=U(1.064,1.651)
  x=d*cos(a);y=d*sin(a);z=U(4.082,5.296)
  cyl(g,(0,0,U(2.81,3.26)),(x*.739,y*.739,z),.069,wood,.026,5)
  crown(g,x,y,z,1.207,1.384,(j+i)%6)
  crown(g,x*.54,y*.57,z+.672,1.021,1.352,(3+i)%6)
 crown(g,0,0,6.151,1.23,1.343,2+j)
 return g.end('Deciduous')
trees=[tree(j) for j in range(4)]
g=Batch();g.cub(0,0,.047,1.534,1.534,.093,granite)
g.cub(0,0,.101,1.407,1.407,.029,soil)
for sign in [-1,1]:
 for j in range(13):g.cub(sign*.447,(j-6)*.099,.121,.397,.048,.019,iron)
 g.cub(0,.716*sign,.122,1.535,.115,.081,granite)
 g.cub(sign*.716,0,.122,.115,1.325,.081,granite)
pit=g.end('Tree well')
group('21 Trees')
for j,(kind,x,y,yaw,q) in enumerate(plan['fixtures']):
 if kind not in ('Grove','Tree'):continue
 street=kind=='Tree'
 if street:put('Grate',pit,x,y,0)
 o=put(kind,choice(trees),x,y,.112 if street else .004,angle=U(-pi,pi))
 k=U(.844,1.079) if street else U(.879,1.29)
 o.scale=(k,k,k)
