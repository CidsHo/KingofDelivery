"""P07 east: apply to a fresh P06_A12 Blender 4.3.2 scene. Adds three inward-opening door assemblies and complete fit-outs. Does not save."""
import bpy as b,math,random
from pathlib import Path
from mathutils import Matrix as M,Vector as V
R=Path(__file__).resolve().parent
scene=b.context.scene
assert scene.get('P06_final') and not scene.get('P07_East'), 'Requires one fresh P06 floor'
db=b.data
scene['P07_East']='Interior 1208,1209,1210 | version 1'
rng=random.Random(807)
Z=46.8
def ctrlval(target,key,zone,watts):
 d=target.driver_add(key).driver;d.type='SCRIPTED'
 for k,n in [('v','level'),('m','override')]:
  v=d.variables.new();v.name=k;v.type='SINGLE_PROP'
  v.targets[0].id=scene.objects['CTRL A12_'+zone];v.targets[0].data_path='["'+n+'"]'
 d.expression=f'{watts:.6f}*(v if m<0 else m)'
def rgb(he):return tuple((v/255)**2.2 for v in bytes.fromhex(he))+(1,)
def mat(n,c,r=.52,metal=0,noise=0,stretch=(1,1,1),strength=.22,emit=None,alpha=1):
 a=db.materials.new('P07 E | '+n);a.use_nodes=True
 base=rgb(c);a.diffuse_color=(*base[:3],alpha)
 N=a.node_tree.nodes;link=a.node_tree.links.new
 sh=N.get('Principled BSDF')
 for key,val in [('Base Color',base),('Roughness',r),('Metallic',metal),('Alpha',alpha)]:
  sh.inputs[key].default_value=val
 if noise:
  o=N.new('ShaderNodeTexCoord');o.location=(-950,160)
  v=N.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=stretch;v.location=(-770,160)
  tx=N.new('ShaderNodeTexNoise');tx.location=(-570,155);tx.inputs['Scale'].default_value=noise;tx.inputs['Detail'].default_value=3.1
  ramp=N.new('ShaderNodeValToRGB');ramp.location=(-340,158)
  for e,scale,pos in zip(ramp.color_ramp.elements,[1-strength,1+strength],[.28,.72]):e.position=pos;e.color=(*(x*scale for x in base[:3]),1)
  bm=N.new('ShaderNodeBump');bm.location=(-340,-75);bm.inputs['Strength'].default_value=.22;bm.inputs['Distance'].default_value=.001
  for x,y in [(o.outputs['Object'],v.inputs[0]),(v.outputs[0],tx.inputs[0]),(tx.outputs[0],ramp.inputs[0]),(ramp.outputs[0],sh.inputs[0]),(tx.outputs[0],bm.inputs['Height']),(bm.outputs[0],sh.inputs['Normal'])]:link(x,y)
 if emit:
  sh.inputs['Emission Color'].default_value=base
  ctrlval(sh.inputs['Emission Strength'],'default_value',emit[0],emit[1])
  a.cycles.emission_sampling='NONE'
 return a
coal=mat('Powder-coated graphite','30383b',.49,.32,106)
dark=mat('Rubber edge','192325',.68)
slate=mat('Blue slate','395163',.49,.07,23)
nickel=mat('Brushed nickel','b3b5ae',.32,.73,122,(1,1,.18))
brass=mat('Antiqued brass','b78149',.36,.70,79,(1,1,.15))
light=mat('Ivory paper','f5f0de',.75)
file=mat('White paper','fafaf3',.71)
stone=mat('Composite taupe','cdc2ae',.4,0,22)
porcelain=mat('Glazed ceramic','e4decf',.22)
sage=mat('Soft green','819576',.58,0,27)
jade=mat('Enamel','1d5855',.37,.23,92)
clay=mat('Brick','bb5637',.56,0,32)
flax=mat('Canvas','b4a389',.82,0,140)
teal=mat('Blue wool','3d666d',.86,0,173)
ginger=mat('Chestnut wool','a35c39',.78,0,157)
oak=mat('White oak','c09b70',.43,0,54,(.09,1,1),.44)
walnut=mat('Dark veneer','714934',.44,0,54,(.12,1,1),.47)
slat=mat('Wall battens','835235',.41,0,46,(1,1,.07),.39)
pine=mat('Ash vertical','b18c61',.45,0,63,(1,1,.068),.36)
pale=mat('Oyster wall','dfdacd',.68,0,50)
bottle=mat('Olive','445f42',.48)
tan=mat('Cork','a37347',.72,0,93)
smoke=mat('Low iron door','a2ccdb',.11,.35,alpha=.095)
pepper=mat('Coffee ring','815b39',.62,alpha=.32)
rub=mat('Shoe abrasion','675b4e',.74,alpha=.47)
wipe=mat('Surface polish','c8ac8b',.34,alpha=.3)
lcd=mat('Monitor glass','172027',.18,.38)
gold=mat('Safety yellow','efb643',.51)
colors=[clay,slate,jade,oak,flax,light,ginger]
cache={}
def group(label):
 global G
 G=db.collections.new('P07 '+room+' | '+label);scene.collection.children.link(G)
def obj(n,data=None):
 o=db.objects.new('E7 '+room+' | '+n,data);G.objects.link(o)
 return o
def mesh(n,x,y,z,m,k,pts,f,bevel=0):
 if k not in cache:
  me=db.meshes.new('P07 '+n);me.from_pydata(pts,[],f);me.materials.append(m)
  cache[k]=me
 o=obj(n,cache[k]);o.location=(A+x,-28+y,Z+z)
 if bevel:
  md=o.modifiers.new('Finished edge','BEVEL');md.width=bevel;md.segments=2
 return o
def box(n,x,y,z,w,d,h,m,bevel=0,a=0):
 k=('box',w,d,h,m)
 v=[(i*w/2,j*d/2,q*h/2) for q in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 o=mesh(n,x,y,z,m,k,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],bevel)
 o.rotation_euler.z=a;return o
def tube(n,x,y,z,r,h,m,r2=None,bevel=0,count=18):
 if r2 is None:r2=r
 k=('tube',r,r2,h,m,count)
 pts=[(math.cos(2*math.pi*j/count)*radius,math.sin(2*math.pi*j/count)*radius,level) for level,radius in [(-h/2,r),(h/2,r2)] for j in range(count)]
 f=[tuple(range(count-1,-1,-1)),tuple(range(count,count*2))]
 for i in range(count):
  j=(i+1)%count;f.append((i,j,j+count,i+count))
 return mesh(n,x,y,z,m,k,pts,f,bevel)
def rod(n,u,v,r,m):
 a=V(u);d=V(v)-a;o=tube(n,*(a+d/2),r,d.length,m,count=10)
 o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
def wire(n,points,r,m,closed=False):
 cu=db.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1;cu.resolution_u=4
 p=cu.splines.new('BEZIER');p.bezier_points.add(len(points)-1)
 for q,point in zip(p.bezier_points,points):
  q.co=point;q.handle_left_type='AUTO';q.handle_right_type='AUTO'
 p.use_cyclic_u=closed;cu.materials.append(m)
 o=obj(n,cu);o.location=(A,-28,Z);return o
def area(n,x,y,z,w,d,power,color,aim=(0,0,-1)):
 li=db.lights.new(n,'AREA');li.color=color;li.shape='RECTANGLE';li.size=w;li.size_y=d
 ctrlval(li,'energy',room,power)
 o=obj(n,li);o.location=A+x,-28+y,Z+z;o.rotation_euler=V(aim).to_track_quat('-Z','Y').to_euler();o['P05']='A12_'+room
def install_door():
 group('01 Working door')
 # Replace only the two prototype leaf pieces and two dummy hinges. Preserve jamb, reader and signage.
 origin=next(c for c in db.collections if c.name.startswith('04 | '+room[2:]+' '))
 overlays=next(c for c in db.collections if c.name.startswith('P06 | East | '+room))
 old=[]
 for o in list(origin.objects):
  if o.name=='Station '+room[2:] or (o.type=='MESH' and ((abs(o.location.x-A-1)<.003 and abs(o.dimensions.x-.944)<.003) or (abs(o.location.x-A-1.38)<.003 and abs(o.dimensions.z-.51)<.003))):old.append(o)
 for o in list(overlays.objects):
  if 'Pivot hinge' in o.name:old.append(o)
 assert len(old)==5,[o.name for o in old]
 for o in old:db.objects.remove(o,do_unlink=True)
 # Floor spring at the hinge axis. Fixed housing is recessed into the floor finish.
 box('Floor spring cover',.56,.064,.00575,.133,.185,.002,metal,.001)
 for x in [.514,.607]:
  for y in [.002,.124]:tube('Anchor screw',x,y,.00695,.005,.0004,coal)
 h=obj('Axis');h.name='P07 Hinge '+room
 h.location=(A+.555,-28.008,Z)
 h.empty_display_size=.04
 h['degree']=95.;h.id_properties_ui('degree').update(min=0,max=95,description='Positive inward swing, degrees')
 driver=h.driver_add('rotation_euler',2).driver;driver.type='SCRIPTED'
 v=driver.variables.new();v.name='angle';v.type='SINGLE_PROP';v.targets[0].id=h;v.targets[0].data_path='["degree"]'
 driver.expression='angle*0.0174532925199433'
 group('02 Pivoting parts')
 box('Door glass',1,-.044,1.108,.858,.016,2.105,smoke,.002)
 for x in [.556,1.444]:
  box('Leaf stile',x,-.044,1.103,.03,.04,2.164,metal,.003)
 for z in [.029,2.173]:
  box('Rail',1,-.044,z,.898,.043,.035,metal,.002)
 for z in [.0133,2.201]:
  tube('Spring pin',.555,-.008,z,.009,.011,coal)
 for z in [.046,2.163]:
  box('Pivot shoe',.576,-.018,z,.061,.045,.049,metal,.004)
 # An inset sliding latch is deliberately shown retracted.
 box('Latch case',1.433,-.044,1.05,.048,.052,.154,metal,.004)
 box('Latch tongue',1.459,-.044,1.06,.006,.021,.063,coal,.002)
 for y in [-.104,.017]:
  tube('Pull',1.38,y,1.085,.015,.486,metal,bevel=.002)
  for z in [.877,1.289]:
   if y>0:rod('Inner standoff',(1.38,-.036,z),(1.38,.017,z),.012,metal)
   tube('Grip collar',1.38,y,z,.0165,.018,coal,bevel=.001)
 # Detail inherited from the exported P06 kit.
 items=list(G.objects)
 for o in overlays.objects:
  n=o.name.split(' | ')[1]
  if n.startswith(('Pull anchor','Kick plate','Bottom gasket','Glazing safety band')) or ('Scuff' in n and abs(o.location.y+28.0724)<.0001):items.append(o)
 for o in items:
  if 'Bottom gasket' in o.name:o.location.z+=.006
  o.parent=h;o.location-=h.location
 h['child_count']=len(items)
 scene['P07_'+room+'_door']='degree 0..95 on P07 Hinge '+room
def basics():
 group('03 Finishes and trim')
 for x in [.067,width-.067]:
  box('Skirting',x,3,.068,.023,5.898,.126,coal,.002)
  box('Edge',x,3,.134,.021,5.898,.008,nickel)
  for y in (1.64,4.31):
   box('Data plate',x,y,.316,.035,.177,.089,pale,.005)
   for j in [-1,1]:box('Insert',x+(1 if x<1 else -1)*.019,y+j*.039,.321,.011,.057,.048,coal,.003)
 for i in range(14):
  x=rng.uniform(.82,1.38);y=rng.uniform(.22,1.33)
  k=.011 if room=='1208' and y<.635 else .00495
  box('Heel abrasion',x,y,k,.002+rng.random()*.007,rng.random()*.062+.016,.00043,rub,0,rng.uniform(-.86,.53))
 for i in range(15):
  box('Base abrasion',.0795,rng.uniform(1.14,2.81),rng.uniform(.043,.12),.001,.013+rng.random()*.107,.0026,wipe).rotation_euler.x=rng.uniform(-.16,.19)
 for y in [2.1,5.21]:
  box('Return grille',.48,y,2.974,.505,.495,.025,pale,.005)
  for j in range(11):box('Blade',.48,y+j*.038-.19,2.959,.435,.017,.007,coal,.001)
 box('Detector base',width-.66,3.016,2.95,.182,.16,.045,pale,.01)
 tube('Smoke detector',width-.66,3.016,2.912,.073,.042,porcelain,.058,.004)
 area('Ceiling bounce',1.82,3.4,2.884,2.82,3.85,79,[(.88,.94,1),(1,.79,.6),(1,.91,.76)][ix])
for label in ['Props','Print','Consult','Samples']:
 path=R/(label+'.py')
 exec(compile(path.read_text(),str(path),'exec'),globals())
for ix,(room,A,width,metal,fit) in enumerate([('1208',-8.9,3.6,nickel,printshop),('1209',-5.3,3.6,brass,consult),('1210',-1.7,3.7,slate,samples)]):
 install_door();basics();fit()
b.context.view_layer.update()
