"""Retain plazas and route offsets. Layered foliage, canopy litter, shallow water and wear."""
groupname('Softscape')
origin=(0,0,0)
# Scattered maple-like dry leaves, folded ribs and a curved petiole kept at the ground pivot.
for variant in range(5):
 ink=palette[[1,3,6,8,10][variant]]
 L=U(.075,.129);w=U(.019,.041)
 for i in range(7):
  a=i/7;f=(i+1)/7
  for signum in [-1,1]:
   F(ink,[(0,a*L,.002+sin(pi*a)*.013),(signum*w*sin(pi*a),a*L,.003+U(.0008,.006)),(signum*w*sin(pi*f),f*L,.004+U(.001,.007)),(0,f*L,.002+sin(pi*f)*.013)])
 rod(bronze,(0,-.026,.002),(0,.022,.007),.0012,4)
 stock('Leaf '+str(variant))
def scatter(x,y,z,r,n):
 for j in range(n):
  a=U(0,tau);d=U(.03,r)
  use('Leaf '+str(random.randrange(5)),x+d*cos(a),y+d*sin(a),z+.0015*(j%3),U(0,tau),U(.55,1.37))
for p in [(-106.51,11.615),(-108.78,19.979),(-109.598,13.003),(-109.231,17.31),(-7.19,-108.178),(-18.77,-106.52),(-11.086,-110.51),(-32.053,-108.06),(-30.62,74.026),(126.695,-13.762),(121.563,-14.814),(113.571,-15.385),(116.421,-17.886),(125.671,-4.731),(-58.36,71.867),(-55.343,73.536),(-62.331,73.313),(-7.262,69.788),(134.61,1.843),(140.832,2.006),(-142.54,-44.517),(-73.252,-95.462),(-121.47,-106)]:
 scatter(*p,.015,U(.712,1.672),random.randint(13,33))
for o in old[:]:
 if o.name.startswith('Vessel'):
  x,y,z=o.location[:];sc=o.scale.x
  old.remove(o);toss(o)
  if z>.64:continue
  if -113<x<-106 and 8<y<21:
   flowers(x,y,.008,min(sc,1.12),random.choice([0,1,1,2]))
  else:
   idx=pick([1,2,2,2]);use('potted_plant_0'+str(idx),x,y,z+.006,U(0,tau),sc*(.931 if idx==1 else 1.337))
  continue
# The original angular hedges in Edge were replaced exactly once at shell assembly.
for j,(n,x,y,zc,z,width)in enumerate(read('Hedges')):
 use('shrub_02_'+str(j%4),x-.486,y+.031,z-.003,U(0,tau),(.698,.493,.401))
 use('shrub_02_'+str((j+1)%4),x+.458,y-.015,z-.003,U(0,tau),(.67,.511,.428))
 if j%2==0:
  use('periwinkle_plant_'+str(j%5),x+U(-.17,.24),y-.297,z,U(0,tau),U(.81,1.25))
# Plant troughs clustered along real paths. Low bedding at the front, tall stems to the rear.
for cx,cy,w,d,z in [(112.45,-6.476,1.886,16.451,.44),(138.7,-40,5.832,22.158,.44),(-50,78.9,10.21,3.812,.441),(-10.71,82.43,4.213,9.63,.44),(54.68,76.596,8.614,4.194,.442),(-113.066,3.829,10,2.191,.143),(-121.871,-29.049,2.4,11,.143),(-26.4,-112.411,4.983,6.337,.444),(2.64,-112.411,4.983,6.337,.444),(-41.03,90.72,2.214,17.077,.444),(24.638,-53.791,14.352,3.253,.441),(49.747,-23.398,9.758,2.828,.441)]:
 count=max(4,int(max(w,d)*2.36))
 for j in range(count):
  X=cx+U(-.422,.422)*(w-.7);Y=cy+U(-.422,.422)*(d-.7)
  if j%4==1:
   use('shrub_02_'+str(j%3),X,Y,z-.02,U(0,tau),U(.285,.658))
  else:
   use(pick(['periwinkle_plant_0','grass_medium_01_0','flower_heliophila_2','shrub_03_1']),X,Y,z-.02,U(0,tau),U(.809,1.52))
# Small independent crowned roses. Clusters bend away from the wall with no grid spacing.
for variant,paint in enumerate(['ffe0b3','bb463e','e88d89','fff4ed']):
 m=mat('Rose '+paint,paint,.58);accent=mat('Outer petal '+paint,paint,.71)
 for r,count in enumerate([5,7,10]):
  for j in range(count):
   a=tau*j/count+r*.71+U(-.183,.186)
   p=V((cos(a),sin(a),0));q=V((-sin(a),cos(a),0))
   vv=[]
   for h in range(5):
    t=h*.25
    for i in range(-2,3):
     b1=i*.5
     vv.append(p*(.004+.006*r+t*t*(.003+.0082*r)-b1*b1*.004)+q*(b1*(.005+.003*r+.009*t))+V((0,0,-.021+t*(.064-.009*r)-.003*b1*b1+.003*sin(i*.59+j))))
   F(m if j%3 else accent,vv,[(n,n+1,n+6,n+5)for n in range(20)if n%5<4])
 stock('Rose '+str(variant))
for x,y,nz,qty,idx in [(-109.15,11.782,.017,26,2),(-109.027,18.711,.017,37,1),(-109.447,19.757,.017,20,0),(-109.783,13.078,.865,22,3),(-109.845,17.478,.872,21,2)]:
 base=.451 if nz<.1 else .216;r=.225 if nz<.1 else .134
 lathe(metal,x,y,[(nz,r*.71),(nz+base*.921,r),(nz+base*.936,r*1.061),(nz+base,r*1.067),(nz+base,r),(nz+base*.89,r*.969)])
 cyl(green,x,y,base*.892+nz,r*.951,.011)
 for j in range(qty):
  a=U(0,tau);u=U(.038,.318 if nz<.1 else .213);X=x+u*cos(a);Y=y+u*sin(a);H=nz+base+U(.22,.537)-.24*u
  rod(green,(x+.41*u*cos(a),y+.41*u*sin(a),nz+base*.86),(X,Y,H),.0041,5)
  use('Rose '+str(idx if j%6 else (idx+1)%4),X,Y,H,U(0,tau),U(.814,1.43),(U(-.54,.54),U(-.561,.561)))
  for signum in [-1,1]:
   t=V((signum*.056*cos(a),signum*.056*sin(a),.059));p=V((X-.18*u*cos(a),Y-.18*u*sin(a),H-.135))
   v=V((-.02*sin(a),.02*cos(a),.008))
   F(palette[6] if j%2 else green,[p,p+t*.49+v,p+t,p+t*.57-v,p+t*.58+V((0,0,.019))],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
use('watering_can_metal_01',-109.62,12.121,.014,-.285,1.24)
emit('Market bouquets')
# Water reflects pergola rafters and contains real world-sized ripples.
water=source('Reflecting pool');tree=water.node_tree;N=tree.nodes.new;L=tree.links.new
p=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
p.inputs['Roughness'].default_value=.135;p.inputs['Metallic'].default_value=.634
noise=N('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=7.867;noise.inputs['Detail'].default_value=3.02
L(N('ShaderNodeNewGeometry').outputs[0],noise.inputs[0])
bn=N('ShaderNodeBump');bn.inputs['Distance'].default_value=.021;bn.inputs['Strength'].default_value=.51;L(noise.outputs[0],bn.inputs['Height']);L(bn.outputs[0],p.inputs['Normal'])
for y in [-15.239,-12.52,-10.872,-9.371,-6.095,-4.3,-1.74,1.778]:
 for j in range(8):
  x=U(115.697,117.363)
  use('Leaf '+str(random.randrange(5)),x,y+U(-.463,.564),.3954,U(0,tau),.975)
u=0
for o in old:
 if o.name.startswith('Coffee table'):
  if u%2==0:use('Takeout '+str(u%3),o.location.x-.251,o.location.y+.102,.759,pi*.51)
  use('office_notepads_4',o.location.x+.132,o.location.y-.196,.763,U(0,tau))
  u+=1
