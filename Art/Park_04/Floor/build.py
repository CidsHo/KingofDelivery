"""Blender 4.3.2. Build from factory state, or run on B01 Studio.blend to fit out 1206. -- --swap shows the second layout."""
from pathlib import Path
import bpy as b,math,json,sys,csv,random
from mathutils import Vector as V,Matrix
root=Path(__file__).resolve().parent
cfg=json.loads((root/'Tenants.json').read_text())
full=Path(b.data.filepath).name=='Studio.blend'
swap='--swap' in sys.argv
if not full:b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.name='P04 • A • B1 • '+str(cfg['level'])+'F'
s.unit_settings.system='METRIC';b.context.preferences.filepaths.save_version=0
for m in list(s.timeline_markers):s.timeline_markers.remove(m)
Z=cfg['floorZ']/100
def group(name,parent=None):
 global G
 G=b.data.collections.new(name);(parent or s.collection).children.link(G)
 return G
if full:
 old=list(s.collection.children)
 raw=list(s.collection.objects)
 anchor=b.data.objects.new('1206 | B01 4 x 6 • East',None)
 master=group('06 | Original 1206 • rotated 180 degrees')
 for k in old:
  master.children.link(k);s.collection.children.unlink(k)
  if k.name.startswith('04  Exterior'):k.hide_render=k.hide_viewport=True
 for o in raw:
  master.objects.link(o);s.collection.objects.unlink(o)
 for o in list(master.all_objects):
  if not o.parent:o.parent=anchor
  if o.name.startswith(('Plate graphic','Plaque','Notice','Paper tape','Door scuff','Oak door','Vision panel trim','Frosted glass','Escutcheon','Lever','Hinge')) or o.type=='CAMERA':
   o.hide_render=o.hide_viewport=True
  if o.type=='LIGHT' and o.data.type=='SUN':o.hide_render=True
 master.objects.link(anchor)
 anchor.location=(*[i/100 for i in cfg['studio']['origin']],Z);anchor.rotation_euler.z=math.pi
 anchor['slot']='06'
 print('Loaded B01 studio with',len(master.all_objects),'objects',flush=True)
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.cycles.max_bounces=4
s.render.resolution_x=1280;s.render.resolution_y=768;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.3
s.world=b.data.worlds.new('P04 Day');s.world.use_nodes=True;sky=s.world.node_tree.nodes.get('Background');sky.inputs[0].default_value=(.75,.86,1,1);sky.inputs[1].default_value=.56
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.use_compositing=False;s.use_nodes=False
def color(c):return tuple((q/255)**2.2 for q in bytes.fromhex(c))+(1,)
M={}
def mat(k,co,rough=.56,metal=0,light=0,noise=0):
 m=b.data.materials.new('P04 '+k);M[k]=m;m.diffuse_color=color(co);m.use_nodes=True
 N=m.node_tree.nodes;L=m.node_tree.links;sh=N.get('Principled BSDF')
 sh.inputs['Base Color'].default_value=color(co);sh.inputs['Metallic'].default_value=metal;sh.inputs['Roughness'].default_value=rough
 if light:sh.inputs['Emission Color'].default_value=color(co);sh.inputs['Emission Strength'].default_value=light
 if noise:
  tc=N.new('ShaderNodeTexCoord');tx=N.new('ShaderNodeTexNoise');tx.inputs['Scale'].default_value=noise
  v=N.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(8,8,.5) if k in ('oak','walnut') else (1,1,1)
  L.new(tc.outputs['Object'],v.inputs[0]);L.new(v.outputs[0],tx.inputs[0])
  ramp=N.new('ShaderNodeValToRGB')
  for idx,f in enumerate((.48,1.22) if k in ('oak','walnut') else (.72,1.13)):
   ramp.color_ramp.elements[idx].color=tuple(n*f for n in color(co)[:3])+(1,)
  L.new(tx.outputs['Fac'],ramp.inputs[0]);L.new(ramp.outputs[0],sh.inputs['Base Color'])
  bump=N.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.2;bump.inputs['Distance'].default_value=.0015
  L.new(tx.outputs['Fac'],bump.inputs['Height']);L.new(bump.outputs[0],sh.inputs['Normal'])
 return m
for k,hexcode in dict(stone='dedbd0',plaster='ebe7dd',tile='e3e3df',iron='344747',black='263031',joint='79847f',green='265a55',leaf='608359',rust='aa5e43',sand='d4ac78',cream='faf3de',mint='9dad9c',sky='afc4cb',slate='52656c',paper='f5f0d9',fabric='7b807b',steel='a6b2af',walnut='925839',oak='c69265',carpet='767d78',ink='233937').items():
 mat(k,hexcode,.32 if k in ['steel','iron','black','stone'] else .58,.55 if k in ['steel','iron'] else 0,0,{'walnut':4,'oak':5,'carpet':166,'plaster':42,'stone':13,'fabric':82}.get(k,0))
mat('glow','fff1db',light=6);mat('led','fff5e4',light=2);mat('outside','c2dbea',light=1.1)
g=mat('glass','c5dbd7',.15)
sh=g.node_tree.nodes['Principled BSDF'];sh.inputs['Alpha'].default_value=.11
g.diffuse_color=(.5,.67,.7,.16)
cache={}
def box(x,y,z,w,d,h,m,bev=0,name=None):
 sig=(round(w,5),round(d,5),round(h,5),m)
 if sig not in cache:
  me=b.data.meshes.new(m)
  pts=[(a*w/2,c*d/2,r*h/2) for r in (-1,1) for a,c in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  me.from_pydata(pts,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.materials.append(M[m]);cache[sig]=me
 o=b.data.objects.new(name or m,cache[sig]);G.objects.link(o);o.location=x,y,Z+z+h/2
 if bev:md=o.modifiers.new('Soft edges','BEVEL');md.width=bev;md.segments=2
 return o
def slab(x1,y1,x2,y2,z,h,m,bevel=0):return box((x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,h,m,bevel)
def text(t,x,y,z,sz,rot=0,m='cream'):
 f=b.data.curves.new('Editable '+t,'FONT');f.body=t;f.align_x='CENTER';f.align_y='CENTER';f.size=sz;f.materials.append(M[m])
 o=b.data.objects.new('Data | '+t,f);G.objects.link(o);o.location=(x,y,Z+z);o.rotation_euler=(math.pi/2,0,math.radians(rot));o['source']='Tenants.json'
 return o
def light(x,y,z,p,w=1,c=(1,.92,.79),aim=None):
 d=b.data.lights.new('Area • P04','AREA');d.energy=p;d.shape='DISK';d.size=w;d.color=c
 o=b.data.objects.new('Practical',d);G.objects.link(o);o.location=(x,y,Z+z)
 if aim:o.rotation_euler=V(aim).to_track_quat('-Z','Y').to_euler()
def lightbar(x,y,w,depth,p):
 box(x,y,2.954,w+.05,depth+.05,.045,'iron',.009)
 box(x,y,2.943,w,depth,.014,'glow',.005)
 light(x,y,2.894,p,max(w,depth)*.8)
def plaque(x,y,code,rot=0,m='green',z=1.57):
 box(x,y,z-.116,.474 if not rot else .04,.04 if not rot else .474,.232,m,.007,'Blank '+code)
 a=math.radians(rot)
 text(str(cfg['level'])+code,x+math.sin(a)*.023,y-math.cos(a)*.023,z,.138,rot)
def chair(x,y,a=0,m='fabric'):
 sign=1 if not a else -1
 box(x,y,.425,.48,.49,.1,m,.04)
 box(x,y+sign*.213,.5,.48,.072,.43,m,.032)
 for i in (-1,1):
  for j in (-1,1):box(x+i*.184,y+j*.181,0,.032,.032,.44,'black',.005)
def table(x,y,w,d,m='oak'):
 box(x,y,.719,w,d,.044,m,.012)
 for i in (-1,1):
  for j in (-1,1):box(x+i*(w/2-.1),y+j*(d/2-.08),0,.055,.056,.726,'iron',.006)
def plant(x,y,h):
 box(x,y,0,.32,.32,.38,'stone',.035)
 for j in range(11):
  a=j*2.4
  o=box(x+.105*math.cos(a),y+.105*math.sin(a),.32,.091,.027,h*(.4+.047*j),'leaf' if j%3 else 'green',.011);o.rotation_euler=(.13*(j%4),.3,a)
def ceiling(x0,y0,w,d):
 box(x0+w/2,y0+d/2,3,w,d,.07,'tile')
 for i in range(1,math.ceil(w/.6)):box(x0+i*.6,y0+d/2,2.995,.012,d,.005,'joint')
 for i in range(1,math.ceil(d/.6)):box(x0+w/2,y0+i*.6,2.995,w,.012,.005,'joint')
# Interior coordinate reference: the south corner of all three bays lies on y=-28.
group('00 | A fixed plate')
slab(-30,-42,6,-6,-.23,.193,'steel')
slab(-29.93,-41.93,5.93,-6.07,-.037,.021,'tile')
for x in (-29.94,5.94):
 for lo,hi in ([(-42,-30),(-22,-6)] if x>0 else [(-42,-6)]):
  box(x,(lo+hi)/2,0,.12,hi-lo,3,'glass')
  for j in range(lo,hi,2):box(x,j,0,.15,.08,3,'iron')
for y in [-41.94,-6.06]:
 box(-12,y,0,36,.12,3,'glass')
 for x in range(-29,6,2):box(x,y,0,.08,.13,3,'iron')
for i in range(2):
 for j in range(2):box(-12+i*18-9,-24+j*18-9,-.016,17.98,17.98,.016,'stone')
group('01 | Fixed lift hall')
# keep sill centres and hall clear
slab(-15,-28,-9,-20,.0003,.003,'stone')
ceiling(-15,-28,6,8)
box(-12,-19.93,0,6,.14,3,'walnut')
for ax,ay in cfg['lifts']:
 x=ax/100
 box(x,-19.976,0,1.65,.12,2.49,'iron')
 for j in (-1,1):
  box(x+j*.311,-20.053,0,.616,.03,2.264,'steel',.003)
 box(x,-20.052,2.32,.42,.03,.114,'black')
 text('12',x,-20.075,2.38,.093,0,'led')
box(-12,-20.084,.89,.15,.043,.51,'iron')
for x in [-14.4,-9.62]:
 for y in [-25,-21.55]:lightbar(x,y,.25,.6,28)
# Looking south, left is east. The old door at (-9,-27) is closed off.
box(-8.95,-24,0,.1,8,3,'plaster')
box(-15.05,-23.7,0,.1,7.4,3,'plaster')
box(-15.05,-27,0,.1,1.03,2.22,'walnut')
plaque(-14.975,-26.12,'05',90)
for x in (-14.0,-10.0):box(x,-27.95,0,2,.1,3,'plaster')
box(-12,-27.95,2.5,2,.1,.5,'plaster')
box(-12,-27.84,2.255,2.02,.085,.34,'green',.008)
text('<  1206      ^  1207',-12,-27.792,2.43,.195,180)
# Shared north/south spine and east branch
group('02 | Fixed east passage')
slab(-13,-36.1,-11,-28,0,.003,'stone')
slab(-11,-30,6,-28,0,.003,'stone')
ceiling(-13,-36.1,2,8.1);ceiling(-11,-30,17,2)
for i in range(17):box(-10.5+i,-29,.003,.003,2,.0007,'joint')
for y in [-28.15,-29.85]:box(-2.5,y,.003,17,.037,.001,'iron')
box(-13.05,-32.05,0,.1,8.1,3,'plaster')
box(-10.95,-33.05,0,.1,6.1,3,'plaster')
box(-12,-36.15,0,2,.1,3,'plaster')
for x,y,m,side in [(-13,-33.6,'oak',1),(-11,-32.6,'walnut',-1)]:
 box(x+.012*side,y,0,.04,1.11,2.27,'iron')
 box(x+.03*side,y,0,.04,.98,2.18,m,.007)
 box(x+.08*side,y+.32,.98,.06,.18,.025,'steel')
plaque(-11.027,-31.76,'07',-90)
for y in [-34.3,-31.65,-29,-26.4,-23.7]:lightbar(-12,y,.54,.54,47)
for i in range(8):lightbar(-10+2*i,-29,1.22,.085,42)
# South wall with local landscape reliefs. Independent from tenant fronts.
box(-2.5,-30.052,0,17,.104,3,'plaster')
box(-2.5,-29.991,.003,17,.017,.109,'iron')
for i,x in enumerate([-8.53,-3.72,1.5]):
 box(x,-29.964,1.01,1.73,.066,1.09,'walnut',.01)
 box(x,-29.917,1.05,1.65,.04,1.01,'paper')
 for j in range(15):
  box(x-.702+j*.1,-29.887,1.17,.075,.022,.4+.24*math.sin(i+j*.32),['green','rust','sand'][(i+j//6)%3])
# East curtain wall has no obstruction in front of the new office.
box(5.962,-29,0,.08,2,3,'glass')
for y in (-28.042,-29.958):box(5.941,y,0,.11,.077,3,'iron')
for z in (0,.89,2.63):box(5.94,-29,z,.115,2,.063,'iron')
light(5.79,-29,1.53,160,1.72,(.79,.88,1),(-1,0,-.15))
group('03 | Fixed tenant cells')
edges=[x/100 for x in cfg['bayEdges']]
for x in edges[1:-1]:box(x,-25,0,.112,6,3,'plaster')
slab(-8.9,-22.02,2,-21.91,0,3,'plaster')
ceiling(-8.9,-28,10.9,6)
# Fit-outs are instances of exactly the same three collection assets in either layout.
kit={}
for kind in ('work','meet','display'):
 G=b.data.collections.new('Kit | '+kind);kit[kind]=G
 col={'work':'green','meet':'rust','display':'slate'}[kind]
 # local coordinates, front door centred at 1.0 m
 box(1.8,5.86,.78,3.26,.11,1.63,col,.016)
 box(1.23,5.714,1.11,1.34,.05,1,'paper')
 for j in range(6):box(1.06+.08*(j%3),5.679,1.31+.092*j,.75-.055*j,.019,.023,'joint')
 for j in range(3):box(2.28+j*.32,5.72,1.16,.27,.048,.72,('mint','sand','cream')[j])
 plant(3.14,5.49,.97)
 if kind=='work':
  for y in (1.72,4.15):
   table(1.83,y,2.57,.83)
   for j in (-1,1):
    x=1.83+j*.65;chair(x,y+.64)
    box(x,y-.16,.77,.11,.11,.18,'iron')
    box(x,y-.17,.893,.61,.064,.39,'black',.017)
    box(x,y-.207,.92,.56,.006,.336,'slate')
    box(x+.26,y+.17,.766,.24,.28,.03,'cream',.005)
 elif kind=='meet':
  table(1.81,3.16,2.61,1.06,'walnut')
  for j in (-1,1):
   for k in range(3):chair(.95+.86*k,3.16+j*.87,j<0,'rust')
   box(1.73+j*.71,3.16,.774,.31,.23,.02,'paper')
  box(2.84,3.15,.765,.16,.15,.25,'steel',.017)
  box(2.56,1,.01,1.5,.52,.55,'walnut',.012)
  for j in range(4):box(2.95,1,.56+j*.046,.31,.28,.038,['cream','sand'][j%2])
 else:
  for j in range(7):
   box(3.28,.94+j*.63,.1,.36,.6,2.41,('walnut','oak','stone','mint','oak','green','slate')[j])
  for y in (1.42,3.82):
   box(2.23,y,0,1.48,.84,.82,'stone',.012)
   for k in range(4):box(1.74+.32*k,y,.82,.28,.31,.14+k*.084,['rust','sand','iron','walnut'][k],.014)
  plant(1,4.98,1.65)
 for ob in G.objects:ob.location.z-=Z
mode='swap' if swap else cfg['activeLayout']
with (root/('Modules_'+mode+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Room Type X_cm Y_cm Z_cm W_cm D_cm DoorX_cm DoorY_cm'.split())
 for j,(x,x2,key,kind) in enumerate(zip(edges,edges[1:],cfg['ids'],cfg['layouts'][mode])):
  group('04 | '+key+' • '+kind)
  assert x2-x>=3.59
  o=b.data.objects.new('Station '+key,None);G.objects.link(o);o.instance_type='COLLECTION';o.instance_collection=kit[kind];o.location=x,-28,Z
  o['room']=str(cfg['level'])+key;o['kit']=kind
  w.writerow([o['room'],kind,round(x*100),-2800,4680,round((x2-x)*100),600,round((x+1)*100),-2800])
  w0=x2-x
  col={'work':'green','meet':'rust','display':'slate'}[kind]
  slab(x+.02,-27.994,x2-.02,-22.02,.0006,.004,'carpet' if kind!='display' else 'sand')
  for cy in [-26.4,-23.6]:lightbar(x+1.8,cy,1.19,.57,87)
  # Solid wall surfaces, door reveals and shopfront infill use common datums
  box(x+w0/2,-28.04,2.425,w0,.105,.575,'plaster')
  box(x+.25,-28.04,0,.5,.11,2.426,'walnut' if kind=='meet' else 'oak',.003)
  box(x+1.893,-28.04,0,.786,.11,2.426,col,.004)
  plaque(x+1.896,-28.114,key,0,'ink')
  box(x+1.9,-28.113,1.09,.096,.05,.19,'steel',.009)
  box(x+1.9,-28.142,1.14,.067,.01,.014,'glow')
  for u in [x+.5,x+1.50,x+2.31,x2-.08]:box(u,-28.07,0,.061,.096,2.45,'iron',.003)
  box(x+1,-28.048,2.211,1,.081,.22,'iron')
  box(x+1,-28.044,0,.944,.019,2.22,'glass')
  box(x+1.38,-28.104,.83,.03,.051,.51,'steel')
  pane=w0-2.44
  for lo,hi,k in [(0,.092,'iron'),(.092,2.379,'glass'),(2.379,2.43,'iron')]:box(x+2.32+pane/2,-28.03,lo,pane,.05,hi-lo,k)
  for v in (1.019,1.058):box(x+2.32+pane/2,-28.064,v,pane,.009,.017,'mint')
  if kind=='meet':
   for v in range(22):box(x+2.32+pane/2,-28.0,.36+.047*v,pane,.01,.035,'mint')
  box(x+w0/2,-28.136,2.413,w0-.06,.063,.029,'led')
# B01 south-facing office door. Outward number plate and independent frame.
group('05 | 1206 entry')
if not full:
 slab(2,-28,6,-22,0,.005,'carpet')
 box(2.05,-25,0,.1,6,3,'plaster');box(4,-22.05,0,4,.1,3,'plaster')
 for x1,x2 in [(2,4.56),(5.56,6)]:box((x1+x2)/2,-28.045,0,x2-x1,.09,3,'plaster')
 box(5.06,-28.05,2.17,1,.10,.83,'plaster')
 for u in [4.6,5.52]:box(u,-28.08,0,.058,.095,2.17,'oak')
 ceiling(2,-28,4,6)
 lightbar(3.99,-25.32,.64,1.15,130)
 for y in [-23.1,-25.4]:
  table(3.87,y,2.6,.8);chair(4.15,y-.7,True)
 for v in [-27,-25,-23]:box(5.95,v,0,.1,.067,3,'iron')
 box(5.962,-25,0,.04,6,3,'glass')
# Leaf fixed at 90 degrees; no old closed door plate.
box(4.621,-27.52,.01,.046,.90,2.14,'walnut',.004)
box(4.657,-27.17,.998,.078,.172,.03,'steel')
box(4.648,-27.654,.96,.015,.19,.91,'iron')
box(4.661,-27.654,.99,.015,.16,.85,'sky')
plaque(4.127,-28.129,'06',0,'green')
box(4.12,-28.119,1.078,.105,.042,.186,'iron',.006)
box(4.12,-28.145,1.17,.084,.012,.013,'glow')
box(5.06,-28.061,0,.91,.122,.007,'steel')
# Only eastern lots are used as view references beyond the actual window.
group('07 | East outlook • massing reference')
with b.data.libraries.load(str(root.parent/'Site/P04_District.blend'),link=False) as (src,dst):
 dst.objects=[n for n in src.objects if n in ('W01','W02','W03','H08','R07','R08','R09','R10','R12','R13')]
for o in dst.objects:G.objects.link(o)
box(196,-34,-2,315,354,2,'joint')
box(244,-34,-2,4,430,96,'outside')
# Roofless working view only from above — no fake sky panels inside the 12F office.
group('08 | Eyes')
s.frame_start=1;s.frame_end=121
shots=[(1,'East',(-11.86,-29.14,1.53),(-6.25,-28.45,1.49),18),(31,'Door',(3.32,-29.61,1.53),(4.98,-27.94,1.46),18),(61,'Module',(-8.03,-29.81,1.53),(-6.89,-25.27,1.31),18),(91,'Lift',(-12,-21.12,1.53),(-12,-27.97,1.55),22),(121,'Inside',(5.04,-27.54,1.53),(3.92,-25.21,1.19),21)]
with (root/'Cameras.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Frame Name X_cm Y_cm Z_cm TargetX_cm TargetY_cm TargetZ_cm Lens_mm'.split())
 for i,k,p,t,lens in shots:
  d=b.data.cameras.new(k);d.lens=lens;d.clip_end=600;d.clip_start=.025
  ob=b.data.objects.new(k,d);G.objects.link(ob);ob.location=p[0],p[1],p[2]+Z;ob.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();s.timeline_markers.new(k,frame=i).camera=ob
  if i==1:s.camera=ob
  w.writerow([i,k]+[round(100*v) for v in (*ob.location,t[0],t[1],t[2]+Z)]+[lens])
s.frame_set(1)
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   a=area.spaces.active;a.region_3d.view_perspective='CAMERA';a.overlay.show_overlays=False;a.shading.color_type='MATERIAL';a.clip_end=600
s.render.filepath='//East.png'
s['layout']=mode;s['floor']=12
s['status']='B1 / East wing only. Office and meeting doors on main spine are placeholders.'
dest=root/('A12_Fit.blend' if full else ('A12_Swap.blend' if swap else 'A12_Kit.blend'))
b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
