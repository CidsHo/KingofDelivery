C=collection('Forecourt')
bark=mat('Plane tree','584431',.74)
greens=[mat('Leaf '+h,h,.59,0,.035)for h in ['2c4220','314c23','577632','798a39','426329','6b8034','30421c']]
purple=[mat('Agapanthus '+h,h,.53,0,.06)for h in ('c5b3ec','8972c3','edeaf4','9063c7')]
def leaf(p,s,m):
 a=U(0,tau);t=V((s*cos(a),s*sin(a),U(-s,s)));q=V((-t.y,t.x,.35*s))*.53
 F(m,[p-t,p+q,p+t,p-q])
def crown(p,r,n,bloom=False):
 for j in range(n):
  a=U(0,tau);x=r*sqrt(rnd());v=p+V((cos(a)*x,sin(a)*x,U(-.28,.54)*sqrt(max(0,r*r-x*x))))
  if bloom:
   z=U(.11,.38)
   if j%12==0:
    u=v+V((0,0,z+.12));rod(greens[0],v,u,.003,3)
    for k in range(10):leaf(u+V((U(-.07,.07),U(-.07,.07),U(-.06,.06))),U(.022,.046),pick(purple))
   else:leaf(v+V((0,0,z*.5)),U(.043,.095),pick(greens[:4]))
  else:leaf(v,U(.072,.164),pick(greens))
def branch(a,d,r,k):
 p=a+d;rod(bark,a,p,r,9,r*.62)
 if k>0:
  for j in range(3):
   t=j*tau/3+U(0,1.35)
   branch(p,d*.39+V((cos(t),sin(t),U(.12,.98)))*U(.47,1.13),r*.589,k-1)
 else:crown(p,U(.52,1.1),135)
for i in range(2):
 p=V((0,0,0))
 for j in range(4):
  q=p+V((U(-.11,.11),U(-.08,.08),.97));rod(bark,p,q,.198-j*.018,18,.18-j*.018);p=q
 for k in range(6):
  a=k*tau/6+.25;branch(p-V((0,0,U(.1,1.13))),V((cos(a)*1.23,sin(a)*1.23,U(1.38,3.08))),.102,2)
 tree=done('Gleditsia'+str(i),register=True);tree.location=at((-1,1)[i]*4.99,-6.41,.38);tree.rotation_euler.z=1.3*i
# Thin, tiered ring at the inside edge of the polished lip
cyl(dark,0,0,0,2.113,.12,96);cyl(lit,0,0,.12,2.125,.038,96);cyl(stone,0,0,.158,2.185,.273,96);cyl(bark,0,0,.431,2.031,.034,96)
for j in range(128):
 a=j*tau/128;a1=(j+1)*tau/128
 rod(stone,(2.122*sin(a),2.122*cos(a),.45),(2.122*sin(a1),2.122*cos(a1),.45),.071,12)
for j in range(80):
 a=tau*j/80;d=U(.38,1.72)
 crown(V((d*sin(a),d*cos(a),.59)),.374,129,True)
 for k in range(18):
  a1=a+U(0,.032);v=V((1.877*cos(a1),1.877*sin(a1),.63))
  leaf(v+V((U(-.086,.086),U(-.08,.08),U(-.084,.138))),.105,pick(greens[:2]))
pot=done("Planter21",register=True);pot.location=at(-4.99,-6.41,0);place("Planter21",at(4.99,-6.41,0),1.47)
for side in [-1,1]:
 for t in [-3,-.4,.56]:
  p=at(4.99*side+cos(t)*1.2,-6.41+sin(t)*1.2,1.04)
  light(p,31,.56,(1,.68,.31),(*p[:2],5),115)
 for i in range(3):
  x,y=xy(side*(2.26+i*1.56),-10.27)
  if x<-36.11:continue
  cyl(dark,x,y,0,.085,.832);cyl(al,x,y,.832,.089,.05);cyl(led,x,y,.738,.086,.027)
done('A • Bollards')

