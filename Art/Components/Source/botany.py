# Local +Z stem. Controlled varietal differences instead of scaling a generic bloom.
def tint(c,k):return tuple(min(1,v*k) for v in c[:3])+(1.,)
greens=[color(c) for c in ['456638','72914b','497449','457455','89a659','58773f']]
paint('Stem','486938',.57,0,180);paint('Vein','8c9f57',.63)
def leaf(o,az,ln,w,dip,sage=False):
 d=V((cos(az),sin(az),0));side=up.cross(d)
 rows=[];cs=[];c=color(choose(['547965','7f9d88','638971'])) if sage else choose(greens)
 k=U(-.27,.27);rise=U(.35,.94);twist=U(-1.12,1.12)
 for j in range(8):
  t=j/7;e=max(.01,sin(t*pi))**(.47 if sage else .82)
  p=o+ln*(d*t+side*k*t*t+up*(t*rise-t**2*dip))
  row=[]
  for q in [-1,-.5,0,.5,1]:
   row.append(p+w*e*(side*q*cos(t*twist)+up*(q*sin(t*twist)+abs(q)*.22+.06*q*sin(t*14))))
   cs.append(tint(c,(.63+.54*t)*(.86 if q else 1.32)))
  rows.append(row)
 g.grid('Leaf',rows,colors=cs)
 if w>.021:g.pipe('Vein',[a[2]+up*.00033 for a in rows[:6]],.00036,5)
def blossom(pos,n,typ,col,r,op):
 side=n.orthogonal().normalized();v=n.cross(side);isrose=typ=='R';tulip=typ=='T'
 # Rays have a low, drooping skirt. A rose has many cupped, furling petals.
 layers=[(9,.95,.71,.54),(7,.69,.87,.53),(6,.44,.96,.45),(5,.223,.915,.31),(3,.105,.84,.26)] if isrose else ([(3,.72,1.61,.79),(3,.54,1.72,.72)] if tulip else [(19,1.,.13,.105),(16,.78,.35,.112)] if typ=='D' else [(6,1,.46,.5)])
 for ring,(count,reach,h,w) in enumerate(layers):
  for i in range(count):
   az=T*(i+U(-.09,.09))/count+ring*1.64
   d=side*cos(az)+v*sin(az);s0=n.cross(d);rows=[];cs=[];hh=h*U(.9,1.13);L=reach*U(.91,1.1)
   co=tint(col,U(.8,1.09));curl=U(-.22,.22)
   for a in range(8 if (isrose or tulip) else 5):
    t=a/(7 if isrose or tulip else 4);row=[]
    for q in ([-1,-.67,-.33,0,.33,.67,1] if isrose or tulip else [-1,0,1]):
     edge=abs(q);t0=t*(1-edge**3*.103);f=sin(t0*2.42+.108)**.72
     if isrose or tulip:
      ext=L*(t0**.59*(.5+.5*op)+(.57 if tulip else .205)*sin(t0*pi)-.29*q*q*f)
      z=hh*(t0+.12*sin(pi*t0))-.19*op**2*t0**4*L+.062*sin(8*q+az)*t0**3+curl*q*t0
     else:
      ext=(.09+L*t0)*op;z=hh*t0+.23*sin(t0*pi)+edge*.064+curl*t0*t0
     row.append(pos+r*(d*ext+n*z+s0*(w*f*q+(.08 if isrose else .013)*t)))
     cs.append(tint(co,(.33+.77*t**.65)*(1-.073*ring)))
    rows.append(row)
   g.grid('Petal',rows,colors=cs)
 if typ in ('D','W'):
  g.ball('Kraft' if typ=='D' else 'Brass',pos+.136*r*n,(r*.211,r*.211,r*.18),10,6)
  if typ=='D':
   for j in range(47):
    rad=.216*sqrt(j/47);p=pos+r*(n*(.321-2.34*rad*rad)+rad*(side*cos(2.4*j)+v*sin(2.4*j)))
    g.ball('Cloth15' if j>20 else 'Cloth02',p,r*.031,5,4)
 else:g.ball('Stem',pos,(r*.255,r*.255,r*.26),10,6)
def stem(typ,col,i,N,h,wrapped=False):
 az=i*2.399+U(-.51,.51);d=V((cos(az),sin(az),0));side=up.cross(d)
 leng=h*U(.77,1.06);out=(.044+.16*sqrt(i/N))*U(.81,1.16)
 cur=U(-.037,.048)
 def p(t):return up*leng*t+d*(.013+out*t**1.86)+side*(.024*t+cur*sin(t*pi))
 g.pipe('Stem',[p(j/10) for j in range(11)],[.00295-.001*j/10 for j in range(11)],7)
 for j in range(11 if typ=='E' else 6):
  t=.43+j*(.048 if typ=='E' else .096)+U(-.02,.02)
  if t*leng<(.553 if wrapped else .325):continue
  leaf(p(t),az+j*2.39+U(-.31,.31),U(.054,.101) if typ=='E' else U(.092,.173),U(.019,.042),U(.12,.89),typ=='E')
 if typ=='E':return
 if typ=='W':
  for j in range(9):
   ang=T*j/4.3
   dest=p(.92)+V((cos(ang)*.09,sin(ang)*.09,U(-.06,.106)))
   g.pipe('Stem',[p(.64+.022*j),dest],.00115,6)
   for a in range(3):
    tip=dest+V((.021*cos(ang+a*2.09),.021*sin(ang+a*2.09),U(.014,.036)))
    g.pipe('Stem',[dest,tip],.00074,5);blossom(tip,up,'W',col,U(.008,.015),1)
  return
 n=(up*U(.42,1.26)+d*U(.27,1.12)+side*U(-.53,.53)).normalized()
 blossom(p(1),n,typ,col,{'R':.052,'T':.039,'D':.054}[typ]*U(.71,1.21),U(.53,1.05) if typ!='D' else 1)
for name,typ,pal,num,h in [('Garden','R',['ea7059','f7b198','ffe6cc'],5,.641),('Damask','R',['902133','c52b4e','e34a67'],5,.568),('Cream','R',['fff5d7','ffd2a8'],4,.672),('Sun','D',['ffcb54','e78230','eda438'],7,.74),('Dawn','T',['f69579','dc4058','ee8759'],7,.684),('White','W',['f9f6dd'],4,.677),('Gum','E',['66845a'],6,.862)]:
 g=Geometry()
 for k in range(num):stem(typ,color(choose(pal)),k,num,h)
 g.save('Cut_'+name)
g=Geometry()
for k in range(11):leaf(zero,k*2.4,U(.17,.29),.053,.52)
for k in range(7):
 a=V((cos(k*2.399),sin(k*2.399),0))
 path=[a*(.055+.225*sin(t*pi*.515))+up*(.323*t-.79*t*t)*U(.85,1.12) for t in np.linspace(0,1,13)]
 g.pipe('Stem',path,.0027,7)
 for j,c in enumerate(path[2:]):leaf(c,k*2.399+(-1)**j*.94,U(.065,.129),U(.024,.052),.96)
g.save('Trail')
g=Geometry();leaf(zero,.2,.101,.027,.67);g.save('Clipping')

g=Geometry()
for i in range(12):stem('R' if i%3 else 'T',color(choose(['e47a67','c43249','f5997c','ffe4ce'])),i,12,.748,True)
g.save('Cut_Wrapped')
