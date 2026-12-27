import bpy as b,sys,math,csv,json,os
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene
b.context.preferences.filepaths.save_version=0
for c in S.collection.children:c.hide_viewport=c.hide_render=True
def col(n):
 c=D.collections.new(n);S.collection.children.link(c);return c
def obj(c,n,d,loc):
 o=D.objects.new(n,d);c.objects.link(o);o.location=loc;return o
def mat(n,co,r=.65):
 m=D.materials.new(n);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs[0].default_value=(*co,1);p.inputs['Roughness'].default_value=r;return m
stone=mat('Limestone',(.46,.43,.36));veneer=mat('Birch',(.49,.282,.125));slate=mat('Reveal',(.08,.115,.104));white=mat('Ivory',(.72,.69,.61))
def box(c,n,pos,size,m,r=.001):
 me=D.meshes.new(n);me.from_pydata([(i*size[0]/2,j*size[1]/2,k*size[2]/2) for k in (-1,1) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 me.materials.append(m);o=obj(c,n,me,pos);a=o.modifiers.new('Soft edge','BEVEL');a.segments=3;a.width=r;return o
def light(c,pos,look,p,size,color):
 d=D.lights.new('Aperture','AREA');d.energy=p;d.size=size;d.color=color;o=obj(c,'Aperture',d,pos);o.rotation_euler=(V(look)-V(pos)).to_track_quat('-Z','Y').to_euler()
def cam(c,n,loc,target,lens):
 data=D.cameras.new(n);data.lens=lens;data.clip_start=.005;o=obj(c,n,data,loc);o.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def kit(c,lod,kind,xyz,yaw=0,code=36):
 root=obj(c,'Mount '+kind+' '+lod,None,xyz);root.rotation_euler.z=math.radians(yaw);root.empty_display_size=.03;root['Load']=kind
 parts=[('Bag',0,0,0,0),('Ticket',.0605,-.080435,.123,0)] if kind=='Bag' else [('Tray',0,0,0,0),('Cup',-.06,0,.0055,-.12),('Cup',.06,0,.0055,.12)]
 for k,x,y,z,a in parts:
  o=D.objects['SM_KOD_CDL_'+k+'_'+lod+'_v02'].copy();o.asset_clear();c.objects.link(o);o.parent=root;o.location=x,y,z;o.rotation_euler.z=a
  if k=='Ticket' and code==37:
   ma=o.active_material.copy();o.material_slots[0].link='OBJECT';o.material_slots[0].material=ma
   for t in ma.node_tree.nodes:
    if t.name.endswith('_Gate'):t.inputs[1].default_value=float(t.name in ['B01_Text_Gate','037_1207_Gate'])
 for i,x in enumerate([0] if kind=='Bag' else [-.105,.105]):
  h=obj(c,'Grip_'+kind+'_'+str(i+1),None,(x,0,.3875 if kind=='Bag' else 0));h.parent=root;h.empty_display_type='ARROWS';h.empty_display_size=.024
 return root
world=D.worlds.new('Soft sky');world.use_nodes=True;world.node_tree.nodes['Background'].inputs[1].default_value=.4;S.world=world
world.node_tree.nodes['Background'].inputs[0].default_value=(.69,.83,1,1)
S.render.engine='CYCLES';S.cycles.samples=7;S.cycles.max_bounces=4;S.cycles.use_denoising=False;S.render.resolution_x=1200;S.render.resolution_y=760;S.render.resolution_percentage=100;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.7
studio=col('03 | Counter • 60 x 50');box(studio,'Stone top',(2.5,4.04,.96),(3,.69,.04),stone,.003)
box(studio,'Soft wall',(2.5,4.75,1.53),(14,.05,9),slate)
box(studio,'Counter body',(2.5,4.05,.47),(2.94,.64,.94),slate,.012)
box(studio,'Timber fascia',(2.5,3.72,.835),(2.94,.018,.18),veneer,.004)
box(studio,'Studio floor',(2.5,4,-.02),(15,8,.04),stone)
light(studio,(1.55,3.55,2.15),(2.5,4,1.1),64,1,(1,.92,.79));light(studio,(3.35,4.33,1.95),(2.5,4,1.14),38,.66,(.85,.93,1))
light(studio,(2.9,3.2,1.52),(2.45,4,1.2),14,.74,(1,.92,.8))
def eye(n,d):return cam(studio,n,(2.5,4.04-math.sqrt(d*d-.38**2),1.53),(2.5,4.04,1.15),50)
for j in (1,3,6):eye(str(j)+'m',j)
cam(studio,'Hero',(2.78,3.27,1.56),(2.48,4.04,1.147),39)
mounts={}
for lod in ['Near','Lite']:
 c=mounts[lod]=col('04 | Counter '+lod)
 kit(c,lod,'Bag',(2.365,4.04,.98));kit(c,lod,'Tray',(2.65,4,.98))
home=col('05 | P07 contact proxies')
# The P07 north rim is derived from the near bag width projected onto world Y + its measured clearance.
box(home,'Credenza top',(2.902,-27.682,47.656),(.54,.40,.03),veneer,.002)
box(home,'Cabinet',(2.902,-27.682,47.22),(.52,.38,.84),slate,.003)
box(home,'Wall',(2.9,-28.02,48.3),(3,.04,3),white)
box(home,'Lintel datum',(5.06,-28.05,49.4),(1,.10,.8),white)
for x in [4.585,5.535]:box(home,'Jamb',(x,-28.05,47.875),(.05,.10,2.15),slate)
box(home,'Boardroom table',(-7.839,-33.45,47.53),(2.85,1.24,.04),veneer,.008)
box(home,'Meeting wall',(-6.2,-33.45,48.3),(.05,6,3),white)
for x,y in [(2.902,-27.67),(-9.088,-33.45)]:
 box(home,'Carpet',(x,y,46.79),(4,4,.02),stone)
 light(home,(x-1,y+1,49.38),(x,y,47.6),152,1.6,(1,.94,.81));light(home,(x+1,y+.4,48.9),(x,y,47.6),72,1,(.82,.92,1))
cam(home,'1206',(3.26,-27.04,48.33),(2.902,-27.67,47.81),39)
cam(home,'1207',(-9.78,-33.45,48.33),(-9.088,-33.45,47.68),42)
for lod in ['Near','Lite']:
 for kind in ['Bag','Tray']:
  c=mounts[lod+kind]=col('06 | P07 '+lod+' '+kind)
  kit(c,lod,kind,(2.902,-27.67,47.671),90)
  kit(c,lod,kind,(-9.088,-33.45,47.55),-90,37)
def setup(key):
 lod='Lite' if 'Lite' in key else 'Near';office=key[:4] in ['1206','1207']
 for c in [home,studio,*mounts.values()]:
  show=c in ([home,mounts[lod+('Tray' if 'Tray' in key else 'Bag')]] if office else [studio,mounts[lod]])
  c.hide_render=c.hide_viewport=not show
 S.camera=D.objects[key[:4] if office else key[-2:] if key.endswith('m') else 'Hero']
 for m in D.materials:
  if m.use_nodes:
   for n in m.node_tree.nodes:
    if n.name in ('B01_Text_Gate','B01_Data_Gate') and key=='Blank':n.inputs[1].default_value=0
setup('Near1m')
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='CAMERA'
S.render.filepath='//Preview/CDL_v02_show.png'
b.ops.wm.save_as_mainfile(filepath=str(R/'CDL_Fit_v02.blend'),relative_remap=False)
S.render.use_persistent_data=True;S.render.resolution_percentage=85;S.cycles.samples=5
for k in sys.argv[sys.argv.index('--')+1:]:
 setup(k);S.render.filepath=os.environ['OUT']+'/CDL_v02_'+k+'.png';b.ops.render.render(write_still=True)
