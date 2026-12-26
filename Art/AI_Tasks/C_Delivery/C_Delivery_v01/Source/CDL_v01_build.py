import bpy as b, math, random, csv,sys
from math import pi,sin,cos,sqrt
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
S=b.context.scene
S.unit_settings.system='METRIC';S.unit_settings.scale_length=1
S.render.engine='CYCLES';S.view_settings.exposure=-1.12;S.cycles.max_bounces=4;S.cycles.samples=24;S.cycles.use_denoising=False
S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
S.world=b.data.worlds.new('Day');S.world.use_nodes=True
S.world.node_tree.nodes['Background'].inputs[0].default_value=(.72,.82,1,1)
S.world.node_tree.nodes['Background'].inputs[1].default_value=.48
S.render.film_transparent=False
def col(name):
 c=b.data.collections.new(name);S.collection.children.link(c);return c
masters=col('01 • Singles | origin');duo=col('02 • Pickup | both');bagonly=col('03 • Bag alone');trayonly=col('04 • Tray alone');parts=col('05 • Parts');rig=col('06 • Studio');ref=col('07 • Counter | REF only');guide=col('08 • Clearance | top only')
for o in list(S.objects):
 if o.type=='MESH':
  for c in list(o.users_collection):c.objects.unlink(o)
  ref.objects.link(o);o.hide_render=False;o.hide_viewport=False
 else:o.hide_render=True
M={}
def mat(name,color,rough=.6,bump=0):
 m=b.data.materials.new('M_CDL_'+name+'_v01');M[name]=m;m.use_nodes=True
 n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF')
 p.inputs['Roughness'].default_value=rough
 if color:
  p.inputs[0].default_value=(*color,1);m.diffuse_color=(*color,1)
 else:
  t=n.new('ShaderNodeTexImage');t.location=(-550,330)
  t.image=b.data.images.load(str(root/'Textures'/('T_CDL_'+name+'_v01.png')))
  l.new(t.outputs[0],p.inputs[0])
 if bump:
  a=n.new('ShaderNodeTexCoord');a.location=(-940,-160)
  q=n.new('ShaderNodeTexNoise');q.location=(-710,-130);q.inputs['Scale'].default_value=2500;q.inputs['Detail'].default_value=3
  h=n.new('ShaderNodeBump');h.location=(-320,-120);h.inputs['Distance'].default_value=bump*.0001;h.inputs['Strength'].default_value=.45
  l.new(a.outputs['Object'],q.inputs[0]);l.new(q.outputs[0],h.inputs['Height']);l.new(h.outputs[0],p.inputs['Normal'])
 return m
for key,r,h in [('Bag',.72,.75),('Kraft',.76,.8),('Pulp',.87,2),('Tea',.26,0),('Film',.32,.15),('Ticket',.74,.3)]:mat(key,None,r,h)
mat('Cord',(.38,.205,.078),.85,1);mat('Hole',(.055,.025,.009));mat('Edge',(.85,.69,.46),.28);mat('Dew',(.96,.76,.51),.1).node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.82
mat('Ground',(.54,.55,.54));mat('Zone',(.015,.16,.13))
stone=mat('Stone',(.54,.515,.45),.46,.6)
for o in ref.objects:
 if 'Counter' in o.name:
  for slot in o.material_slots:slot.material=stone
random.seed(1206)
def cm(v):return Vector(v)*.01
def init():
 global vs,fs,ms,uvs,smooth
 vs=[];fs=[];ms=[];uvs=[];smooth=[]
def face(f,m,uv=None,sm=False):
 fs.append(f);ms.append(m);smooth.append(sm)
 if uv==None:
  a,c,d=[Vector(vs[i]) for i in f[:3]];n=(c-a).cross(d-a);k=max(range(3),key=lambda i:abs(n[i]))
  uv=[tuple(vs[i][j]/18+.5 for j in range(3) if j!=k) for i in f]
 uvs.append(uv)
def grid(rows,m,uv=None,sm=False,flip=False):
 start=len(vs);w=len(rows[0])
 for row in rows:vs.extend(row)
 for j in range(len(rows)-1):
  for i in range(w-1):
   if m=='Pulp' and j>=7 and ((s<0 and (i<12 or i>=84)) or (s>0 and 36<=i<60)):continue
   a=start+j*w+i;f=[a,a+1,a+w+1,a+w]
   u=[uv(x,y) for x,y in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]] if uv else None
   if flip:f.reverse();u=u[::-1] if u else None
   face(f,m if isinstance(m,str) else m[j],u,sm)
def finish(name,c=masters):
 me=b.data.meshes.new(name);me.from_pydata([cm(v) for v in vs],[],fs);me.update()
 keys=list(dict.fromkeys(ms))
 for k in keys:me.materials.append(M[k])
 u=me.uv_layers.new(name='UV0')
 for p,k,coords,s in zip(me.polygons,ms,uvs,smooth):
  p.material_index=keys.index(k);p.use_smooth=s
  for i,x in zip(p.loop_indices,coords):u.data[i].uv=x
 o=b.data.objects.new(name,me);c.objects.link(o)
 import bmesh
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.000001);bm.to_mesh(me);bm.free();me.update()
 return o
def tube(path,r,m,N=10,twist=0):
 rows=[];v=Vector((0,1,0))
 for i,a in enumerate(path):
  t=(Vector(path[min(i+1,len(path)-1)])-Vector(path[max(i-1,0)])).normalized()
  if abs(v.dot(t))>.99:v=Vector((1,0,0))
  w=t.cross(v).normalized();v=w.cross(t)
  def point(j):
   q=j*2*pi/N
   return Vector(a)+r*(1+twist*sin(3*q-i*1.65))*(cos(q)*v+sin(q)*w)
  rows.append([point(j) for j in range(N+1)])
 grid(rows,m,lambda i,j:(i/N,j/25),True)
def ring(x,y,z,r,th,m):
 tube([(x+r*cos(i*pi/48),y+r*sin(i*pi/48),z) for i in range(97)],th,m,8)
def disk(x,y,z,r,m,up=True,N=96):
 a=len(vs);vs.extend([(x+r*cos(i*2*pi/N),y+r*sin(i*2*pi/N),z) for i in range(N)])
 f=list(range(a,a+N));face(f if up else f[::-1],m,[(.5+(vs[i][0]-x)/(2*r),.5+(vs[i][1]-y)/(2*r)) for i in (f if up else f[::-1])])
prefix='SM_KOD_CDL_'
init()
# gussets and front panels share the corner lines
zs=[0,.35,1.4,3,5,7,11,16,20,23,25,26.5,27.8,28]
def width(z):return 13.5-.22*max(0,1-z/3)
def depth(z):return 8-.24*max(0,1-z/3)-1.85*(z/28)**4
def panel(s,u,z):
 return ((2*u-1)*width(z),s*(depth(z)+sin(pi*u)*(.06*sin(18*u+z*.43)+.09*sin(z*.32)+.07*s)*sin(pi*z/28)),z)
for s in [-1,1]:
 grid([[panel(s,i/32,z) for i in range(33)] for z in zs],'Bag',lambda i,j:(i/32 if s<0 else 1-i/32,zs[j]/28),True,s>0)
 grid([[(x,y-.035*s,z) for x,y,z in [panel(s,i/32,z) for i in range(33)]] for z in zs],'Kraft',lambda i,j:(i/32,zs[j]/28),True,s<0)
 grid([[(s*(width(z)-d*(1-abs(u))),depth(z)*u,z) for u in [-1,-.96,-.53,-.05,0,.05,.53,.96,1]] for z,d in [(z,.05+min(z/6,1)*(.45+3.35*(z/28)**3)) for z in zs]],'Kraft',flip=s<0)
 for h in [-1,1]:
  grid([[(s*(width(z)-.01+.05*u),h*depth(z)*u,z) for u in [0,1]] for z in [0,.4]],'Kraft',flip=s*h<0)
  tube([(s*(width(6*t)-(.05+t*.45)*(t)+.025),h*depth(6*t)*(1-t),.05+6*t) for t in [i/16 for i in range(17)]],.045,'Kraft',6)
 tube([panel(s,i/32,27.98) for i in range(33)],.075,'Kraft')
 tube([(s*(13.5-3.85*(1-abs(i/20))),6.15*i/20,27.98) for i in range(-20,21)],.07,'Kraft')
 grid([[(x,s*depth(z)-s*.085,z) for x in [-13.45,13.45]] for z in [25.4,26.5,27.8,27.99]],'Kraft',flip=s<0)
 tube([panel(s,i/32,1.4) for i in range(33)],.035,'Kraft',6)
 for x in [-5.8,5.8]:
  y=panel(s,(x/13.5+1)/2,25)[1]+s*.06
  tube([(x+.415*cos(i*pi/16),y,25+.415*sin(i*pi/16)) for i in range(33)],.065,'Cord',8)
  a=len(vs);vs.extend([(x+.42*cos(i*pi/16),y,25+.42*sin(i*pi/16)) for i in range(32)])
  face(list(range(a,a+32))[::(-s)],'Hole')
 path=[(-5.8,s*6.74,25),(-5.8,s*7.63,25.08),(-5.8,s*7.83,25.46)]
 path+=[(-5.8*cos(t),s*(7.83-4.6*sin(t)**2),25.46+13.265*sin(t)) for t in [pi*i/112 for i in range(1,113)]]
 path.extend([(5.8,s*7.6,25.08),(5.8,s*6.74,25)])
 tube(path,.235,'Cord',15,.085)
grid([[(x,y,0) for x in [-13.28,13.28]] for y in [-7.76,7.76]],'Kraft',flip=True)
bag=finish(prefix+'Bag_v01')
init()
def surface(i,z):
 u=(6.05-3.5+i*7/16)/27+.5
 t=z+12.3
 for l,h in zip(zs,zs[1:]):
  if l<=t<=h:return (panel(-1,u,l)[1]*(h-t)+panel(-1,u,h)[1]*(t-l))/(h-l)
offset=surface(8,0)-.23
grid([[(-3.5+i*7/16,surface(i,z)-offset-.055-.175*(1-z/11)**3,z) for i in range(17)] for z in range(12)],'Ticket',lambda i,j:(i/16,j/11),True)
ticket=finish(prefix+'Ticket_v01')
mod=ticket.modifiers.new('Thermal paper','SOLIDIFY');mod.thickness=.00009
init()
profile=[(3,0),(3.17,.07),(3.22,.24),(3.22,.46),(3.29,.55),(4.53,15.37),(4.72,15.48),(4.75,15.72),(4.68,15.84),(4.61,15.89)]
def lathe(prof,m):
 grid([[(-r*sin(i*pi/48),r*cos(i*pi/48),z) for i in range(97)] for r,z in prof],m,lambda i,j:(i/96,prof[j][1]/16),True,False)
lathe(profile,'Tea');disk(0,0,0,3,'Edge',False)
ring(0,0,.32,3.2,.045,'Edge');ring(0,0,15.53,4.66,.086,'Edge')
ring(0,0,15.89,4.61,.105,'Edge');disk(0,0,15.93,4.62,'Film')
for i in range(102):
 a=random.uniform(-1.65,1.5);z=random.uniform(8,15.35);r=3.29+1.24*(z-.55)/14.82
 if abs(a)<.57 and z<12:continue
 R=random.uniform(.019,.075);x=r*sin(a);y=-r*cos(a)
 grid([[(x+R*cos(t)*cos(q),y+R*cos(t)*sin(q),z+1.24*R*sin(t)) for q in [k*pi/3 for k in range(7)]] for t in [-1.57,-.62,.13,.82,1.57]],'Dew',sm=True)
cup=finish(prefix+'Cup_v01')
init()
for s in [-1,1]:
 rows=[]
 for rad,z in [(3.34,.55),(3.51,.63),(3.6,.83),(3.99,5.47),(4.09,5.77),(4.29,5.93),(4.49,6),(-.36,6),(-.13,5.95),(0,5.8),(-.02,5.54),(-.24,5.45),(-.77,1),(-1,.2),(-1.28,0)]:
  row=[]
  for i in range(97):
   t=pi*i/48;a=cos(t);d=sin(t)
   if rad>0:r=rad
   else:
    m=6+rad
    r=m/max(abs(a),abs(d))
    k=m-1.52
    if min(abs(a),abs(d))*r>k and a*s>=0:
     h=k*(abs(a)+abs(d));r=h+sqrt(max(0,h*h-2*k*k+1.52**2))
    if a*s<0 and z>=5.45:r=min(6/abs(a),m/max(abs(d),.0001))
   if rad<=0 and a*s<0:
    row.append((s*(6-6*abs(a)/max(abs(a),abs(d))),m*d/max(abs(a),abs(d)),z))
   else:row.append((s*6+r*a,r*d,z))
  rows.append(row)
 grid(rows,'Pulp',sm=True,flip=True)
 disk(s*6,0,.55,3.34,'Pulp')
 a=len(vs);vs.extend(rows[-1][:-1]);face(list(range(a,a+96))[::-1],'Pulp')
tray=finish(prefix+'Tray_v01')
# viewport and render placements
def copy(o,c,x,y,z,angle=0):
 p=o.copy();c.objects.link(p);p.location=cm((x,y,z));p.rotation_euler.z=angle;return p
def place(c,x,y):
 copy(bag,c,x,y,98);copy(ticket,c,x+6.05,y+offset,110.3)
 h=b.data.objects.new('Grip_CDL_v01',None);c.objects.link(h);h.location=cm((x,y,136.75));h.empty_display_size=.02
def pair(c,x,y):
 copy(tray,c,x,y,98)
 for i in [-1,1]:copy(cup,c,x+6*i,y,98.55,i*.12)
place(duo,236.5,404);pair(duo,265,400)
place(bagonly,250,404);pair(trayonly,250,404)
copy(bag,parts,230,406,98);copy(cup,parts,251,408,98);copy(tray,parts,264,390,98);copy(ticket,parts,270,408,98)
init();grid([[(x,y,97.995) for x in [-500,900]] for y in [-300,1200]],'Ground')
finish('Studio paper',parts)
init()
for x,y,X,Y in [(220,379,280,379),(220,429,280,429),(220,379,220,429),(280,379,280,429)]:
 tube([(x,y,98.16),(X,Y,98.16)],.13,'Zone',8)
finish('60 x 50 cm',guide)
def aim(o,loc,target):
 o.location=cm(loc);o.rotation_euler=(cm(target)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,p,size,c):
 a=b.data.lights.new(name,'AREA');a.energy=p;a.shape='DISK';a.size=size;a.color=c
 o=b.data.objects.new(name,a);rig.objects.link(o);aim(o,loc,(250,404,110))
light('Window',(165,358,204),64,.94,(1,.9,.76))
light('Skylight',(306,456,185),48,.64,(.82,.91,1))
light('Bounce',(295,305,142),14,.76,(1,.94,.88))
cams={}
def cam(key,loc,target,lens,ortho=0):
 a=b.data.cameras.new(key);a.lens=lens;a.clip_start=.01
 if ortho:a.type='ORTHO';a.ortho_scale=ortho
 o=b.data.objects.new(key,a);rig.objects.link(o);aim(o,loc,target);cams[key]=o
cam('Pickup',(251,321,153),(250,403,116.5),43)
cam('Side',(306,345,136),(251,402,116),38)
cams['Side'].data.lens=34;cams['Side'].data.shift_y=-.04
cam('Parts',(275,279,189),(249,401,114),60,.86)
cam('Bounds',(250,404,222),(250,404,98),50,.82)
cam('BagOnly',(280,330,147),(250,404,117),43)
cam('TrayOnly',(266,354,132),(250,404,106),59)
def setup(key):
 for c in [masters,duo,parts,bagonly,trayonly,ref,guide]:
  hide=c not in {'Pickup':[ref,duo],'Side':[ref,duo],'Parts':[parts],'Bounds':[ref,duo,guide],'BagOnly':[ref,bagonly],'TrayOnly':[ref,trayonly]}[key]
  c.hide_render=hide;c.hide_viewport=hide
 S.camera=cams[key]
 S.render.resolution_x=1440;S.render.resolution_y=1080 if key=='Bounds' else 960
 S.render.filepath='//Preview/CDL_v01_'+key+'.png'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'C_Delivery_v01.blend'),relative_remap=True)
b.ops.file.make_paths_relative()
b.ops.object.select_all(action='DESELECT')
with open(root/'CDL_v01_catalog.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Asset','File','X_cm','Y_cm','Z_cm','Tris','Slots','Materials'])
 for o in masters.objects:
  o.select_set(True);b.context.view_layer.objects.active=o
  path='FBX/'+o.name+'.fbx'
  b.ops.export_scene.fbx(filepath=str(root/path),use_selection=True,object_types={'MESH'},axis_forward='-Y',axis_up='Z',apply_scale_options='FBX_SCALE_UNITS',use_triangles=True,bake_anim=False,path_mode='RELATIVE')
  me=o.evaluated_get(b.context.evaluated_depsgraph_get()).data
  w.writerow([o.name,path,*[round(x*100,3) for x in o.dimensions],len(me.loop_triangles),len(me.materials),'|'.join(m.name for m in me.materials)])
  o.select_set(False)
setup('Pickup')
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.region_3d.view_perspective='CAMERA';a.spaces.active.overlay.show_overlays=False;a.spaces.active.shading.color_type='TEXTURE'
b.ops.wm.save_as_mainfile(filepath=str(root/'C_Delivery_v01.blend'))
for k in sys.argv[sys.argv.index('--')+1:]:
 setup(k);b.ops.render.render(write_still=True)
