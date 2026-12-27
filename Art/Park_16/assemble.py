"""Substitute two bays in the B1 interchange, leaving Park_15 untouched."""
from pathlib import Path
HERE=Path(__file__).resolve().parent
PRE=HERE.parent/'Park_15'
C=HERE.parent/'Components'
src=(PRE/'market.py').read_text()
def swap(src,a,c):
 assert src.count(a)==1,a
 return src.replace(a,c)
src=swap(src,'R=Path(__file__).resolve().parent','R=PRE')
src=swap(src,'for i,t in enumerate(units):make_unit(i+1,t)','for i,t in enumerate(units):\n if i not in (1,5):make_unit(i+1,t)')
dress=(PRE/'dressing.py').read_text()
dress=swap(dress,' # ceramic planters',' if x<0 and key!="fix":continue\n # ceramic planters')
dress=swap(dress,' for j in range(2):\n  yy=y+', ' if i in (1,5):continue\n for j in range(2):\n  yy=y+')
src=swap(src,"exec(compile((R/'dressing.py').read_text(),'dressing','exec'))","exec(compile(dress,'dressing','exec'))")
exec(compile(src.rsplit('save()',1)[0],'P15 Market','exec'))
s.name='P16 B1'
reg={row['id']:row for row in csv.DictReader((C/'Registry.csv').open())}
with b.data.libraries.load(str(C/'ShopKit.blend'),link=True,relative=False) as (a,dat):
 assert set(reg)<=set(a.meshes);dat.meshes=list(reg)
parts={m.name:m for m in dat.meshes}
assert len(parts)==len(reg)
units16={'F':(-21.41,-17.53,pi/2,7.74,3.91),'B':(-16.04,-30.64,-pi/2,10.62,8.49)}
def space(bay):
 global ox,oy,theta,width,depth,unit
 unit=bay;ox,oy,theta,width,depth=units16[bay]
def here(x,y,z):
 return (ox+x*cos(theta)-y*sin(theta),oy+x*sin(theta)+y*cos(theta),M+z)
def section(title):
 global col
 col=b.data.collections.new('16 '+title);root.children.link(col)
def block16(x,y,z,w,d,h,m,rz=0):
 box(*here(x,y,z),w,d,h,m,theta+rz)
def bar(a,c,r,m):
 tube(here(*a),here(*c),r,m,20)
ids={}
def place(name,x,y,z,yaw=0,scale=1,pitch=0):
 ids[name]=ids.get(name,0)+1
 o=b.data.objects.new(unit+'_'+name+'_%04d'%ids[name],parts[name])
 col.objects.link(o);o.location=here(x,y,z);o.rotation_euler=(0,pitch,yaw+theta)
 o.scale=scale if isinstance(scale,tuple) else (scale,)*3
 o['part']=name;o['store']=unit
 return o
def fixture(name):
 return next(k for k in parts if '_'+name+'_' in k)
def spot(x,y,z,w,d,e,c=(1,.815,.604),aim=None,night=False):
 o=light(*here(x,y,z),d,w,e,c,mode='Night' if night else 'Service')
 if aim:o.rotation_euler=(V(here(*aim))-o.location).to_track_quat('-Z','Y').to_euler()
 return o
def potted(x,y,z,a=0,scale=1):
 place('Planter',x,y,z,a,scale);place('Trail',x,y,z+.168*scale,a,scale)
def bunch(x,y,z,fl,kind='Tin',wrap=False,sc=1):
 place('Pail_'+kind,x,y,z,J(-1.55,1.55),sc)
 if wrap:
  a=J(-1.4,1.4);place('Wrap',x,y,z,a,sc);place('Cut_Wrapped',x,y,z+.014*sc,a,sc);return
 for i,stem in enumerate(fl.split()):
  place('Cut_'+stem,x+sc*J(-.034,.034),y+sc*J(-.034,.034),z+.012*sc,1.89*i+J(-.73,.86),sc*J(.91,1.12))
rand=random.Random(16201);J=rand.uniform;pick=rand.choice
def shell(florist):
 half=width/2;front=2.025 if florist else 1.95;plate=palette['pine' if florist else 'wine'];key='bloom' if florist else 'book'
 section(unit+' / lease')
 block16(0,depth/2,.003,width-.049,depth-.02,.006,slate if florist else pave)
 block16(0,depth/2,3.71,width,depth,.156,wall)
 for k in [-1,1]:
  block16(k*half,depth/2,1.967,.11,depth,3.934,wall)
  block16(k*(half-.072),depth/2,.084,.044,depth,.162,steel)
  if not florist:
   block16(k*(half+1.29)/2,depth,1.93,half-1.29,.12,3.86,plate)
   block16(k*1.29,depth-.012,1.339,.092,.157,2.678,brass)
   block16(k*1.792,depth-.132,1.312,.92,.052,2.624,oak)
   bar((k*1.431,depth-.188,.819),(k*1.431,depth-.188,1.25),.017,brass)
 if florist:block16(0,depth,1.903,width,.136,3.806,wall)
 else:
  block16(0,depth,3.199,2.58,.157,1.124,plate)
  for direction,sign in [(1,'book'),(-1,'staff')]:pair(sign,*here(0,depth+.097*direction,2.952),(direction,0),.416)
 block16(0,-.01,3.339,width,.356,.919,plate)
 for h0 in [2.886,2.927,3.705,3.766]:block16(0,-.201,h0,width,.028,.018,brass)
 block16(0,-.145,2.849,width,.085,.032,warmlight)
 pair(key,*here(0,-.202,3.338),(1 if florist else -1,0),.787)
 # Fixed sidelights with open, retracted telescopic panels. Narrow stile and twin tracks.
 for k in [-1,1]:
  wc=half-front
  block16(k*(half+front)/2,.03,1.459,wc,.022,2.831,smoke)
  block16(k*(half+front)/2,.017,.129,wc,.162,.245,plate)
  for j in range(3):block16(k*(half-.062-j*.081),0,1.448,.047,.318,2.896,brass)
  for j in range(2):
   y=.085+j*.068;x=k*(front+.523+.094*j)
   block16(x,y,1.448,1.067,.016,2.815,smoke)
   for t in [-1,1]:block16(x+t*.523,y,1.431,.039,.049,2.839,cham)
   for z in [.047,2.806]:block16(x,y,z,1.067,.049,.059,brass)
   block16(x,y,1.022,1.068,.026,.036,brass)
  for z in [.84,1.39]:bar((k*(front+.067),.085,z),(k*(front+.067),-.025,z),.014,brass)
  bar((k*(front+.067),-.025,.82),(k*(front+.067),-.025,1.412),.019,brass)
 for z in [2.79,2.819,2.851]:block16(0,.048,z,width-.12,.236,.016,steel)
 for v in [.074,.144]:block16(0,v,.008,width-.15,.022,.004,brass)
 # Runners at the threshold, recessed into the slab.
 block16(0,.906,.009,2.94,1.202,.006,char)
 for j in range(57):block16(0,.326+j*.02052,.012,2.934,.0038,.0016,steel)
 for k in [-1,1]:block16(k*1.479,.908,.009,.021,1.215,.008,brass)
 for v in ([.785,2.782] if florist else [.754,3.296,5.801,7.387]):
  block16(0,v,3.589,width-.29,.061,.064,steel)
  for j in range(-3,4):
   x=j*(width-.91)/6;bar((x,v,3.611),(x,v,3.43),.052,steel);bar((x,v,3.427),(x,v,3.419),.042,glo)
 flush('16 '+unit+' construction',.0028)
def pendent(x,y,z=2.72):
 place('Pendent',x,y,z)
 spot(x,y,z-.014,.46,.46,22)
# Stand-in group is excluded from clean renders. Heel plane = shop finish.
section('Fit');fit=col;fit.hide_render=True
def body(x,y,h,rot,bag=False):
 size=h/1.75;zz=.006 if y>0 else .002
 place('Fit_Bag' if bag else 'Fit_Walk',x,y,zz,rot,size)
 if bag:place(fixture('Bag_Lite'),x+.314*size*cos(rot)+.096*size*sin(rot),y+.314*size*sin(rot)-.096*size*cos(rot),zz+.774*size-.38970,rot+pi/2)
space('F');body(-.576,.158,1.75,0,True);body(.623,.186,1.87,pi);body(-2.59,2.442,1.62,.16)
space('B');body(.534,.627,1.75,pi,True);body(-.608,.73,1.62,0);body(2.467,7.234,1.87,pi-.42)
for script in ['florist.py','paper.py','cameras.py']:exec(compile((HERE/script).read_text(),script,'exec'))
s.camera=b.data.objects['P16 Flowerhall']
s.frame_set(615)
for lib in b.data.libraries:lib.filepath='//../../Components/ShopKit.blend'
for window in b.context.screen.areas:
 if window.type=='VIEW_3D':window.spaces.active.region_3d.view_perspective='CAMERA'
b.ops.wm.save_as_mainfile(filepath=str(HERE/'Scenes/B1.blend'),compress=True,relative_remap=False)
