"""Park landscape, screened service roof and beyond-map buildings. Run once on the updated Ground library."""
import bpy as b, math,random,csv
from math import sin,cos,pi
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
assert 'KOD Ground' in b.data.collections and 'Park raised beds' not in b.data.collections
base=b.data.collections['KOD Ground']
def group(n):
 global col
 col=b.data.collections.new(n);base.children.link(col)
group('Park raised beds')
rng=random.Random(584)
mats=[]
def mat(n,h,metal=0,rough=.45,em=0):
 m=b.data.materials.new('P13 '+n);m.use_nodes=True
 p=m.node_tree.nodes['Principled BSDF'];rgb=tuple((c/255)**2.2 for c in bytes.fromhex(h))+(1,)
 m.diffuse_color=rgb;p.inputs['Base Color'].default_value=rgb;p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if em:
  p.inputs['Emission Color'].default_value=(1,.637,.286,1)
  fc=p.inputs['Emission Strength'].driver_add('default_value');d=fc.driver;v=d.variables.new();v.name='x';v.type='SINGLE_PROP';v.targets[0].id=s.objects['CTRL Ground'];v.targets[0].data_path='["Night"]';d.expression=str(em)+'*x'
 mats.append(m);return len(mats)-1
basalt=mat('Grain','706d64',.02,.72);sand=mat('Sand','c6bca9',0,.64);stone=mat('Stone','a39886');soil=mat('Peat','45352a')
oak=mat('Oiled ash','9e663c');nut=mat('Seasoned ash','86532d');bronze=mat('Fascia','736556',.67)
ink=mat('Shadow','293133',.24);tin=mat('Dull zinc','878d8d',.53);rim=mat('Satin rail','b6b4a8',.42)
leaf=[mat('Hedge '+str(i),h,0,.75) for i,h in enumerate(['48623c','567635','759743','396339','879645','365227'])]
brick=mat('Rust','ac5943');light=mat('Night strip','b9a88c',.1,.4,2.35)
v=[];f=[];k=[]
def geom(points,faces,m):
 o=len(v);v.extend(points);f.extend([tuple(o+j for j in a) for a in faces]);k.extend([m]*len(faces))
def box(x,y,z,w,d,h,m):
 geom([(x+i*w/2,y+j*d/2,z+t*h/2) for t in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def disk(x,y,z,r,h,m,n=24):
 geom([(x+r*cos(2*pi*j/n),y+r*sin(2*pi*j/n),z+t*h/2) for t in [-1,1] for j in range(n)],[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)],m)
def mesh(name):
 me=b.data.meshes.new('P13 '+name);me.from_pydata(v,[],f)
 palette=sorted(set(k))
 for i in palette:me.materials.append(mats[i])
 me.polygons.foreach_set('material_index',[palette.index(j) for j in k])
 v.clear();f.clear();k.clear()
 return me
def obj(name,me,x=0,y=0,z=0,angle=0):
 o=b.data.objects.new('P13 '+name,me);col.objects.link(o);o.location=(x,y,z);o.rotation_euler.z=angle;return o
seats=[]
for kind in range(3):
 box(0,.14,.204,5.46,1.31,.375,basalt)
 box(0,.14,.38,5.52,1.34,.073,soil)
 box(0,.14,.052,5.4,1.29,.104,ink)
 for i in [-1,1]:
  box(i*2.679,.14,.25,.19,1.36,.368,sand)
  for j in range(6):
   box((j-2.5)*.92,.14+i*.628,.26,.911,.137,.339,[stone,sand,basalt][kind])
   box((j-2.5)*.92,.14+i*.637,.437,.914,.155,.047,sand)
 for i in [-1,1]:
  box(i*1.593,-.693,.198,.094,.358,.398,bronze)
  box(i*1.593,-.67,.042,.24,.404,.058,ink)
  box(i*1.593,-.697,.386,.098,.574,.084,ink)
 for j in range(7):
  box(0,-.978+j*.077,.445,3.768,.069,.052,oak if j%3 else nut)
 box(0,-.864,.365,3.092,.015,.029,light)
 for i in range(380):
  x=rng.uniform(-2.5,2.5);y=rng.uniform(-.31,.58)
  h=rng.uniform(.103,.31)+sin(21*x)*.022+kind*.06;z=.42
  a=rng.uniform(0,pi*2);dx=.113*cos(a);dy=.113*sin(a)
  m=rng.choice(leaf)
  geom([(x-dx,y-dy,z),(x+.58*dy,y-.58*dx,z+h*.63),(x+dx,y+dy,z+h),(x-.68*dy,y+.68*dx,z+h*.81),(x,y,z+h*.8)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],m)
 seats.append(mesh('Planter '+str(kind)))
canopy=[me for me in b.data.meshes if me.name.startswith('High canopy')]
assert len(canopy)==4
for i,r in enumerate(list(csv.reader((R/'Placement.csv').open()))[1:]):
 x,y,vert,tree=map(int,r);a=pi*.5*vert+(i%2)*pi
 obj('Garden seat',seats[i%3],x,y,0,a)
 if tree:
  o=obj('Court tree',canopy[i%4],x-.14*sin(a),y+.14*cos(a),.376,rng.random()*6)
  t=rng.uniform(.855,1.24);o.scale=(t,t,t)
group('A roof mechanical')
# Twelve service bays with grilles in front of the original steel housing.
for i in [-1,1]:
 for orient in [0,1]:
  x,y,w,d=(-12,-23+i*6.133,14.24,.17) if not orient else (-12+i*7.134,-23,.17,12.24)
  box(x,y,74.26,w,d,3.52,ink)
  for j in range(18):
   box(x if not orient else x+i*.09,y+i*.09 if not orient else y,72.63+j*.189,w,d,.079,tin if j%4 else rim)
  for j in range(7):
   box(x+(j-3)*2.29 if not orient else x+.166*i,y+.166*i if not orient else y+(j-3)*1.96,74.26,.088,.088,3.51,bronze)
for i in [-1,1]:
 for x in [-15.37,-8.63]:
  box(x,-23+i*5.91,76.49,6.791,.115,.28,ink)
  box(x,-23+i*5.91,76.62,6.822,.16,.054,tin)
 box(-12+i*6.883,-23,76.49,.144,12,.28,ink)
 box(-12+i*6.883,-23,76.641,.159,12.1,.046,tin)
for x in [-16.61,-13.49,-10.51,-7.39]:
 for y in [-26.25,-23.,-19.75]:
  box(x,y,76.44,2.69,2.61,.18,ink)
  box(x,y,76.82,2.505,2.455,.692,tin)
  disk(x,y,77.191,1.042,.066,basalt);disk(x,y,77.234,.939,.037,ink);disk(x,y,77.273,.185,.083,tin)
  for j in range(-6,7):
   box(x+.134*j,y,77.295,.024,math.sqrt(1-(.134*j)**2)*1.898,.026,tin)
for y in [-34.1,-12.427]:
 for j in [-1,1]:
  box(-12,y+j*.103,72.35,23.71,.139,.157,rim)
  box(-24.34,y,72.36,1.86,1.147,.356,tin)
 for i in range(9):box(-23+i*2.73,y,72.158,.155,.74,.31,ink)
for x in [-25.7,1.7]:
 for j in range(5):box(x,-29+2.1*j,72.233,1.497,1.7,.465,basalt)
obj('A HVAC',mesh('Service equipment'))
# Two non-playable bands of low-cost massing set beyond the map edge.
group('Outer skyline beyond 225x175')
glass=mat('Distant cool grey','80909b',.2);clad=mat('Distant pale','a8abac');haze=mat('Distant shadow','626e73');yellow=mat('Evening windows','79868c',0,.45,.65)
for t in range(8):
 w=.5*rng.randrange(43,67);d=.5*rng.randrange(31,64)
 floors=[7,14,9,22,11,6,17,8][t];hh=3.24*floors
 box(0,0,hh/2,w-.11,d-.11,hh,glass)
 box(0,0,hh+1.24,w*.6,d*.52,2.47,clad)
 for j in range(floors):
  z=3.24*(j+1)
  box(0,0,z-.38,w,d,.76,clad if t%3 else haze)
  for i in [-1,1]:
   for r in range(-3,4):
    m=yellow if rng.random()<.122 else haze
    box(w*r*.133,i*d*.5,z-1.707,w*.097,.067,1.665,m)
    box(i*w*.5,d*r*.133,z-1.707,.067,d*.097,1.665,m)
 me=mesh('Boundary '+str(t))
 for side in range(4):
  u=(t-3.5)*66+rng.uniform(-9,9)
  x,y=[(u,-221),(u,219),(263,.79*u),(-269,.79*u)][side]
  obj('Outside',me,x,y)
  obj('Outside',me,x*1.35+32,y*1.37-19,0,pi*.5)
box(0,0,-.355,1430,1250,.24,basalt)
obj('Background ground',mesh('Apron'))
b.context.preferences.filepaths.save_version=0
b.context.view_layer.update()
print('Finished',len(s.objects),flush=True)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=False)
