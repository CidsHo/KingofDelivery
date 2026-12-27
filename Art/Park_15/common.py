"""Finishes, corner guards, door hardware, replaceable sign faces and switchback stair."""
rng=random.Random(1473)
U=rng.uniform
s.cycles.samples=18;s.view_settings.exposure=-.30
def block(a,c,u,v,z,h,k):box((a+u)/2,(c+v)/2,z+h*.5,u-a,v-c,h,k)
def islands(rect,pits,z,thick,ma):
 for a,c,u,v in clip([rect],pits):block(a,c,u,v,z-thick,thick,ma)
def line(x,y,a,c,z,w,m):beam(x,y,z,a,c,z,w,.0016,m)
def paint(x,y,z,theta,scale,ma):
 def B(a,c,u,v,w):
  def pt(i,j):return x+scale*(i*cos(theta)-j*sin(theta)),y+scale*(i*sin(theta)+j*cos(theta))
  beam(*pt(a,c),z,*pt(u,v),z,scale*w,.0017,ma)
 B(-.68,0,.51,0,.12)
 for i in [-1,1]:B(.62,0,.015,.359*i,.122)
def stain_mat(n,col):
 m=mat(n,col,.72,0,17);nodes=m.node_tree.nodes;link=m.node_tree.links.new
 pos=nodes.new('ShaderNodeTexCoord');tex=nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=1.19;tex.inputs['Detail'].default_value=6
 link(pos.outputs['Object'],tex.inputs[0])
 ramp=nodes.new('ShaderNodeValToRGB')
 for a,k in zip(ramp.color_ramp.elements,[.38,.645]):a.position=k
 link(tex.outputs[0],ramp.inputs[0])
 p=nodes['Principled BSDF'];link(ramp.outputs[0],p.inputs['Roughness'])
 return m
palette={n:mat(n,h,.4,.18,12) for n,h in dict(clay='af5333',pine='294e44',blue='28506e',leaf='688459',walnut='623e2f',wine='75383b').items()}
wall=mat('Eggshell','d8d4c5',.68,0,24);basalt=mat('Lava stone','444440',.62,.12,8,tile=.81)
slate=mat('Honed limestone','aca496',.32,.16,18,tile=1.216)
ceilmat=mat('Aluminium sheet','cec9bb',.59,.27,95)
cham=mat('Patinated bronze','91663f',.354,.67,-16)
blackwood=mat('Oak smoked','49362d',.395,.06,-2.35)
pore=stain_mat('Cast in place','968f82');epoxy=stain_mat('Resin','777975')
tape=mat('Marking','e0d8b8',.54,.07,75);rust=mat('Iron oxide','924c34',.52,.53,22)
copper=mat('Fire main','973935',.34,.42,17)
char=mat('Grey textile','344043',.9,0,113)
smoke=mat('Shopfront','9bada7',.105,.44,glass=.90)
acrylic=mat('Frosted','c3d6c5',.25,.24,glass=.3)
rubber=mat('Sole marks','60594d',.72,.02,37)
warmlight=mat('Amber cove','ffe4b7',.34,0,0,('Service','4.7*u'))
ice=mat('Tube','e0f0ff',.34,0,0,('Service','5.3*u'))
paper=mat('Kraft cardboard','b18a5d',.69,0,71);ivory=mat('Paper bag','e7deca',.66,0,27)
def scars(x,y,z,n,width=1.4):
 for j in range(n):
  a=x+U(-width,width);c=y+U(-width,width)
  box(a,c,z+.0016,U(.016,.179),U(.001,.007),.0008,rng.choice((rubber,cream,pore)),U(-1.8,1.8))
def crate(x,y,z,w=.5,d=.38,h=.36):
 box(x,y,z+h*.5,w,d,h,paper)
 box(x,y,z+h+.001,w+.001,.04,.002,ivory)
 for i in [-1,1]:
  box(x+i*w*.5,y,z+h*.86,.003,.041,h*.285,ivory)
  box(x+.075,y+i*d*.5,z+h*.51,.138,.0015,.075,ivory)
  for j in range(9):box(x+.027+j*.009,y+i*(d*.5+.001),z+h*.51,.002+.001*(j%3),.001,.042,steel)
def fixedsign(key,x,y,z,dx,dy,w=2.8,h=.64,ma=ink,size=.49):
 box(x,y,z,w if dy else .078,.078 if dy else w,h,ma)
 pair(key,x+.041*dx,y+.041*dy,z,(dx,dy),size,lit)
def badge(key,x,y,z,d):
 box(x,y,z,.065,.69,.765,ink)
 textface(key,'en',x+.035*d,y,z,(d,0),.875)
def overhead(key,x,y,z,dx,dy,w=3.3,size=.5):
 fixedsign(key,x,y,z,dx,dy,w,.694,ink,size)
 for k in [-1,1]:post(x+k*dy*w*.406,y+k*dx*w*.406,z+.298,.873,.014,steel)
def firebox(x,y,z,d=1):
 box(x,y,z+1.12,.165,.784,1.203,copper)
 box(x+d*.084,y,z+1.12,.017,.683,1.081,ink)
 for i in range(6):
  r=.22-i*.023
  for j in range(20):
   def p(t):return (x+d*.114,y+r*cos(t*pi/10),z+1.049+r*sin(t*pi/10))
   tube(p(j),p(j+1),.011,cream,5)
 box(x+d*.148,y,z+1.08,.021,.663,1.038,smoke)
 box(x+d*.158,y,z+1.46,.031,.687,.247,copper)
 pair('hydrant',x+d*.18,y,z+1.47,(d,0),.191)
 for i in (-1,1):box(x+d*.184,y+i*.28,z+.94,.049,.036,.162,zinc)
def elevator(x,y,z,label,display,closed=False):
 # Portal and cabin. The near face is at y, opening towards -Y.
 base=steel if closed else blackwood
 box(x,y+2.77,z+1.675,2.85,.11,3.35,steel)
 for k in [-1,1]:
  box(x+k*1.335,y+1.39,z+1.672,.13,2.78,3.342,steel)
  box(x+k*1.028,y,z+1.637,.668,.18,3.274,base)
  box(x+k*.724,y-.067,z+1.254,.081,.192,2.51,cham)
  box(x+k*.718,y+.153,z+1.244,.079,.279,2.49,zinc)
  box(x+k*1.203,y+1.449,z+1.276,.109,2.396,2.552,zinc)
  tube((x+k*1.059,y+.613,z+.889),(x+k*1.059,y+2.404,z+.889),.027,brass)
  if closed:box(x+k*.353,y+.066,z+1.259,.695,.037,2.518,zinc)
 for k in range(5):box(x,y+.033*k-.084,z+.004,1.39,.018,.008,zinc)
 box(x,y,z+2.88,1.456,.194,.768,base)
 box(x,y-.113,z+2.68,1.522,.057,.308,ink)
 textface(display,'en',x,y-.147,z+2.694,(0,-1),.422,pin)
 box(x+1.03,y-.105,z+1.09,.17,.036,.438,zinc)
 for i in [-1,1]:
  tube((x+1.03,y-.143,z+1.09+i*.082),(x+1.03,y-.121,z+1.09+i*.082),.049,gold,18)
  box(x+i*.562,y+2.691,z+1.283,1.113,.038,2.54,zinc)
 box(x,y+1.378,z+2.549,2.48,2.716,.113,steel)
 box(x,y+1.378,z+2.476,1.943,2.234,.038,glo)
 box(x,y+1.378,z+.003,2.39,2.608,.006,basalt)
 box(x-1.064,y+.676,z+1.481,.057,.375,1.143,ink)
 for i in range(6):
  for j in [-1,1]:tube((x-1.017,y+.676+j*.073,z+1.059+i*.129),(x-1.052,y+.676+j*.073,z+1.059+i*.129),.031,brass,12)
 if not closed:
  light(x,y+1.47,z+2.392,1.8,2.1,63)
  fixedsign(label,x,y-.123,z+3.101,0,-1,2.742,.42,steel,.309)
def flight(f):
 n,x,d,y,t,z,count,r,h,l=f
 group(n+' stair')
 a,c,j,k=pit(f);mid=z-count*h;end=z-2*count*h
 for i,(x1,x2,q,u) in enumerate(halfsteps(f)):
  o=(x1+x2)/2
  box(o,q,u-.126,r,1.962,.252,pore)
  box(o,q,u-.012,r-.002,1.934,.024,cream)
  for off in [.028,.053]:
   box(x1+math.copysign(off,x2-x1),q,u+.0015,.009,1.9,.003,brass if i%count==0 else deep)
 edge=x+d*count*r
 box(edge+d*l*.5,(y+t)*.5,mid-.104,l,4.122,.208,slate)
 for u in (y,t):
  up=u==y;start=z if up else end
  for rside in [-.897,.897]:
   for zz in [.163,.939]:
    tube((x,u+rside,start+zz),(edge,u+rside,mid+zz),.029 if zz>.25 else .018,zinc)
   for i in range(count):
    a1=(i+.56)/count;post(x*(1-a1)+edge*a1,u+rside,start+(mid-start)*a1-.18,1.11,.018,steel)
 for y1 in [c-.04,k+.04]:
  box((a+j)/2,y1,end+(z-end+2.78)*.5,j-a+.13,.094,z-end+2.78,wall)
  box((a+j)/2,y1,mid+1.,j-a,.115,.224,green)
 box(x+d*(count*r+l+.04),(y+t)*.5,(end+z+2.78)/2,.085,4.279,z-end+2.78,wall)
 if n!='Fire 2':box((a+j)/2,(y+t)*.5,z+2.844,j-a,4.25,.132,ceilmat)
 # Side protection at the heads. Keep both halves open on the intermediate floors.
 if n!='Fire 2':
  for y0 in [t-1,t+1]:post(x-d*.03,y0,z,1.155,.033,zinc)
  for i in range(15):post(x-d*.03,t-1+i/7,z,1.079,.019,steel)
  tube((x-d*.03,t-1,z+1.08),(x-d*.03,t+1,z+1.08),.041,oak)
 for q in ([mid+2.389] if n=='Fire 2' else [z+2.657,mid+2.389]):
  box(edge+d*.7,(y+t)/2,q,.171,2.734,.074,ice)
  light(edge+d*.57,(y+t)/2,q-.08,1.03,3.15,113)
 # Vertical service pipe and bend at the landing.
 for yy in [t-.77,y+.77]:
  xx=edge+d*(l-.171)
  post(xx,yy,end,z-end+2.69,.054,copper)
  for i in range(6):post(xx,yy,end+.42+i*.93,.08,.074,rust)
 if n!='Fire 2':fixedsign('escape' if n=='Street' else 'stairs',x-.094*d,(y+t)/2,z+2.42,-d,0,3.44,.433,green,.329)
 fixedsign('stairs',x-.094*d,(y+t)/2,end+2.42,-d,0,3.44,.433,green,.329)
 flush(n+' steps',.004)
