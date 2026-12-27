import bpy
import bpy as b,json
from pathlib import Path
from mathutils import Vector
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.name='P19 additions';root=b.data.collections.new('P19 additions');s.collection.children.link(root)
b.context.preferences.filepaths.save_version=0
def light(name,pos,aim,size,d,watts,color=(1,.924,.79),kind='AREA'):
    l=bpy.data.lights.new(name,kind)
    o=bpy.data.objects.new(name,l)
    holder.objects.link(o)
    o.location=pos
    o.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    l.color=color
    l.energy=watts
    if kind=='AREA':
        l.shape='RECTANGLE'
        l.size=size
        l.size_y=d
    else:l.angle=.15
    return o
def top(x,y,h,w,d,watts,rgb=(1,.895,.74)):
    light('Ceiling',(x,y,z+h),(x,y,z),w,d,watts,rgb)
def surf(m):
    if not m.use_nodes:return
    bs=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not bs:return
    k=m.name.split('.')[0]
    if k in ('glass','tint'):
        bs.inputs['Metallic'].default_value=.07
        bs.inputs['Roughness'].default_value=.09
    if k in ('lit','led','signal','stop'):
        bs.inputs['Emission Strength'].default_value=5 if k=='lit' else 2
    if k in ('alloy','timber','stone','gypsum','carpet'):
        tr=m.node_tree
        tex=next((n for n in tr.nodes if n.type=='TEX_IMAGE'),None)
        if tex:
            bump=tr.nodes.new('ShaderNodeBump')
            bump.location=bs.location+Vector((-240,-450))
            bump.inputs['Strength'].default_value=.28
            bump.inputs['Distance'].default_value=.005 if k=='carpet' else .0016
            tr.links.new(tex.outputs['Color'],bump.inputs['Height'])
            tr.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
info=json.loads((R/'Data/Parts.json').read_text())
table={}
for name,item in info.items():
 before=set(s.objects)
 b.ops.import_scene.gltf(filepath=str(R/'Parts'/(name+'.glb')),import_pack_images=True,merge_vertices=False)
 holder=b.data.collections.new('P19 | '+name)
 root.children.link(holder)
 for o in set(s.objects)-before:
  for col in list(o.users_collection):col.objects.unlink(o)
  holder.objects.link(o)
  o.name=name+' | '+o.name
  if o.type=='MESH':
   src=o.get('source',o.data.name)
   if src in table:o.data=table[src]
   else:table[src]=o.data
 z=item['z']
 if name=='Atrium':
  for x in [-20,-14,-8]:top(x,-29,9.98,5,12,1100)
  light('South',(-12,-36.44,4.1),(-12,-26,1.8),13,5,1770,(.81,.897,1))
  for x in [-19.756,-8]:top(x,-22.607,4.856,4.18,.55,157)
  for k in range(4):top(-12.6,-17.6,9.142+4.8*k,3.5,7,328)
 if name=='A12':
  for x in [-4.52,1.83]:
   for y in [-30.13,-23.92,-17.71]:top(x,y,2.68,4.4,.54,121)
  top(-2.32,-37.35,2.669,5,1.81,212)
  top(-12.33,-31.321,3.118,4.6,17.3,765)
  top(-16.375,-33.55,2.67,1.23,5.86,153)
  light('East',(5.478,-27,z+2.545),(-3,-27,z+1.24),2.26,25,1457,(.777,.899,1))
 if name=='Shops':
  for x in [-25.784,-11.598]:
   top(x,-1.23,3.064,6,3.62,325,(1,.812,.64) if x>-18 else (.949,.979,1))
 if name=='Station':
  for y in [1.41,3.831,5.84]:top(-19.52,y,3.615,18.88,.84,487,(.846,.93,1))
  top(-18.72,-1.35,3.313,3.97,4.28,244)
  top(-18.72,-17.12,3.76,2.7,8,241)
 if name in ['Station','A12','Atrium']:
  top(-12.6,-17.6,3.116,3.75,7.94,306)
  top(-16.231,-20.4,2.37,1.79,1.86,83)
  top(-12.6,-22.91,3.117,4,.63,103)
for m in set(m for mesh in table.values() for m in mesh.materials):surf(m)
for l in b.data.lights:
 if l.name.startswith(('East','South')):
  val=l.energy
  for f,p in [(0,.04),(342,.04),(475,.8),(721,1.09),(1027,.65),(1116,.04),(1440,.04)]:
   l.energy=val*p;l.keyframe_insert('energy',frame=f)
b.data.orphans_purge(do_recursive=True)
s.frame_set(615)
b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Details.blend'),compress=True)
print('ASSETS',len(table),'placed',len(root.all_objects))
