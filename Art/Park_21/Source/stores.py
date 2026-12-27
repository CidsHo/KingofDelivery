# Re-use the full fragrance suite and remount the full-depth travel-goods desk as a short boutique.
C=collection('Windows')
with b.data.libraries.load(str(R.parent/'Park_08/C04/C04.blend'),link=False) as (lib,d):d.collections=['C04']
isle=d.collections[0];C.children.link(isle)
ctrl=b.data.objects['C04 Root'];ctrl.location=(4,-44,0);ctrl.rotation_euler.z=-pi/2
if 'Closed' in ctrl:ctrl['Closed']=0.
for o in isle.all_objects:
 if o.type=='LIGHT':o.visible_glossy=False
# An independent front instead of compressing the original travel goods shop along one axis
src=collect(R.parent/'Park_08/C03/C03.blend',['C03 | 33 Wrap desk','C03 | 30 Window displays'])
b.context.view_layer.update()
stock('C03 back',src['C03 | 33 Wrap desk'],(-.195,-52,.006),pi/2)
stock('C03 windows',src['C03 | 30 Window displays'],(-4.13,-52,.006),pi/2)
sealwall(-7.92,-52,-7.92,-44,0,4.98,wood)
sealwall(-7.94,-44.097,-4.06,-44.097,0,5.06,bronze)
span(wood,-7.89,-4.12,-52,-44,.003,.007)
for y in [-51.967,-49.493,-46.507,-44.058]:
 box(gold,-4.071,y,1.846,.131,.062,3.692)
for y,Y in [(-51.97,-49.49),(-46.51,-44.058)]:
 plane(pane,(-4.073,y),(-4.073,Y),.086,3.633)
 box(bronze,-4.059,(y+Y)*.5,.061,.19,Y-y,.123)
box(bronze,-4.153,-48,4.413,.233,7.964,1.509)
sign('C03',(-4.031,-48,4.201),4.737,.799,pi/2,.56)
box(sea,3.973,-48,4.497,.105,7.963,1.057)
sign('C04',(3.917,-48,4.382),4.509,.799,-pi/2,.6)
for x in [-4.126,4.026]:box(led,x,-48,3.691,.158,7.956,.043)
for x in [-5.007,-6.682]:
 for y in [-50.627,-48.084,-45.314]:
  cyl(dark,x,y,4.016,.092,1.202,18)
  cyl(lit,x,y,4.009,.076,.012)
  path_light((x,y,3.945),1.56,103,nt=.92)
for x in [-6.3,-4.49]:
 box(black,x,-48,4.947,.072,7.944,.039)
path_light((3.489,-46.72,4.422),2.61,210,nt=.89)
for y in [-42.6,-38.64]:
 for x in [-5.434,.077,7.76,10.61]:
  if y> -40 and .1<x<5.56:continue
  box(led,x,y,5.161,1.375,.064,.035)
  path_light((x,y,5.04),2.82,208,nt=.88)
# Existing stock appears both in the boutique and in the outward displays.
one=next(i for i in src['C03 | 30 Window displays'] if i.name.startswith('C03 Spinner Burnished ABS'))
v=centre(one);stock('C03 street',[one],(-5.052-v.x,-52.51-v.y,.746-.535))
serum=[mat('Glaze '+n,h,.24,.24) for n,h in [('amber','af5a24'),('milk','f0dfc2'),('juniper','33615a')]]
for j,x in enumerate([7.18,8.556]):
 for i in range(3):
  h=[.209,.277,.163][i];Z=.746 if j==0 else .578
  q=x+(i-1)*.125;r=-52.48+(i%2)*.067
  cyl(serum[(i+j)%3],q,r,Z,.057,h,28)
  cyl(white,q,r,Z+.065,.0577,.085,28)
  cyl(gold,q,r,Z+h,.033,.039,20)
  cyl(dark,q,r,Z+h+.04,.011,.026,12)
  box(dark,q,r-.022,Z+h+.068,.019,.073,.013)
# A second visible piece of casework addresses the northbound aisle around the stair.
sealwall(11.787,-44,11.787,-36,0,5.18,stone)
sealwall(8.036,-36.006,11.856,-36.006,0,5.208,stone)
for x in [-6.172,7.932]:
 box(gold,x,-43.93,2.621,1.556,.053,3.164)
 sign('Journey' if x<0 else 'Scent',(x,-43.888,2.621),1.5,3.09,pi,.642)
for i in range(8):
 box(gold,10.95,-41.52+i*.48,.178,.54,.083,.154)
box(white,10.936,-39.84,.352,.694,3.996,.26)
for i in range(20):box(wood,10.944,-41.718+i*.197,.487,.687,.176,.044)
done('G • Store displays and seating',.004)
C=collection('Tenants')
# Merchandise is taken from the *same* source meshes as upper-floor stores in the current mall.
g=collect(R/'Scenes/Mall.blend',['Fashion | 31 Walls','Fashion | 33 Floor display','Sport | 31 Walls','Sport | 33 Floor display','Tech 12 Repair','Tech 11 Accessories','Salon 11 Styling','Salon 12 Backwash'])
b.context.view_layer.update()
def subset(key,fn):return [o for o in g[key] if fn(*centre(o))]
for n,(code,lo,hi,m) in enumerate([('201',-15.84,-11.44,wood),('202',-11.44,-7.04,sea),('203',-7.04,-2.65,copper),('204',-2.65,1.632,teal)]):
 mid=(lo+hi)/2;w=hi-lo
 sealwall(lo,-41.865,hi,-41.865,6,4.13,white)
 sealwall(lo,-41.855,lo,-38.717,6,4.13,white)
 box(m,mid,-38.717,9.652,w,.258,.987)
 sign(code,(mid,-38.581,9.637),w-.55,.676,pi,.76)
 for i in [-1,1]:
  x=mid+i*(w*.5-.109)
  box(m,x,-38.806,7.663,.177,.364,3.326)
  box(gold,x,-38.61,7.673,.027,.041,3.302)
  box(led,x,-40.197,9.959,.025,2.938,.027)
  plane(pane,(x,-38.772),(x-i*.611,-38.772),6.083,9.106)
 box(lit,mid,-38.774,9.147,w-.293,.105,.041)
 box(lime if n in (0,2) else pave,mid,-40.32,6.002,w-.09,3.102,.006)
 for i in [-1,1]:
  box(dark,mid+i*.971,-40.185,9.949,.106,2.406,.054)
  for j in range(3):
   cyl(m,mid+i*.971,-41.117+j*.934,9.746,.078,.181)
   cyl(led,mid+i*.971,-41.117+j*.934,9.743,.058,.009)
  path_light((mid+i*.971,-40.091,9.682),1.35,111,color=(1,.927,.824) if n in (1,3) else (1,.772,.57))
 if n in (0,1):
  typ=['Fashion','Sport'][n]
  items=subset(typ+' | 31 Walls',lambda x,y,z:x<1.25)
  # x -> +Y, y -> -X. Align a 3.80 m merchandising wall at the back.
  stock(code+' hanging',items,(mid+4.02,-41.889,6.007),pi/2)
  if n==0:
   forms=subset('Fashion | 33 Floor display',lambda x,y,z:1.48<x<2.8 and 2.87<y<4.29)
   stock('201 form',forms,(lo+.99-2.093,-39.709-3.618,6.008))
  else:
   forms=subset('Sport | 33 Floor display',lambda x,y,z:1.48<x<2.8 and 2.48<y<4.62)
   stock('202 form',forms,(lo+.858-2.178,-39.913-3.625,6.007))
  box(m,hi-.695,-39.694,6.448,.825,1.112,.879)
  box(stone,hi-.695,-39.694,6.921,.869,1.14,.074)
  box(black,hi-.695,-39.664,7.028,.216,.118,.15)
 if n==2:
  # A single styling and backwash station, with a clear central booking bay.
  stock('203 mirror',subset('Salon 11 Styling',lambda x,y,z:x<3.04 and y<3.117),(lo+.027,-42.241,6.007))
  stock('203 wash',subset('Salon 12 Backwash',lambda x,y,z:x<2.35),(hi-2.283,-47.298,6.007))
 if n==3:
  stock('204 devices',subset('Tech 12 Repair',lambda x,y,z:x<2.25),(lo+1.041,-47.343,6.007))
  stock('204 accessories',subset('Tech 11 Accessories',lambda x,y,z:x<1.25 and y<3.373),(lo+.02,-42.558,6.007))
  box(teal,hi-.751,-39.426,6.492,1.176,.673,.97)
  box(white,hi-.751,-39.426,6.996,1.225,.701,.05)
  box(black,hi-.691,-39.398,7.091,.27,.162,.142)
done('L2 • Four fitted bays',.004)

