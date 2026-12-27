"""West passenger-car visual and pocketed landing doors, applied only to assembled A + Street blocks."""
import bpy as b,bmesh,sys,csv,math
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parent
s=b.context.scene
tag=Path(b.data.filepath).stem
assert tag in ('Street','A')
root=b.data.collections['KOD '+tag]
assert 'P13 lift '+tag not in s.objects
first=tag=='Street'
Z=0 if first else 46.8
X=-13.46
group=b.data.collections.new('P13 west lift '+tag);root.children.link(group)
cmd=b.data.objects.new('P13 lift '+tag,None);group.objects.link(cmd)
cmd['Open']=1.;cmd.id_properties_ui('Open').update(min=0,max=1)
cmd.empty_display_size=.087;cmd.location=X,-20,Z
def mat(name,h,metal=0,rough=.39,lit=0):
 m=b.data.materials.new('Car '+name);m.use_nodes=True
 p=m.node_tree.nodes['Principled BSDF']
 col=tuple((i/255)**2.2 for i in bytes.fromhex(h))+(1,)
 m.diffuse_color=col;p.inputs['Base Color'].default_value=col
 p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 if lit:p.inputs['Emission Color'].default_value=col;p.inputs['Emission Strength'].default_value=lit
 if metal:
  ns=m.node_tree.nodes;wire=m.node_tree.links.new
  tx=ns.new('ShaderNodeTexCoord');v=ns.new('ShaderNodeVectorMath');v.operation='MULTIPLY';v.inputs[1].default_value=(3,3,128)
  noise=ns.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=8;noise.inputs['Detail'].default_value=3.6
  bump=ns.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.17;bump.inputs['Distance'].default_value=.00036
  wire(tx.outputs['Object'],v.inputs[0]);wire(v.outputs[0],noise.inputs[0]);wire(noise.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],p.inputs['Normal'])
 return m
ink=mat('Seal','28282d',.17)
steel=mat('Panel','aaa39b',.76,.29)
trim=mat('Smoked brass','947644',.73,.34)
dark=mat('Skirt','3f4c4a',.55)
mirror=mat('Reflector','c5cfd2',.91,.072)
stone=mat('Granite','aca095',.09,.32)
lamp=mat('Lamp','fff3dc',0,.26,4.81)
jade=mat('Recall','80c9ab',0,.23,2.55)
def box(name,x,y,z,w,d,h,k,be=.001):
 m=b.data.meshes.new('Car '+name)
 m.from_pydata([(i*w/2,j*d/2,t*h/2) for t in [-1,1] for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 m.materials.append(k)
 o=b.data.objects.new('Car '+name,m);group.objects.link(o);o.parent=cmd;o.location=x,y,z
 if be:
  mo=o.modifiers.new('Roll','BEVEL');mo.width=be;mo.segments=2
 return o
def leaf(i,x,y):
 o=box('Sliding leaf',i*x,y,1.113,.673,.03,2.212,steel,.002)
 d=o.driver_add('location',0).driver;t=d.variables.new();t.name='p';t.type='SINGLE_PROP';t.targets[0].id=cmd;t.targets[0].data_path='["Open"]'
 d.expression=f'{i}*({x}+.689*p)'
# Keep the original digital floor readouts and all adjacent call buttons.
dead=[]
c=b.data.collections['04 | North wall and elevator bank' if first else '01 | Fixed lift hall']
for o in c.all_objects:
 if o.type!='MESH':continue
 a=[o.matrix_world@V(p) for p in o.bound_box]
 if min(p.x for p in a)<X+.603 and max(p.x for p in a)>X-.603 and max(p.y for p in a)>-20.36 and min(p.z for p in a)<Z+2.239 and max(p.z for p in a)>Z+.015:
  dead.append(o)
print('Bank',tag,[o.name for o in dead],flush=True)
assert 3<=len(dead)<=8
b.data.batch_remove(dead)
if first:
 for u,w in [(-3.12,4.84),(4.582,7.756)]:
  box('Inner wall',u,.077,2.7,w,.112,5.4,dark)
 box('Inner wall',0,.078,3.818,1.423,.11,3.164,dark)
else:
 # Remove just the backing cuboids behind the west doorway, leaving the second bank sealed.
 n=0
 for o in list(s.objects):
  if not (o.type=='MESH' and o.name.startswith(('P07 Partition','P07 Skirting'))):continue
  m=bmesh.new();m.from_mesh(o.data)
  vs=[v for v in m.verts if abs((o.matrix_world@v.co).y+19.817)<.069 and abs(abs((o.matrix_world@v.co).x-X)-1.4)<.015]
  if vs:
   n+=len(vs);bmesh.ops.delete(m,geom=vs,context='VERTS')
   m.to_mesh(o.data);o.data.update()
  m.free()
 print('Rear lining',n,flush=True)
 assert n>=8
 for p,w in [(-1.125,.83),(2.595,3.73)]:
  box('Core',p,.016,1.50,w,.096,3,dark)
 box('Core',0,.025,2.625,1.475,.092,.75,dark)
box('Tread',0,.084,.005,1.455,.388,.009,steel)
for j in range(4):box('Track',0,-.059+j*.067,.0102,1.361,.011,.002,ink,0)
for i in (-1,1):
 box('Stile',i*.794,-.066,1.164,.226,.122,2.326,dark,.004)
 box('Stile lip',i*.704,-.132,1.116,.031,.021,2.226,trim)
 for y in [.158,.223]:leaf(i,.3377,y)
 box('Pocket',i*1.046,.265,1.131,.688,.046,2.261,ink)
 box('Toe kick',i*1.115,1.464,.069,.116,2.341,.137,dark)
 box('Panel back',i*1.148,1.448,1.219,.079,2.412,2.438,ink)
 for j in range(4):
  box('Brushed liner',i*1.09,.598+j*.579,1.271,.038,.567,2.243,steel,.003)
 for y in [.538,2.349]:
  box('Mount',i*1.021,y,1.054,.147,.052,.049,trim,.009)
 box('Handrail',i*.946,1.45,1.057,.053,1.938,.051,trim,.014)
 box('Light wash',i*.91,1.426,2.403,.137,2.209,.046,lamp,.005)
box('Transom',0,-.066,2.246,1.422,.127,.053,trim)
box('Header',0,.214,2.383,2.184,.178,.297,dark)
box('Rear steel',0,2.636,1.218,2.229,.087,2.436,steel)
box('Mirror',0,2.583,1.536,1.892,.022,1.409,mirror,.007)
box('Cab floor',0,1.452,-.043,2.286,2.44,.096,stone,.004)
for i in (-1,1):
 box('Floor inlay',i*.971,1.462,.0056,.045,2.118,.001,trim,0)
 box('Floor inlay',0,1.462+i*1.039,.0056,1.914,.045,.001,trim,0)
box('Cab head',0,1.423,2.476,2.272,2.459,.117,steel)
box('Panel',1.045,.718,1.491,.048,.459,.756,dark,.011)
for i in range(6):
 for j in range(3):
  box('Button',1.016,.597+j*.117,1.223+i*.089,.028,.073,.059,jade if i==3 and j==2 else steel,.01)
for i in range(17):box('Air grille',0,.626+i*.094,2.404,1.384,.029,.013,ink)
for j in range(25):
 y=.338+(j*.769)%2
 box('Faint mark',-.746+.069*(j%23),y,.0056,.012,.032+.005*(j%11),.0005,stone if j%4 else dark,0)
d=b.data.lights.new('Cab practical','AREA');d.energy=97;d.shape='RECTANGLE';d.size=1.686;d.size_y=1.737;d.color=(1,.884,.738)
o=b.data.objects.new('Cab practical',d);group.objects.link(o);o.parent=cmd;o.location=0,1.416,2.371
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=b.data.filepath,compress=False)
