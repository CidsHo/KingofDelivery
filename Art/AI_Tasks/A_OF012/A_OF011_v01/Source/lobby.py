# P02 interface mockup, in site centimetres
import bpy as b,math,csv
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
S=b.context.scene;S.render.engine='CYCLES';S.cycles.samples=6;S.cycles.use_denoising=False;S.cycles.max_bounces=4;S.cycles.sample_clamp_indirect=3
S.render.resolution_x=1280;S.render.resolution_y=720;S.render.image_settings.color_mode='RGB';S.view_settings.look='AgX - Medium High Contrast'
b.context.preferences.filepaths.save_version=0
M={}
def mat(n,rgb,r=.48,m=0,emit=0):
 a=b.data.materials.new('Study '+n);a.use_nodes=True;M[n]=a;p=a.node_tree.nodes['Principled BSDF'];p.inputs[0].default_value=(*rgb,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m;a.diffuse_color=(*rgb,1)
 if emit:p.inputs['Emission Color'].default_value=(*rgb,1);p.inputs['Emission Strength'].default_value=emit
 if n in ('Ash','Stone','Green'):
  t=a.node_tree;v=t.nodes.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(20,24,1) if n=='Ash' else (3,3,2);uv=t.nodes.new('ShaderNodeTexCoord');f=t.nodes.new('ShaderNodeTexNoise');f.inputs['Detail'].default_value=5;u=t.nodes.new('ShaderNodeValToRGB');u.color_ramp.elements[0].color=(*[x*.48 for x in rgb],1);u.color_ramp.elements[1].color=(*[x*1.4 for x in rgb],1)
  for a1,a2 in [(uv.outputs['Generated'],v.inputs[0]),(v.outputs[0],f.inputs[0]),(f.outputs[0],u.inputs[0]),(u.outputs[0],p.inputs[0])]:t.links.new(a1,a2)
for n,c in [('Ash',(.33,.144,.066)),('Stone',(.55,.49,.41)),('Green',(.053,.106,.093)),('Ivory',(.82,.78,.69)),('Seal',(.022,.024,.024)),('Screen',(.008,.024,.029))]:mat(n,c)
mat('Steel',(.48,.49,.5),.34,.8);mat('Bronze',(.51,.31,.15),.28,.82);mat('Strip',(1,.72,.45),emit=5);mat('OK',(.2,1,.66),emit=2)
def at(x,y,z):return Vector((x,y,z))*.01
def cube(n,x,y,z,w,d,h,m,a=.12):
 b.ops.mesh.primitive_cube_add(size=1,location=at(x,y,z+h*.5));o=b.context.object;o.name=n;o.data.transform(__import__('mathutils').Matrix.Diagonal((w*.01,d*.01,h*.01,1)));o.data.materials.append(M[m]);mod=o.modifiers.new('Radius','BEVEL');mod.width=.01*a;mod.segments=2;return o
def light(x,y,z,size,p,col=(1,.88,.74),target=None):
 l=b.data.lights.new('Study softbox','AREA');l.shape='DISK';l.size=size;l.energy=p;l.color=col;o=b.data.objects.new(l.name,l);S.collection.objects.link(o);o.location=at(x,y,z)
 if target:o.rotation_euler=(at(*target)-o.location).to_track_quat('-Z','Y').to_euler()
def text(s,x,y,z,h,m='Ivory'):
 f=b.data.curves.new('Replaceable data','FONT');f.body=s;f.size=h*.01;f.extrude=.01;f.align_x='CENTER';f.align_y='CENTER';o=b.data.objects.new('Panel data',f);S.collection.objects.link(o);o.location=at(x,y,z);o.rotation_euler.x=math.pi/2;f.materials.append(M[m])
cube('Bed',-1200,-2800,-10,1400,1600,9,'Seal')
for i in range(14):
 for j in range(16):cube('Tile',-1850+100*i,-3550+100*j,-1,99.78,99.78,1,'Stone',.04)
cube('North',-1200,-1995,0,1400,10,498,'Ash')
cube('Soffit',-1200,-2800,498,1400,1600,12,'Ivory')
for i in range(53):cube('Raft',-1460+i*10,-2800,478,5,1600,20,'Ash')
for x in [-1905,-495]:
 cube('Side',x,-2800,0,10,1600,500,'Stone')
 for j in range(18):cube('Fin',x+(8 if x<-1200 else -8),-3500+j*53,0,8,5,491,'Ash')
for x in [-1500,-900]:
 cube('Return',x,-2275,0,42,550,500,'Stone')
 cube('Reveal',x,-2552,0,40,6,500,'Ash')
 cube('Liner',x,-2556,0,2,2,494,'Strip')
cube('Wall finish',-1200,-2004,0,558,8,249,'Green')
cube('Wall line',-1200,-2010,249,558,3,2,'Strip')
text('A',-1200,-2005,357,148,'Strip')
for x in [-1346,-1054]:
 cube('Jamb',x,-2010,0,180,7,240,'Steel')
 cube('Shadow joint',x,-2014,0,153,1,222,'Seal')
 for k in [-1,1]:cube('Leaf',x+k*38,-2015,0,75.4,1,221.5,'Steel')
 cube('Display',x,-2015,222,40,2,15,'Screen');text('1',x,-2017,230,14,'OK')
cube('Calls',-1200,-2010,99,14,4,42,'Steel');cube('Level',-1200,-2010,154,47,4,58,'Screen');text('1',-1200,-2014,183,46)
for i,x in enumerate([-1446,-1282,-1118,-954]):
 cube('Gate rail',x,-3170,4,20.4,128,95,'Steel',2)
 cube('Gate plinth',x,-3170,0,19,122,6,'Seal')
 cube('Gate top',x,-3170,97,20.4,127,5,'Screen',1)
 cube('Access',x,-3227,102,16,12,21,'Screen',.8)
 cube('Pass',x,-3234,115,10,2,1.5,'OK')
 cube('Call line',x,-3235,85,16,2,3,'OK')
for x in [-1640,-760]:
 cube('Bench base',x,-3000,0,118,260,24,'Ash')
 cube('Seat',x,-3000,24,118,260,20,'Ivory',4)
 cube('Backrest',x+(-40 if x<-1200 else 40),-3000,42,29,260,44,'Green',3)
 for y in [-2740,-3360]:
  cube('Pier',x,y,0,87,92,500,'Ash')
for x,y,r in [(-1200,-3300,111),(-1260,-2980,68),(-1165,-2750,93),(-1200,-2290,84)]:
 b.ops.mesh.primitive_torus_add(major_radius=r*.01,minor_radius=.018,major_segments=64,minor_segments=8,location=at(x,y,418));b.context.object.data.materials.append(M['Strip'])
 for dx in [-r,r]:cube('Cable',x+dx,y,418,.5,.5,63,'Seal')
 light(x,y,414,2.3,180)
for x in [-1680,-720]:
 for y in [-3440,-3010,-2480]:light(x,y,458,2.7,130)
light(-1200,-3600,260,5,540,(.82,.91,1),(-1200,-2620,120));light(-1200,-2400,310,3,220,target=(-1200,-2000,205))
shots=[('Gate',-1153.4,-3517.3,153,-1231.1,-2488,225,19.75),('Wait',-1275.5,-2526.6,153,-1196.5,-2002,214,23.5),('Stop',-1200,-2100,153,-1200,-2000,151,18)]
for n,x,y,z,a,u,v,l in shots:
 c=b.data.cameras.new(n);c.lens=l;o=b.data.objects.new(n,c);S.collection.objects.link(o);o.location=at(x,y,z);o.rotation_euler=Vector((a-x,u-y,v-z)).to_track_quat('-Z','Y').to_euler()
S.camera=b.data.objects['Gate'];S.render.filepath='//../Previews/'
with open(R/'Checks/Ground.csv','w',newline='') as f:csv.writer(f).writerows([['Camera','X','Y','Z','AimX','AimY','AimZ','Lens'],*shots])
b.ops.wm.save_as_mainfile(filepath=str(R/'Source/A_OF011_v01_LobbyStudy.blend'))
