from collections import Counter
import csv
C=collection('Fabrication')
def importkit(path,heads):
 with b.data.libraries.load(str(path),link=True,relative=False) as (l,d):
  d.meshes=[name for name in l.meshes if name.startswith(heads)]
 for m in d.meshes:kit[m.name.replace('Props ','')]=m
importkit(R.parent/'Park_15/Blocks/Props.blend',('Props ',))
importkit(R.parent/'Park_15/Blocks/Gardens.blend',('High canopy ','P14 Gardens green','P14 Gardens bloom'))
spec=json.loads((R/'Data/Surfaces.json').read_text())
def scan(k,tint,r=.65,mix=.74):
 m=mat(k,tint,r);surface(m,k,spec[k]['metres'],mix)
 return m
brick=scan('brick_wall_005','88583a')
turf=scan('grass_ground','45612d',.86,.55)
road=scan('asphalt_02','444542',.77,.52)
cast=scan('brushed_concrete','b7b3a8')
block=scan('rectangular_paving','978d7c')
paver=scan('precast_stone_paving','b4b0a9')
clay=scan('brick_pavement_02','a67352')
gravel=scan('gravel_floor','706354')
jade=mat('Jade enamel','21564d',.35,.27);sky=mat('Blue slate','314a54',.3,.38)
cream=mat('Chalk enamel','e7e1d2',.38,.22);linen=mat('Canvas','e9ddc6',.84)
metal=mat('Zinc','89908d',.35,.54);rust=mat('Vermilion','b45430',.38,.17)
paint=mat('Inlaid white','efe9da',.64);yellow=mat('Caution','dfa643',.63)
bark=mat('Bark','594b3a',.79);pot=mat('Terra cotta','9e5540',.7)
water=mat('Reflecting pool','376967',.142,.54)
glaze=glass('Weather glass',.162)
dusk=mat('Opal grille','ffda9e',.43,.2,.36,3.75)
smoke=mat('Black stainless','273132',.25,.64)
limestone=mat('Warm clay','c9b799',.6)
foliage=[mat('Greens '+k,k,.65,0,.013) for k in ('627b32','365228','385327','87a04c','738137','33481f','677443','496f46')]
flower=[mat('Blossom '+k,k,.6)for k in ('e7cbe1','b093c3','ac9ccc','fff3de','e2a946')]
signs={};boards=[];counts=Counter();uses=[];poi={};trees=[];tol={};markers=[]
def asset(n,e=0):
 o=done(n,0,True);o.data.asset_mark();tol[n]=e
 b.data.objects.remove(o,do_unlink=True)
def slot(n,x,y,z=0,a=0,q=1.):
 o=place(n,(x,y,z),a,q)
 counts[n]+=1;uses.append([n,C.name[6:],round(x,3),round(y,3),round(z,4),round(a,5),tuple(o.scale)])
 if tol.get(n):
  mod=o.modifiers.new('Edge radius','BEVEL');mod.width=tol[n];mod.segments=2;mod.limit_method='ANGLE'
 return o
def offset(x,y,a,u,v):return x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)
def put(n,x,y,a,u,v,z=0,da=0,s=1):return slot(n,*offset(x,y,a,u,v),z,a+da,s)
def typeboard(key,x,y,z,w,h,a=0):
 if key not in signs:signs[key]=matim(key,key+'.png',.48)
 o=panel(signs[key],(x,y,z),w,h,a);o.name='22 Print '+key
 boards.append([key,x,y,z,w,h,a])
 return o
def board(key,x,y,a,u,v,z,w,h):
 return typeboard(key,*offset(x,y,a,u,v),z,w,h,a)
def lamp(x,y,z,power=98,size=2,color=(1,.773,.513)):
 return light((x,y,z),power*.114,size,color,None,power)
def rectangle(m,x,y,z,w,d,a=0):
 F(m,[(*offset(x,y,a,i*w*.5,j*d*.5),z)for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]])
def outline(x,y,w,d,r,n=7):
 r=min(w*.499,d*.499,r)
 return [(x+i*(w*.5-r)+r*cos((k+t/n)*pi*.5),y+j*(d*.5-r)+r*sin((k+t/n)*pi*.5)) for k,(i,j) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)])for t in range(n+1)]
def slab(m,x,y,z,w,d,h,r,n=7):
 p=outline(x,y,w,d,r,n)
 F(m,[(u,v,z+h) for u,v in p])
 F(m,[(u,v,z) for u,v in reversed(p)])
 for i,v in enumerate(p):plane(m,p[i-1],v,z,z+h)
def rim(m,x,y,z,w,d,r,t,n=7):
 p=outline(x,y,w,d,r,n);q=outline(x,y,w-2*t,d-2*t,r-t,n)
 for i,v in enumerate(p):F(m,[(*p[i-1],z),(*v,z),(*q[i],z),(*q[i-1],z)])
def register(k,x,y,a,category,near=2.,inside=None):
 poi[k]=dict(zone=C.name.split()[-1],p=[*offset(x,y,a,0,-near)],bearing=a,type=category)
 if inside is not None:poi[k]['inside']=list(offset(x,y,a,0,inside))
def arbor(x,y,z=.06,s=1.):
 trees.append([x,y,z,s])
 return slot('High canopy '+str(random.randrange(4)),x,y,z,U(0,tau),(s,s,s*U(.94,1.15)))
def patch(x,y,z=.15,s=1):
 slot('P14 Gardens bloom' if rnd()<.36 else 'P14 Gardens green',x,y,z,U(0,tau),(s,s,s*U(.71,1.42)))
def bed(x,y,w,d,high=False,density=1.,plant=True):
 r=min(w*.37,d*.37,3.86)
 height=.425 if high else .126
 slab(stone if high else cast,x,y,.003,w,d,height,r)
 if high:
  slab(bronze,x,y,.094,w+.008,d+.008,.021,r+.004)
  rim(gold,x,y,height+.004,w-.04,d-.04,r-.02,.033)
 slab(gravel if high else turf,x,y,height+.0035,w-.31,d-.31,.012,r-.155)
 if not plant:return
 def xy(u,v):return (x+u,y+v) if w>d else (x+v,y+u)
 L=max(w,d);W=min(w,d)
 n=max(1,round((L-1.2)/7.3*density));nx=max(1,round(W/7.6*density))
 for j in range(n):
  for k in range(nx):
   a,b1=xy((j+.5-n*.5)*(L-1.6)/n+U(-.51,.51),(k+.5-nx*.5)*(W-1.6)/nx+U(-.43,.43))
   arbor(a,b1,height,U(.732,1.32) if not high else U(.71,.96))
 for j in range(round(L*(1.33 if high else .42))):
  p=U(-L*.5+.83,L*.5-.83);v=U(-.5,.5)*max(0,W-1.7)
  patch(*xy(p,v),height+.027,U(.57,1.43))
 if high:
  for j in range(int(L*.36)):
   slot('Agapanthus'+str(j%3),*xy(U(-L*.36,L*.36),U(-.31,.31)*W),height+.027,U(0,6.28),U(.65,1.13))
def flush(n):
 if B.f:done('22 • '+n)
def zone(n):
 global C
 flush(C.name);C=collection(n)
def roadline(x,y,u,v,w=.095,m=paint,z=.015):between(m,(x,y),(u,v),z,w,.002)
for idx in range(3):
 for i in range(116):
  a=U(0,tau);r=U(0,.314);h=U(.16,.51);p=V((r*cos(a),r*sin(a),0))
  v=V((cos(a),sin(a),0));t=V((-sin(a),cos(a),0))*U(.01,.024)
  v1=p+v*.08+V((0,0,h*.71));end=p+v*.269+V((0,0,h))
  F(pick(foliage),[p,v1+t,v1-t,end],[(0,1,2),(2,1,3)])
  if i%9==0:
   c=p+V((.1*cos(a),.1*sin(a),U(.44,.74)));rod(foliage[1],p,c,.004,4)
   for j in range(28):
    th=U(0,tau);l=U(.13,pi);v=c+V((sin(l)*cos(th),sin(l)*sin(th),cos(l)))*.069
    t1=V((sin(th),-cos(th),0))*.015
    F(pick(flower[:3] if idx<2 else flower[3:]),[c,v+t1,v+V((0,0,.019)),v-t1],[(0,1,2),(0,2,3)])
 asset('Agapanthus'+str(idx))
# A cast seat on two feet, with individually spaced slats.
for x in [-.88,.88]:
 box(dark,x,0,.194,.094,.53,.388);box(al,x,0,.019,.203,.57,.033)
 for y in [-.177,.177]:cyl(al,x,y,.377,.017,.056)
for i in range(7):box(wood,0,(i-3)*.084,.423,2.424,.077,.081)
for j in [-1,1]:box(bronze,0,.195*j,.368,2.26,.062,.067)
asset('Rib seat',.007)
# A small bollard, individually placed along selected paths.
cyl(bronze,0,0,0,.086,.112);cyl(smoke,0,0,.108,.062,.546)
cyl(dusk,0,0,.647,.061,.114);cyl(bronze,0,0,.761,.077,.032)
asset('Low beacon')
for i in range(3):
 m=[pot,cream,jade][i]
 rod(m,(0,0,.014),(0,0,.51),.192,32,.299);cyl(m,0,0,.488,.312,.049);cyl(bark,0,0,.532,.275,.014)
 for j in range(37):
  t=U(0,tau);r=U(.17,.517);z=U(.77,1.44)
  p=V((.099*cos(t),.099*sin(t),.543));q=V((r*cos(t),r*sin(t),z));mid=(p+q)*.5+V((0,0,.144))
  v=V((sin(t),-cos(t),.09))*.099;u=mid+V((.025,.013,.023))
  F(pick(foliage),[p,mid+v,q,mid-v,u],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
 asset('Vessel'+str(i),.003)
