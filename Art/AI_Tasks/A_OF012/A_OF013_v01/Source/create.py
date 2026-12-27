import bpy as b,math,bmesh
from mathutils import Vector,Matrix
from pathlib import Path
R=Path(__file__).resolve().parents[1]
O=b.data.objects;S=b.context.scene;M=b.data.materials
b.context.preferences.filepaths.save_version=0
def delete(o):b.data.objects.remove(o,do_unlink=True)
for c in list(b.data.collections):
 if c.name.startswith('90'):
  for o in list(c.objects):delete(o)
  b.data.collections.remove(c)
def group(n):
 c=b.data.collections.new('A13 | '+n);S.collection.children.link(c);return c
def move(o,c):
 for a in list(o.users_collection):a.objects.unlink(o)
 c.objects.link(o)
def xyz(x,y,z):return Vector((x,y,z))*.01
def empty(n,x,y,z,c,prop=None):
 o=O.new(n,None);c.objects.link(o);o.location=xyz(x,y,z);o.empty_display_size=.12
 if prop:
  o[prop]=1.;o.id_properties_ui(prop).update(min=0,max=1,description='0 closed / off   •   1 fully open / on')
 return o
def drive(o,key,idx,ctrl,prop,expr):
 dr=(o.driver_add(key,idx) if idx>=0 else o.driver_add(key)).driver;v=dr.variables.new();v.name='q';v.type='SINGLE_PROP';v.targets[0].id=ctrl;v.targets[0].data_path='["'+prop+'"]';dr.expression=expr
def material(n,rgb,metal=.0,rough=.4,emit=0):
 m=M.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs[0].default_value=(*rgb,1);m.diffuse_color=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
 if emit:p.inputs['Emission Color'].default_value=(*rgb,1);p.inputs['Emission Strength'].default_value=emit
 return n
bronze='Brushed champagne bronze';steel='Satin alloy';dark='Graphite';black='Sleep display';glass='Shop glazing';green='Green signal';cream='Backlit cream';wood='Caramel oak'
frost=material('A13 | Etched safety band',(.47,.54,.5),.22,.32)
alum=material('A13 | Cab side',(.29,.31,.31),.69,.37)
lamp=material('A13 | Cab opal',(.9,.92,1),0,.32,3)
matte=material('A13 | Cab deck',(.32,.29,.245),0,.66)
for k in [wood,'white_oak_veneer','white_plaster_02']:
 t=M[k].node_tree;p=t.nodes.get('Principled BSDF');base=p.inputs[0].default_value[:];n=t.nodes;link=t.links.new
 a=n.new('ShaderNodeTexCoord');a.location=(-1110,-490)
 u=n.new('ShaderNodeVectorMath');u.operation='MULTIPLY';u.location=(-890,-490);u.inputs[1].default_value=(30,35,1.4) if k!= 'white_plaster_02' else (6,6,6)
 h=n.new('ShaderNodeTexNoise');h.inputs['Scale'].default_value=3.7;h.inputs['Detail'].default_value=4;h.location=(-680,-490)
 mix=n.new('ShaderNodeValToRGB');mix.location=(-410,-490)
 for i,g in enumerate((.52,1.45) if k!='white_plaster_02' else (.87,1.09)):mix.color_ramp.elements[i].color=(*(c*g for c in base[:3]),1)
 for x,y in [(a.outputs['Generated'],u.inputs[0]),(u.outputs[0],h.inputs[0]),(h.outputs[0],mix.inputs[0]),(mix.outputs[0],p.inputs[0])]:link(x,y)
def box(n,x,y,z,w,d,h,m,par=None,be=.08):
 me=b.data.meshes.new(n)
 me.from_pydata([xyz(a*w/2,j*d/2,t*h/2) for t in (-1,1) for a,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.update()
 uv=me.uv_layers.new(name='UV0')
 for p in me.polygons:
  for li,t in zip(p.loop_indices,[(0,0),(1,0),(1,1),(0,1)]):uv.data[li].uv=t
 o=O.new(n,me);C.objects.link(o);o.parent=par;o.location=xyz(x,y,z);me.materials.append(M[m])
 if be:
  mod=o.modifiers.new('Edge radius','BEVEL');mod.width=min(be,.34*min(w,d,h))*.01;mod.segments=3;mod.harden_normals=True
  o.modifiers.new('Face normals','WEIGHTED_NORMAL')
 return o
def part(o,k):o['kit']=k;return o
def light(n,x,y,z,power,size,color):
 l=b.data.lights.new(n,'AREA');l.energy=power;l.shape='DISK';l.size=size;l.color=color;o=O.new(n,l);C.objects.link(o);o.location=xyz(x,y,z);return o
def named(base,i):return O[base+('.%03d'%i if i else '')]
ctrl=group('00 Controls');pub=empty('CTRL Public',700,715,175,ctrl,'Power');pub['Night']=0.;pub.id_properties_ui('Night').update(min=0,max=1)
lifts=empty('P13 lift Street',554,1600,0,ctrl,'Open')
for n in ('Retracted glass','Warm glass rim'):
 for i in range(8):delete(named(n,i))
# physical pivots preserved; both paddles fold north
C=group('01 Gate mechanisms')
for lane,(x1,x2) in enumerate([(478.4,604.1),(624.9,775.1),(795.9,921.6)]):
 key=['West','Centre','East'][lane];root=empty('CTRL '+key,(x1+x2)/2,780,0,ctrl,'Open')
 length=(x2-x1)/2-1.0
 for side,x in [(1,x1),(-1,x2)]:
  suffix=key+(' L' if side==1 else ' R')
  hinge=empty('Hinge '+suffix,x,780,0,C);hinge['lane']=key;hinge['side']=side
  drive(hinge,'rotation_euler',2,root,'Open',str(side)+'*q*pi/2')
  def pane(n,mid,z,w,d,h,m,dy=-2.55):
   return part(box(n+' '+suffix,mid*side,dy,z,w,d,h,m,hinge,.09),'Arm'+('Wide' if lane==1 else 'Std'))
  pane('Glass',(length+2)/2,54.7,length-2,1.0,70.6,glass)
  pane('Safety edge',length-.59,54.7,1.18,1.32,70.8,bronze)
  pane('Top rail',(length+2)/2,89.9,length-2,1.36,1.4,steel)
  for z in (70,76):pane('Etch',(length+2)/2,z,length-2,.10,1.9 if z>75 else .6,frost,-3.08)
  for i in range(6):pane('Decal',length*.5+(i-2.5)*3.7,73,2.1,.08,1.5,bronze,-3.08)
  for z in (28,72):pane('Clamp',4.4,z,5.8,1.43,9.2,steel)
for i,x in enumerate([468,614.5,785.5,932]):
 C=group('02 Gate %d'%(i+1));signal=M[green].copy();signal.name='A13 | State %d'%i;p=signal.node_tree.nodes['Principled BSDF']
 ctl=O['CTRL '+['West','Centre','Centre','East'][i]]
 for j,ex in enumerate(['0.02 if q>=0.78 else 1.0','0.84 if q>=0.78 else 0.08','0.48 if q>=0.78 else 0.018']):
  for sock in [p.inputs[0],p.inputs['Emission Color']]:drive(sock,'default_value',j,ctl,'Open',ex)
 for name,num,tag in [('Turnstile',5,'Pedestal'),('Indicator',2,'Pedestal'),('Direction glow',4,'Pedestal'),('NFC inset',2,'Pad'),('Reader',2,'Pad'),('Swing pivot',2,'Pedestal'),('Sensor',1,'Reader'),('Face reader',1,'Reader'),('Black mask',1,'Reader'),('Lens',1,'Reader'),('Scan line',1,'Reader')]:
  for j in range(num):
   o=named(name,num*i+j);move(o,C);part(o,tag+str(i))
   if name in ('Direction glow','Scan line','Reader'):
    o.data=o.data.copy();o.data.materials[0]=signal
   if name=='Direction glow':
    a=o.rotation_euler.y;drive(o,'rotation_euler',1,ctl,'Open',str(a)+' if q>=0.78 else 0')
 # replaceable reader visor, status pip and paired photoelectric ports
 def read(n,y,z,w,d,h,m,offset=0,tag='Reader'):
  return part(box(n,x+offset,y,z,w,d,h,m,None,.15),tag+str(i))
 read('Visor',773.9,149,15.2,5,1.15,dark);read('Reader bezel',773.92,130.2,10,.43,1.78,steel)
 read('Reader led',773.65,130.2,6,.22,.50,signal.name)
 for dx in [-1,1]:
  for y in (741,819):
   read('Beam lens',y,63,1,4.5,7.4,black,dx*10.83,'Pedestal')
   read('Beam pip',y,63,.22,1.3,1.3,signal.name,dx*11.37,'Pedestal')
 for y in (746.2,813.8):
  for dx in (-5.2,5.2):read('Pad border',y,98.48,.45,17.5,.14,bronze,dx,'Pad')
# West car retrofit. Split liner and remove the single internal frame backing box.
C=group('03 West car and portal')
for name in ['Core liner','SM_KOD_A12_LiftLeaf_v01','SM_KOD_A12_LiftLeaf_v01.001']:delete(O[name])
o=O['SM_KOD_A12_LiftFrame_v01'];o.data=o.data.copy();me=o.data
bm=bmesh.new();bm.from_mesh(me)
cut=[v for v in bm.verts if any(f.material_index==4 for f in v.link_faces)]
assert len(cut)==8
bmesh.ops.delete(bm,geom=cut,context='VERTS');bm.to_mesh(me);bm.free();me.update()
for x,w in [(241,482),(1013,774)]:box('Split core',x,1607.1,270,w,11,540,'Anodized frame')
box('Core head',554,1607.1,382,144,11,316,'Anodized frame')
for side in [-1,1]:
 part(box('Bronze return',554+side*72.425,1603.5,111.7,7.15,20,223.4,bronze),'Liner'+str(side))
 box('Car post',554+side*90,1628,112,42,5,224,alum)
box('Reveal head',554,1603.5,222.7,138,20,2.6,bronze)
for track,depth in enumerate((15.8,22.3)):
 for side in [-1,1]:
  panel=box('Landing leaf' if not track else 'Cab leaf',554+side*34.62,1600+depth,111.5,69,3.8,221.8,'M_A12_Brush')
  panel['pair']=track;panel['side']=side;panel['kit']='LiftLeaf'
  drive(panel,'location',0,lifts,'Open',f'5.54+({side})*(0.3462+0.689*q)')
part(box('Bridge',554,1612.5,-2.12,143,27,5,steel),'Bridge')
for y in (1615.8,1622.3):part(box('Guide groove',554,y,.4,139,1.2,.06,dark),'Bridge')
for n,x,y,z,w,d,h,m in [('Cab floor',554,1738,-2.1,222,224,5,matte),('Cab ceiling',554,1738,239,222,224,6,alum),('Cab back',554,1850,118,222,4,236,alum),('Diffuser',554,1738,235,174,168,2,lamp),('Rear rail',554,1840,95,190,4,4,steel)]:
 part(box(n,x,y,z,w,d,h,m),'Cab')
for side in (-1,1):
 for n,x,z,w,d,h,m in [('Cab side',111,118,4,224,236,alum),('Car rail',103,95,4,179,4,bronze),('Kick plate',108.5,7,1,216,13,dark)]:
  part(box(n,554+side*x,1738,z,w,d,h,m),'Cab')
for j in range(9):
 part(box('Key',455,1650,100+6*j,1.5,4.4,4.4,steel,None,.6),'Cab')
part(box('Panel',453,1650,124,3,12,72,dark),'Cab')
# Brushed rear wall panels and tamper rail
for dx in (-70,0,70):
 part(box('Rear cassette',554+dx,1847.6,115,69.6,.72,222,alum),'Cab')
 part(box('Cab kick',554+dx,1846.9,7,69.6,.65,13,dark),'Cab')
part(box('Rail reveal',554,1846.5,96,210,.7,8,dark),'Cab')
for dx in (-88,88):part(box('Handrail lug',554+dx,1844,95,5,5,4,steel),'Cab')
part(box('Cab mirror',554,1846.5,155,178,.7,88,'M_A12_Chrome'),'Cab')
for x in (464,644):part(box('Mirror edge',x,1846,155,1.5,1.2,90,bronze),'Cab')
light('Cab overhead',554,1738,230,55,1.6,(.94,.98,1))
# Independent public fixtures, daylight and external fill
C=group('04 Public lighting');day=group('05 Daylight')
for o in list(S.objects):
 if o.type!='LIGHT':continue
 if o.name in ['Courtyard sun','Wash.021','Wash.022']:
  move(o,day);drive(o.data,'energy',-1,pub,'Night',str(o.data.energy)+'*(1-q)')
 else:
  move(o,C);drive(o.data,'energy',-1,pub,'Power',str(o.data.energy)+'*q')
for name in ['Opaline ribbon','Recessed warm white','Backlit cream']:
 p=M[name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'];drive(p,'default_value',-1,pub,'Power',str(p.default_value)+'*q')
bg=S.world.node_tree.nodes['Background'];drive(bg.inputs[1],'default_value',-1,pub,'Night',str(bg.inputs[1].default_value)+'*(1-q)+0.013*q')
C=group('06 Street seam | detach for P02')
for i in range(7):
 for j in range(4):box('Gallery paver',100+i*200,-100-j*200,-3,199.84,199.84,6,'Silver beige travertine')
box('Gallery ceiling',700,-400,543,1400,800,6,'Soffit')
for x in [156,1244]:
 box('Gallery pier',x,-350,270,78,78,540,'Silver beige travertine')
 box('Gallery foot',x,-350,13,79,79,26,bronze)
for x in [362,1038]:
 box('Gallery strip',x,-400,538,4,790,2,'Opaline ribbon')
 l=light('Arcade light',x,-240,520,185,3,(1,.89,.74));drive(l.data,'energy',-1,pub,'Power','185*q')
C=group('07 Detail views')
for n,x,y,z,tx,ty,tz,lens in [('Gates',700,513,153,700,780,98,28),('Scan',678,656,153,616,765,126,46),('West',554,1338,153,554,1670,130,27),('Wait',700,1500,153,562,1600,150,21),('Seat',729,844,153,1160,1160,114,27)]:
 cam=b.data.cameras.new(n);cam.lens=lens;cam.clip_start=.015;o=O.new(n,cam);C.objects.link(o);o.location=xyz(x,y,z);o.rotation_euler=Vector((tx-x,ty-y,tz-z)).to_track_quat('-Z','Y').to_euler()
for o in S.objects:
 if o.name.split('.')[0] in ['Bench base','Bronze edge','Cushion','Backrest','Side support'] and o.users_collection[0].name.startswith('08'):
  part(o,'Bench'+str(min([1033,1218,200,1200],key=lambda x:abs(x-o.location.x*100)+abs(o.location.y*100-(576 if x in [1033,1218] else 1162)))))
S.timeline_markers.clear();S.camera=O['Entry'];S.render.engine='CYCLES';S.cycles.use_denoising=False;S.cycles.max_bounces=5;S.cycles.samples=10;S.cycles.sample_clamp_indirect=3;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
S.render.filepath='//../Previews/'
b.data.orphans_purge(do_recursive=True)
for sp in b.data.screens:
 for ar in sp.areas:
  if ar.type=='VIEW_3D':
   v=ar.spaces.active;v.overlay.show_overlays=False;v.region_3d.view_perspective='CAMERA';v.shading.color_type='MATERIAL'
S.frame_set(1);b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF013_v01.blend'),compress=True)
