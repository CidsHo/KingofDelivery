import bpy as b,math,random,csv,os
from pathlib import Path
from mathutils import Vector as V
from math import pi,cos,sin
R=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
s.render.engine='CYCLES';s.cycles.samples=18;s.cycles.use_denoising=False;s.cycles.max_bounces=4
s.render.resolution_percentage=100;s.render.resolution_x=1440;s.render.resolution_y=1152
s.world=b.data.worlds.new('Corridor');s.world.color=(.16,.19,.23)
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
random.seed(44)
def mm(x,y,z):return V((x*.001,y*.001,z*.001))
def col(name):
 global C
 C=b.data.collections.new(name);s.collection.children.link(C)
def link(n,d):
 o=b.data.objects.new(n,d);C.objects.link(o);return o
def mat(n,c,metal=0,rough=.4,grain=None):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1)
 nt=m.node_tree;new=nt.nodes.new;wire=nt.links.new
 p=nt.nodes.get('Principled BSDF');p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough;p.inputs['Base Color'].default_value=(*c,1)
 if grain:
  scales,contrast,depth=grain
  t=new('ShaderNodeTexCoord');t.location=(-1060,100)
  scale=new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.inputs[1].default_value=scales;scale.location=(-850,100);wire(t.outputs['Object'],scale.inputs[0])
  noise=new('ShaderNodeTexNoise');noise.location=(-650,100);wire(scale.outputs[0],noise.inputs[0])
  noise.inputs['Scale'].default_value=1;noise.inputs['Detail'].default_value=4;noise.inputs['Roughness'].default_value=.67
  noise.inputs['Distortion'].default_value=.32 if n=='Oak' else .08
  ramp=new('ShaderNodeValToRGB');ramp.location=(-400,170)
  for e,f,pos in zip(ramp.color_ramp.elements,[1-contrast,1+contrast],[.24,.76]):
   e.color=(*(a*f for a in c),1);e.position=pos
  wire(noise.outputs[0],ramp.inputs[0]);wire(ramp.outputs[0],p.inputs['Base Color'])
  bump=new('ShaderNodeBump');bump.location=(-350,-150);bump.inputs['Distance'].default_value=depth*.001;bump.inputs['Strength'].default_value=.48
  wire(noise.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],p.inputs['Normal'])
 return m
alloy=mat('Hairline champagne',(.58,.415,.235),.86,.31,((24,80,2050),.27,.027))
steel=mat('Satin steel',(.42,.45,.44),.88,.3,((19,80,1700),.23,.03))
green=mat('Anodised spruce',(.016,.075,.068),.49,.33,((11,70,1850),.22,.018))
black=mat('Powdercoat',(.016,.021,.021),.3,.42)
rubber=mat('Seal',(.005,.007,.006),0,.63)
white=mat('Warm enamel',(.93,.88,.73),.16,.28)
amber=mat('Ochre',(.96,.44,.09),.3,.28)
jade=mat('Seafoam',(.16,.69,.5),.18,.33)
stone=mat('Lime plaster',(.54,.49,.408),0,.84,((480,480,480),.21,.38))
oak=mat('Oak',(.27,.108,.045),0,.42,((195,185,4.8),.73,.12))
shade=mat('Fumed oak',(.102,.047,.021),.08,.46,((215,160,6.5),.64,.11))
def finish(o,m,e):
 o.data.materials.append(m)
 if e:
  mod=o.modifiers.new('Machined radius','BEVEL');mod.width=e*.001;mod.segments=6;mod.harden_normals=True
  mod=o.modifiers.new('Face normals','WEIGHTED_NORMAL');mod.keep_sharp=True
 return o
# Rounded profile with separate corner and edge radii. Positive depth points out from wall.
def plate(n,x,d,z,w,h,th,r,m,e=.22):
 vs=[];fs=[];r=min(r,w/2-.001,h/2-.001)
 for y in (th/2,-th/2):
  for j,(a,c) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
   for i in range(17):
    angle=(j+i/16)*pi/2
    vs.append(mm(a*(w/2-r)+r*cos(angle),y,c*(h/2-r)+r*sin(angle)))
 N=len(vs)//2;fs=[list(reversed(range(N))),list(range(N,2*N))]
 for i in range(N):
  j=(i+1)%N;fs.append((i,j,j+N,i+N))
 me=b.data.meshes.new(n);me.from_pydata(vs,[],fs);me.update()
 for p in list(me.polygons)[2:]:p.use_smooth=True
 o=link(n,me);o.location=mm(x,-d,z);return finish(o,m,e)
def disc(n,x,d,z,r,th,m,e=.1):
 return plate(n,x,d,z,r*2,r*2,th,r-.025,m,e)
def screw(x,z,d):
 disc('Recess',x,d,z,4.5,.48,black)
 disc('Counterbore',x,d+.3,z,3.72,.65,steel)
 disc('Cap',x,d+.65,z,3.05,.37,alloy)
 ang=random.uniform(0,pi)
 for i in range(2):
  o=plate('Cross recess',x,d+.87,z,4.2,.72,.17,.28,rubber,.04);o.rotation_euler.y=ang+pi/2*i
def chassis(n,z,w,h):
 col(n)
 plate('Wall gasket',0,1.6,z,w-18,h-14,3.2,5,rubber,.6)
 plate('Extrusion',0,6.6,z,w-2,h-2,10,6,black,.82)
 plate('Reveal',0,10.6,z,w,h,3,6.4,alloy,.58)
 plate('Capillary gap',0,12,z,w-4,h-4,1.2,5.4,rubber,.23)
 plate('Anodised face',0,13.7,z,w-6,h-6,2.6,4.7,green,.55)
 for x in (-w/2+15,w/2-15):screw(x,z,15.14)
chassis('01   Door  •  330 x 150',1580,330,150)
chassis('02   Function  •  330 x 80',1450,330,80)
chassis('03   Status  •  220 x 60',1340,220,60)
col('04   Replaceable icon')
for z,k in [(1580,.67),(1450,.39)]:
 x=-106
 plate('Table',x,15.56,z,97*k,39*k,1.1,16*k,alloy)
 for a in [-35,0,35]:
  for side in [-1,1]:disc('Seat',x+a*k,15.6,z+side*42*k,10*k,1.2,white)
 plate('Inlay',-55,15.15,z,1.2,116*k,.4,.55,alloy,.09)
font=b.data.fonts.load(str(R/'Proof.otf'));font.pack()
fields={(r['Asset'],r['Layer']):r for r in csv.DictReader(open(R/'../Binding.csv',encoding='utf-8-sig'))}
def label(asset,key,x,z,w,h,depth=.7):
 r=fields[asset,key];f=b.data.curves.new(r['Key'],'FONT');f.font=font;f.body=r['Sample'];f.size=.1;f.align_x='CENTER';f.align_y='CENTER';f.resolution_u=16
 o=link(key+' | '+r['Key'],f);o.rotation_euler.x=pi/2
 b.context.view_layer.update()
 vs=[V(v) for v in o.bound_box];lo=vs[0];hi=vs[6]
 f.size*=min(w*.001/(hi.x-lo.x),h*.001/(hi.y-lo.y))
 b.context.view_layer.update();mid=sum([V(v) for v in o.bound_box],V())/8
 o.location=mm(x,-15-depth,z)-V((mid.x,0,mid.y))
 f.extrude=depth*.001;f.bevel_depth=min(depth*.00031,.00016);f.bevel_resolution=4;f.materials.append(white);o['Key']=r['Key'];return o
col('05   DisplayId  •  replaceable')
label('DoorMeeting','NumberMeeting',46,1580,179,80,1.4)
col('06   zh-CN');label('Meeting','Zh',44,1462,147,29)
col('07   en');label('Meeting','En',44,1435,148,16,.35)
col('08   Mechanical slide')
plate('Track lip',-51,15.55,1340,71,34,1.5,16,alloy,.35)
plate('Inset',-51,16.47,1340,68,31.4,1.1,15,black,.28)
plate('Runner',-51,17.1,1340,61,10,1,4.9,rubber)
for x,m in [(-69,jade),(-33,amber)]:disc('Signal',x,17.85,1340,12,1,m)
plate('Occupied',-33,18.55,1340,15,3,.5,1.45,black,.1)
for x,z,w,a in [(-73,1338,7,.78),(-66,1340,13,-.86)]:
 o=plate('Free',x,18.55,z,w,2.7,.56,1,black,.08);o.rotation_euler.y=a
ctrl=link('SLIDE  •  0 free   1 busy',None);ctrl.location=mm(-33,-19,1340);ctrl.empty_display_size=.02;ctrl['Busy']=1;ctrl.id_properties_ui('Busy').update(min=0,max=1)
def drive(o,prop,expr,idx=-1):
 d=o.driver_add(prop,idx).driver;v=d.variables.new();v.name='busy';v.targets[0].id=ctrl;v.targets[0].data_path='["Busy"]';d.expression=expr
drive(ctrl,'location','-0.033-0.036*busy',0)
for o in [disc('Grip skirt',0,1,0,14.65,2.2,black),disc('Knurled slider',0,3.9,0,13.95,4.8,steel,.83),disc('Thumb pad',0,6.4,0,12.1,1.6,alloy,.6)]:o.parent=ctrl
for i in range(-4,5):
 o=plate('Grip rib',i*2,7.35,0,.86,17-.46*i*i,.65,.4,steel,.18);o.parent=ctrl
for active in [0,1]:
 state=['Free','Busy'][active];col('09   '+state)
 for k,z,h in [('Zh',1348,18),('En',1329,10)]:
  o=label(state,k,37,z,85,h,.24)
  for p in ['hide_render','hide_viewport']:drive(o,p,'busy!='+str(active))
col('10   Edge wear • removable')
patina=mat('Edge patina',(.129,.166,.129),.63,.46)
for j in range(24):
 x,z=random.choice([(-61,1321),(-28,1359),(-73,1357),(132,1510),(-144,1416)])
 x+=random.uniform(-10,10);z+=random.uniform(-2.1,2.1)
 mark=plate('Contact',x,15.012,z,random.uniform(.42,4.8),random.uniform(.04,.19),.04,.018,patina,0)
 mark.rotation_euler.y=random.uniform(-.39,.39)
col('90   Context  •  mockup only')
plate('Plaster',269,-65,1500,1010,2200,130,1,stone,.65)
plate('Door leaf',-762,-48,1500,974,2200,45,2,oak,1)
plate('Lining',-251,1,1500,47,2200,68,2,shade,1.2)
plate('Architrave',-253,34,1500,57,2200,12,1.5,oak,.86)
plate('Edge detail',-231,40,1500,2,2198,1,.6,alloy)
plate('Seal',-279,6,1500,7,2198,23,1,rubber)
plate('Glass frame',-497,-20,1500,312,2000,21,3,black,1)
plate('Smoked panel',-497,-10,1500,291,1980,5,3,green,.8)
col('99   Lighting')
def aim(o,point):o.rotation_euler=(mm(*point)-o.location).to_track_quat('-Z','Y').to_euler()
def light(n,pt,sz,ht,pwr,c):
 d=b.data.lights.new(n,'AREA');d.energy=pwr;d.color=c;d.shape='RECTANGLE';d.size=sz;d.size_y=ht
 o=link(n,d);o.location=mm(*pt);aim(o,(0,0,1480))
light('Window',(-590,-660,2060),.48,.86,16,(.83,.92,1))
light('Warm ceiling',(335,-174,2210),.64,.14,12,(1,.76,.49))
light('Bounce',(715,-700,1225),.22,.85,6,(1,.89,.78))
def camera(n,p,t,l):
 d=b.data.cameras.new(n);d.lens=l;d.clip_start=.005;o=link(n,d);o.location=mm(*p);aim(o,t);return o
hero=camera('Eye • 153 cm',(333,-710,1530),(-32,0,1484),52)
macro=camera('Detail • slider',(-214,-356,1423),(-19,-16,1350),68)
# Distant vertical mullion casts an oblique penumbra.
light('Daylight',(-810,-870,2300),.135,.19,23,(1,.91,.76))
mask=plate('Window reveal',-544,-450,1932,166,1800,26,2,black,0)
mask.rotation_euler.y=.55;mask.visible_camera=False
s.camera=hero;b.context.view_layer.update()
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(R/'DSG_Meeting_v02.blend'),compress=True)
for n,c,st in [('Hero',hero,1),('Slider',macro,0)]:
 s.camera=c;ctrl['Busy']=st;ctrl.update_tag();s.frame_set(1+st)
 s.render.resolution_percentage=int(os.environ.get('PCT','100'));s.cycles.samples=int(os.environ.get('SPP','18'))
 s.render.filepath=str(R/(n+'.png'));b.ops.render.render(write_still=True)
