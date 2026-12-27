"""P05 Blender 4.3.2. One frame per preview minute. Controls and native curves stay in the saved file."""
import bpy as b, math, json, csv, os, sys, random
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parent
cfg=json.loads((R/'Profile.json').read_text())
s=b.context.scene
floor='A12_' in Path(b.data.filepath).name
tag='Floor' if floor else 'Street'
if Path(b.data.filepath).stem=='A12_Kit':tag='Kit'
s.name='P05 | A / '+tag
b.context.preferences.filepaths.save_version=0
s.frame_start=0;s.frame_end=1440;s.render.fps=24
s.timeline_markers.clear()
s.render.engine='CYCLES'
s.render.resolution_x=1440;s.render.resolution_y=864;s.render.resolution_percentage=100
s.cycles.use_denoising=False;s.cycles.samples=24;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.transparent_max_bounces=10
s.render.use_compositing=False;s.use_nodes=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.56 if floor else -.49
s.render.filepath='//Preview.png'
s['Clock']='0..1440 preview min | 600 day | 1095 dusk | 1290 night'
s['Scope']='Study curves, not gameplay hours. Override on CTRL objects: -1 auto, 0 off, 1 full.'
def group(k):
 c=b.data.collections.new('P05 | '+k);s.collection.children.link(c);return c
controls=group('00 Clock and switches');newgeo=group('01 Lighting details');cams=group('02 Fixed shots')
def make(n,d=None,c=None):
 o=b.data.objects.new(n,d);(c or newgeo).objects.link(o);return o
def insert(o,k,t,y):
 if k.startswith('['):o[k[2:-2]]=y
 else:setattr(o,k,y)
 o.keyframe_insert(data_path=k,frame=t)
def linear(obj):
 if obj.animation_data and obj.animation_data.action:
  for f in obj.animation_data.action.fcurves:
   for key in f.keyframe_points:key.interpolation='LINEAR'
ctrl={};bindings=[]
def channel(k,pairs):
 a=ctrl[k]=make('CTRL '+k,None,controls);a.empty_display_size=.05
 a['override']=-1.0;a.id_properties_ui('override').update(min=-1,max=1,description='-1 = automatic, 0 = off, 1 = full')
 for t,y in pairs:insert(a,'["level"]',t,float(y))
 linear(a)
for k,pairs in cfg['channels'].items():channel(k,pairs)
channel('EastFill',[(r[0],r[-1]) for r in cfg['sky']])
def bind(o,key,k,gain,label):
 d=o.driver_add(key).driver;d.type='SCRIPTED'
 for var,field in [('v','level'),('m','override')]:
  v=d.variables.new();v.name=var;v.type='SINGLE_PROP';v.targets[0].id=ctrl[k];v.targets[0].data_path='["'+field+'"]'
 d.expression=f'{gain:.7f}*(v if m<0 else m)'
 bindings.append((k,label,o,key,float(gain)))
def emission(m,k,v):
 nd=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
 bind(nd.inputs['Emission Strength'],'default_value',k,v,'emit/'+m.name)
def lamp(o,k,w):
 o['P05']=k
 bind(o.data,'energy',k,w,'light/'+o.name)
def area(k,loc,power,size,color,aim=(0,0,-1),depth=0):
 d=b.data.lights.new(k+' light','AREA');d.color=color;d.size=size
 if depth:d.shape='RECTANGLE';d.size_y=depth
 o=make(k+' lamp',d);o.location=loc;o.rotation_euler=Vector(aim).to_track_quat('-Z','Y').to_euler()
 lamp(o,k,power);return o
def camera(n,pos,look,lens,shift=0):
 d=b.data.cameras.new(n);d.lens=lens;d.shift_y=shift;d.clip_start=.025;d.clip_end=660
 o=make('P05 '+n,d,cams);o.location=pos;o.rotation_euler=(Vector(look)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 return o
def mat(n,c,rough=.5,metal=0,ch='',gain=1,lit=None,alpha=1):
 m=b.data.materials.new('P05 '+n);m.use_nodes=True;m.diffuse_color=(*c,alpha)
 nd=m.node_tree.nodes.get('Principled BSDF')
 for name,v in [('Base Color',(*c,1)),('Roughness',rough),('Metallic',metal),('Alpha',alpha)]:nd.inputs[name].default_value=v
 if ch:
  nd.inputs['Emission Color'].default_value=(*(lit or c),1);m.cycles.emission_sampling='NONE';emission(m,ch,gain)
 return m
cache={}
def box(x,y,z,w,d,h,m,bev=0):
 k=(w,d,h,m)
 if k not in cache:
  me=b.data.meshes.new(m.name)
  me.from_pydata([(a*w*.5,t*d*.5,u*h*.5) for u in (-1,1) for a,t in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.materials.append(m);cache[k]=me
 o=make(m.name,cache[k]);o.location=(x,y,z)
 if bev:
  mod=o.modifiers.new('Edge','BEVEL');mod.width=bev;mod.segments=2
 return o
# Sky, sun and exposure are keyed separately from tenants.
sun=next((o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN'),None)
if sun is None:sun=make('P05 Sun',b.data.lights.new('Sun','SUN'))
sun.hide_render=False;sun.hide_viewport=False;sun.data.angle=.045
s.world=world=b.data.worlds.new('P05 clock sky');world.use_nodes=True
N=world.node_tree.nodes;L=world.node_tree.links.new;bg=N.get('Background')
a=N.new('ShaderNodeTexCoord');a.location=(-960,250)
sep=N.new('ShaderNodeSeparateXYZ');sep.location=(-760,250);L(a.outputs['Generated'],sep.inputs[0])
ab=N.new('ShaderNodeMath');ab.operation='ABSOLUTE';ab.location=(-570,250);L(sep.outputs[2],ab.inputs[0])
mul=N.new('ShaderNodeMath');mul.operation='MULTIPLY';mul.inputs[1].default_value=2.45;mul.use_clamp=True;mul.location=(-390,250);L(ab.outputs[0],mul.inputs[0])
mix=N.new('ShaderNodeMixRGB');mix.location=(-225,250);L(mul.outputs[0],mix.inputs[0]);L(mix.outputs[0],bg.inputs[0])
for row in cfg['sky']:
 t,elev,az,en=row[:4]
 # local -Z points down. Bearing clockwise from north.
 insert(sun,'rotation_euler',t,(math.radians(90-elev),0,math.radians(180-az)))
 insert(sun.data,'energy',t,en);insert(sun.data,'color',t,tuple(row[4:7]))
 insert(bg.inputs[1],'default_value',t,row[7])
 insert(mix.inputs[2],'default_value',t,(*row[8:11],1));insert(mix.inputs[1],'default_value',t,(*row[11:14],1))
for item in [sun,sun.data,world.node_tree]:linear(item)
for k,t in cfg['samples'].items():s.timeline_markers.new(k,frame=t)
rng=random.Random(472)
zinc=mat('Frame',(.08,.095,.104),.34,.62)
gold=mat('Bronze',(.55,.34,.165),.31,.67)
cream=mat('Pale sill',(.57,.55,.50),.47,.1)
windows=[mat('Distant '+k,(.034,.075,.096),.31,.43,k,g,c) for k,g,c in [('City_Early',1.28,(1,.68,.33)),('City_Late',1.45,(1,.85,.63)),('City_AllNight',1.5,(.64,.8,1))]]
def pane():return rng.choices(windows+[None],[40,22,11,27])[0]
if floor:
 exec((R/'floor.py').read_text())
else:
 exec((R/'street.py').read_text())
exec((R/'validate_scene.py').read_text())
