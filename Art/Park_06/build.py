"""P06 A12 • Blender 4.3.2. Open on P05_Floor.blend or P05_Kit.blend. Inputs remain unchanged."""
import bpy as b, math, random, sys, csv, json, os
from mathutils import Vector as V, Matrix as M
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene;Z=46.8;kit=Path(b.data.filepath).stem=='P05_Kit'
assert Path(b.data.filepath).stem in ['P05_Floor','P05_Kit']
rng=random.Random(1207)
b.context.preferences.filepaths.save_version=0
s.name='P06 | A12 | '+('Study' if kit else 'Fit')
s.frame_set(600);s.render.resolution_x=1280;s.render.resolution_y=768
s.view_settings.exposure=-.35
profile=json.loads((R/'Profile.json').read_text())
captions=json.loads((R/'Strings.json').read_text())
def coll(n,parent=None):
 c=b.data.collections.new('P06 '+n);(parent or s.collection).children.link(c);return c
def obj(n,data=None,c=None):
 o=b.data.objects.new(n,data);(c or G).objects.link(o);return o
G=coll('10 | South branch')
ctrl={k:s.objects.get('CTRL '+k) for k in profile['channels']}
for k in ['A12_1207','A12_Pantry']:
 o=ctrl[k]=obj('CTRL '+k,None,s.objects['CTRL A12_Hall'].users_collection[0]);o.empty_display_size=.05
 o['override']=-1.;o.id_properties_ui('override').update(min=-1,max=1,description='-1 automatic, 0 off, 1 on')
 for t,y in profile['channels'][k]:o['level']=float(y);o.keyframe_insert(data_path='["level"]',frame=t)
 for fc in o.animation_data.action.fcurves:
  for key in fc.keyframe_points:key.interpolation='LINEAR'
binds=[]
def bind(o,attr,k,v,label):
 d=o.driver_add(attr).driver;d.type='SCRIPTED'
 for n,a in [('v','level'),('m','override')]:
  x=d.variables.new();x.name=n;x.type='SINGLE_PROP';x.targets[0].id=ctrl[k];x.targets[0].data_path='["'+a+'"]'
 d.expression=f'{v:.6f}*(v if m<0 else m)'
 binds.append([o,attr,k,v,label])
def area(label,pos,w,h,en,color,aim=(0,0,-1),zone='A12_Hall'):
 d=b.data.lights.new('P06 '+label,'AREA');d.shape='RECTANGLE';d.size=w;d.size_y=h;d.color=color
 o=obj('P06 '+label,d);o.location=(*pos[:2],Z+pos[2]);o.rotation_euler=V(aim).to_track_quat('-Z','Y').to_euler()
 o['P05']=zone;bind(d,'energy',zone,en,o.name);return o
def rgb(hex):return tuple((v/255)**2.2 for v in bytes.fromhex(hex))+(1,)
def material(name,c,r=.5,metal=0,noise=0,emit=None,alpha=1):
 m=b.data.materials.new('P06 '+name);m.use_nodes=True;m.diffuse_color=rgb(c)
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb(c);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=metal;p.inputs['Alpha'].default_value=alpha
 if noise:
  N=m.node_tree.nodes;L=m.node_tree.links.new;co=N.new('ShaderNodeTexCoord');co.location=(-900,130)
  tex=N.new('ShaderNodeTexNoise');tex.location=(-620,120);tex.inputs['Scale'].default_value=noise;tex.inputs['Detail'].default_value=3.4
  L(co.outputs['Object'],tex.inputs[0]);ram=N.new('ShaderNodeValToRGB');ram.location=(-360,200)
  for e,d in zip(ram.color_ramp.elements,[.61,1.18]):e.color=tuple(q*d for q in rgb(c)[:3])+(1,)
  L(tex.outputs[0],ram.inputs[0]);L(ram.outputs[0],p.inputs[0])
  bm=N.new('ShaderNodeBump');bm.location=(-320,-190);bm.inputs['Strength'].default_value=.2;bm.inputs['Distance'].default_value=.002;L(tex.outputs[0],bm.inputs['Height']);L(bm.outputs[0],p.inputs['Normal'])
 if emit:
  p.inputs['Emission Color'].default_value=rgb(c);bind(p.inputs['Emission Strength'],'default_value',emit[0],emit[1],m.name)
 return m
wood=b.data.materials['P04 walnut'];ash=b.data.materials['P04 oak'];base=b.data.materials['P04 plaster'];iron=b.data.materials['P04 iron'];lead=b.data.materials['P04 joint']
ink=material('Basalt','26383c',.39,.36,22);brass=material('Anodised champagne','c9975e',.28,.62,68)
sage=material('Celadon','729389',.3,.05,12);deep=material('Deep teal','254f4e',.4,.2,33)
clay=material('Terracotta','b4573c',.45,.07,28);sand=material('Linoleum','d2bc9a',.71,0,130)
stone=material('Pale composite','c9c2b8',.42,0,47);paper=material('Ivory','f9f3e6',.51)
frost=material('Acid etched glass','a5bdb6',.24,.15,alpha=.31)
clear=material('Laminated glass','95bdb9',.1,.45,alpha=.072)
led=material('Cove diffuser','ffe2b1',emit=('A12_Hall',3.1))
leafm=[material('Foliage '+v,v,.58,0,12) for v in ['34482e','647545','495e36','80914b']]
scuff=material('Shoe rubber','71665d',.68,0,24,alpha=.37)
cache={}
def box(n,x,y,z,w,d,h,m,bevel=0):
 key=(w,d,h,m)
 if key not in cache:
  me=b.data.meshes.new(n);me.from_pydata([(u*w/2,v*d/2,t*h/2) for t in (-1,1) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]],[],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.materials.append(m);cache[key]=me
 o=obj(n,cache[key]);o.location=(x,y,Z+z)
 if bevel:
  md=o.modifiers.new('Edge finish','BEVEL');md.width=bevel;md.segments=2
 return o
def span(n,x,a,u,mat=base):
 return box(n,x,(a+u)*.5,1.5,.10,abs(u-a),3,mat)
def plant(x,y,z,r,number):
 for i in range(number):
  ang=rng.random()*math.tau
  dst=r*rng.uniform(.35,.95);hh=r*rng.uniform(.49,1.56);width=r*rng.uniform(.06,.13)
  pts=[];faces=[]
  for j in range(7):
   t=j/6;wd=width*(math.sin(t*math.pi)**.68)
   for k in [-1,0,1]:
    q=t*t*dst;v=wd*k
    pts.append((q*math.cos(ang)-v*math.sin(ang),q*math.sin(ang)+v*math.cos(ang),hh*(1.4*t-.56*t*t)+(.23*wd if k==0 else 0)))
   if j:
    for h in [0,1]:
     a=(j-1)*3+h;faces.append((a,a+1,a+4,a+3))
  me=b.data.meshes.new('Folded leaf');me.from_pydata(pts,[],faces);me.materials.append(rng.choice(leafm))
  o=obj('Asplenium',me);o.location=(x,y,Z+z)
def piece(name):
 f=R/'Parts'/name
 assert f.exists(),f
 exec(compile(f.read_text(),str(f),'exec'),{'__name__':'__main__','__file__':str(f)})
def run(f):exec(compile((R/f).read_text(),f,'exec'),globals())
run('branch.py')
piece('east.py')
run('mount.py')
run('shots.py')
run('polish.py')
run('plaque.py')
