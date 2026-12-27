for o in list(S.objects):
 if o.type=='FONT' and o.name.startswith('Data | 12'):
  x,y,z=o.location
  plate('Bay'+o.data.body[-2:],x*100,y*100+1.7,157,47.4,23.2,0)
  D.objects.remove(o,do_unlink=True)
 elif o.name.startswith('Blank '):D.objects.remove(o,do_unlink=True)
# Custom leaf with the master origin directly on the hinge.
new='SM_KOD_A11_InsetLeaf_v01'
me=lib['SM_KOD_A12_DoorLeaf_v01'].copy();me.name=new
for v in me.vertices:v.co=(v.co.x*89.2/90,v.co.y-.04,v.co.z*213.5/214)
put(assets,new,me,(0,0,-4680))
for h in hinges.values():
 for o in h.children:
  if 'DoorLeaf' in o.name:o.data=me;o.name=new;o.scale=(1,1,1);o.location=(0,0,.009)
# Thin wall protection and a few localized trolley scuffs.
for x in [-1470,-935]:area(shell,(x,-2680,270),24)
for x in [-1470,-940]:area(shell,(x,-2130,266),22)
for x in [-1230,-1160]:area(shell,(x,-2440,267),29)
for j,x in enumerate([-920,-721,-340,60,423]):
 reuse('SM_KOD_A11_Scuff_v01',x,-2998.25,19+7*(j%3),180).scale.x=.45+.17*j
for y in [-2800,-2700,-2600,-2500,-2400,-2300,-2200,-2100]:
 if y>=-2600:reuse('Skirt100',-1498,y,0,90)
for x in [-1500,-1400,-1100,-1000]:reuse('Skirt100',x,-2800,0)
for x in [-1300,-1100]:
 box(shell,'Portal edge',x,-2805,0,1,10,220,'plaster')
# Suppress the constant glowing end-cap of P0 at night.
for o in cap.objects:
 if 'CapWindow' in o.name:
  for slot in o.material_slots:
   if 'Light' in slot.material.name:slot.material=D.materials['P05 P04 glow A12_Hall']
for m in D.materials:
 if m.name.startswith('P05 Distant'):m.cycles.emission_sampling='NONE'
cam('Front',(516,-2980,153),(491,-2805,115),18)
cam('EyeDoor',(411,-2970,153),(505,-2805,144),25)
eye=cam('Facing',(-1200,-2740,153),(-1200,-2000,153),21);eye.name='Eye | 1'
cam('TeaFront',(-1114,-3325,153),(-1390,-3350,129),21)
# Reconstructed ground-floor camera study, separate from the 12F production modules.
def L(n,x,y,z,w,d,h,m,be=.15):return box(lobby,n,x,y,z-4680,w,d,h,m,be)
for r in rows(A/'Park_02/Route/Lobby.csv')[:2]:
 def ground(t):return [float(r['World'+t+q+'_cm'])-(4680 if q=='Z' else 0) for q in 'XYZ']
 cam(r['Shot'],ground(''),ground('Target'),float(r['Lens_mm']),float(r['ShiftY']))
L('Slab',-1200,-2800,-12,1400,1600,11,'joint')
for i in range(14):
 for j in range(16):L('Tile',-1850+i*100,-3550+j*100,-1,99.8,99.8,1,'M_A12_Tile',.04)
L('Ceiling',-1200,-2800,520,1400,1600,10,'tile')
L('Back',-1200,-1995,0,1400,10,520,'plaster')
L('Stone',-1200,-2003,0,600,6,248,'green')
L('Walnut',-1200,-2003,248,600,6,270,'walnut')
for x in (-1346,-1054):
 reuse('LiftFrame',x-90,-2010,-4680,0,lobby)
 for j in (-75.75,.2):reuse('LiftLeaf',x+j,-2010,-4679.46,0,lobby)
reuse('CallPanel',-1208,-2011,-4577,0,lobby)
for x in [-1895,-505]:
 L('Wall',x,-2800,0,10,1600,520,'plaster')
for x in [-1507,-893]:
 L('Pier',x,-2310,0,20,625,510,'walnut');L('Pier trim',x,-2623,0,21,3,518,'steel')
for x in range(-1490,-900,13):L('Baffle',x,-2800,482,5,1600,38,'walnut')
L('Cornice',-1200,-2009,247,600,3,3,'glow')
for x in (-1346,-1054,-1200):
 f=D.curves.new('Lobby data','FONT');f.align_x='CENTER';f.align_y='CENTER';f.body='A' if x==-1200 else '1';f.size=1.43 if x==-1200 else .098;f.materials.append(material('glow'))
 t=put(lobby,'A • tower' if x==-1200 else 'Lobby level',f,(x,-2016,(370 if x==-1200 else 232)-4680));t.rotation_euler.x=math.pi/2
for x in [-1425,-1275,-1125,-975]:
 L('Gate foot',x,-2940,0,22,126,8,'iron',1)
 L('Gate shell',x,-2940,8,18,122,83,'M_A12_Brush',1)
 L('Scanner',x,-2940,91,20,125,6,'black',1.5)
 L('Sensor',x,-3002,66,16,2,13,'black')
 for i in [-1,1]:L('Pass',x+i*2.3,-3003.3,72,6.8,.5,1.1,'glow').rotation_euler.y=math.radians(37*i)
 for i in [-1,1]:L('Rail',x+i*10.3,-2940,26,1,86,54,'glass')
for y in [-2280,-2740,-3220,-3500]:
 area(lobby,(-1200,y,-4250),410,4)
 for x in [-1670,-730]:area(lobby,(x,y,-4230),290,3)
for x in [-1770,-630]:
 L('Side bay',x,-2680,0,245,14,490,'oak')
 for i in range(26):L('Fins',x-110+i*9,-2690,0,4,9,480,'walnut')
 L('Bench',x,-2790,0,223,74,26,'walnut',2);L('Seat',x,-2790,26,223,72,18,'cream',5);L('Backrest',x,-2760,44,222,20,48,'cream',5)
for y,z in [(-2250,436),(-2680,408),(-3150,415)]:
 b.ops.mesh.primitive_torus_add(major_radius=1.15,minor_radius=.027,major_segments=64,minor_segments=8,location=(-12,y/100,z/100))
 ob=b.context.object
 for c in list(ob.users_collection):c.objects.unlink(ob)
 lobby.objects.link(ob);ob.data.materials.append(material('glow'))
 for x in [-1290,-1110]:L('Wire',x,y+71,z,.55,.55,482-z,'iron',0)
