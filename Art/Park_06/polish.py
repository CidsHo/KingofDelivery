"""P06 final fit corrections and lift directory. Apply once to the first build."""
import bpy as b,math,json,random,sys
from pathlib import Path
R=Path(__file__).resolve().parent;s=b.context.scene
assert not s.get('P06_final')
s['P06_final']=True
Z=46.8
ink=b.data.materials['P06 Basalt'];brass=b.data.materials['P06 Anodised champagne'];sage=b.data.materials['P06 Celadon'];white=b.data.materials['P06 Ivory'];red=b.data.materials['P04 rust'];scuff=b.data.materials['P06 Shoe rubber']
links=b.data.collections.new('P06 | Arrival directory');s.collection.children.link(links)
def block(n,x,y,z,w,d,h,mat,bev=0):
 me=b.data.meshes.new(n)
 me.from_pydata([(i*w/2,j*d/2,k*h/2) for k in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 me.materials.append(mat);o=b.data.objects.new(n,me);links.objects.link(o);o.location=(x,y,z+Z)
 if bev:
  md=o.modifiers.new('Edge','BEVEL');md.width=bev;md.segments=2
 return o
for o in list(s.objects):
 if o.users_collection[0].name.startswith('P06 Pantry | 10 | Second stool'):o.location.x-=.14
 if o.name.startswith('Asplenium'):
  for v in o.data.vertices:
   v.co.x=max(-10.867,min(-4.94,o.location.x+v.co.x))-o.location.x
   v.co.y=max(-31.31,min(-30.094,o.location.y+v.co.y))-o.location.y
 if o.type=='FONT' and o.name.startswith('P06 label'):
  if o.location.y>=-28:
   o.data.size*=1.84 if o.name.endswith('zh') else 1.72
   if o.name.endswith('zh'):o.location.z+=.008
  else:o.data.size*=1.53
 if o.name.startswith(('Sign plate','Room number')) and '1207' in o.users_collection[0].name and o.location.y<-.08:
  o.location.y-=.053
 if o.name.startswith('Meeting small backing') or (o.name.startswith('P06 label dir.meeting') and o.location.y<-30):
  o.location.y=-31.91;o.location.x-=.031
 if o.name.startswith('Reeded timber') and o.location.x< -11. and o.location.y< -33.:
  o.rotation_euler.z=0.
# A physically separate directory on the lift wall. Face north (local right points west).
font=next(o.data.font for o in s.objects if o.name.startswith('P06 label'))
labels=json.loads((R/'Strings.json').read_text())
def word(key,lang,x,z,size,mat):
 d=b.data.curves.new('Data '+key,'FONT');d.body=labels[key][lang];d.font=font;d.align_x='CENTER';d.align_y='CENTER';d.size=size;d.resolution_u=4;d.materials.append(mat)
 o=b.data.objects.new('P06 directory',d);links.objects.link(o);o.location=x,-27.823,Z+z;o.rotation_euler=(math.pi/2,0,math.pi);o['Key']=key
block('Directory frame',-10,-27.886,1.555,1.106,.072,1.355,brass,.013)
block('Directory',-10,-27.843,1.555,1.069,.025,1.316,ink,.009)
word('floor.number',0,-9.748,1.961,.531,white)
for i,label in enumerate(['dir.studio','dir.meeting','dir.east','dir.pantry']):
 z=1.701-i*.203
 block('Panel seam',-10,-27.826,z,.956,.005,.006,brass)
 word(label,0,-9.808,z-.097,.111,white)
 if labels[label][1]:word(label,1,-10.238,z-.097,.082,white)
for i in range(4):
 block('Plan inset',-10.073-i*.097,-27.828,2.026,.087,.005,.158,sage if i!=3 else brass)
block('Plan return',-10.235,-27.828,1.895,.424,.005,.054,white)
block('Plan core',-10.411,-27.828,1.989,.05,.005,.222,white)
# Flush emergency cabinet across from the tower directory. Separate fronts and hardware.
block('Hose recess',-14,-27.888,1.22,.785,.069,1.501,ink,.006)
for z,h in [(1.414,1.096),(.674,.347)]:
 block('Enamel panel',-14,-27.842,z,.752,.04,h,red,.005)
 block('Service pull',-14.306,-27.801,z,.023,.056,.127,brass,.005)
block('Hose inspection port',-13.956,-27.815,1.46,.415,.02,.565,ink,.009)
for i in range(3):
 block('Louvre',-13.975,-27.815,.684+i*.029,.395,.021,.013,ink,.003)
block('Latch',-13.687,-27.821,1.574,.055,.025,.045,brass)
for sign in [-1,1]:
 x=-12+sign*1.012
 block('Opening jamb',x,-27.924,1.13,.049,.237,2.26,ink,.005)
 block('Corner strip',x,-27.8,1.13,.018,.014,2.26,brass)
 block('Skirting',-12+2*sign,-27.89,.057,1.928,.026,.109,ink)
g=random.Random(65)
for n in range(30):
 x=g.choice([-10.79,-13.19,-14.58,-9.6])+g.uniform(-.107,.107)
 o=block('Abrasion',x,-27.899, g.uniform(.15,.325),g.uniform(.011,.131),.0017,g.uniform(.001,.006),scuff)
 o.rotation_euler.y=g.uniform(-.22,.22)
s.camera=s.objects['P06 East'];s.frame_set(600)
b.context.preferences.filepaths.save_version=0
print('STOOLS',[(o.name,round(o.location.x,3)) for o in s.objects if 'Second stool' in o.users_collection[0].name and o.name.startswith('Seat')],flush=True)
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=True)
