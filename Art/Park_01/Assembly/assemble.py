"""Rebuild the A12 open-top check from the packed sources. No source file is modified."""
from pathlib import Path
import math,sys,bpy as b
from mathutils import Matrix as Mat,Vector
R=Path(__file__).resolve().parent; P=R.parent; B=P.parent/'Bilingual_01/Scenes'
sys.path.insert(0,str(P/'Campus'))
from campus_data import *
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=1
def load(r,path):
 with b.data.libraries.load(str(path),link=False) as (src,dest):dest.scenes=[src.scenes[0]]
 src=dest.scenes[0];src.view_layers[0].update()
 label=r[0];co=b.data.collections.new(label+' · '+r[1]);s.collection.children.link(co)
 root=b.data.objects.new(label+' · Origin',None);co.objects.link(root)
 x,y=world(r,0,0)
 matrix=Mat.Translation((x,y,UP)) @ Mat.Rotation(math.radians(r[4]),4,'Z')
 root.matrix_world=matrix
 n=0;dropped=0
 for o in list(src.objects):
  if o.type not in ('CURVE','FONT','MESH','SURFACE') or o.hide_render or o.hide_viewport:continue
  name=o.name.lower()
  tags=' '.join(v.name.lower() for v in o.users_collection)
  if any(a in tags for a in ['exterior','ceiling','shared south wall','door and room','door | 1000','04 | door frame','04a | door leaf','23 | delivery','guides','lighting and camera','door frame']):continue
  if any(a in name for a in ['backdrop','bounce','context tower','ceiling','soffit','ceils','a11_ceil','a12_ceil','entry wall','back wall','lintel','header','room card']):continue
  m=o.matrix_world.copy()
  pts=[m @ Vector(p) for p in o.bound_box]
  z=min(p.z for p in pts)
  if z>=2.67:continue
  if label!='A12':
   # avoid shared wall duplicate trims and scenery outside the room
   if all(p.z<-.015 for p in pts):continue
   if label=='1206' and min(p.y for p in pts)>5.972:continue
   if label!='1206' and max(p.y for p in pts)<.03:continue
  else:
   if 'sm_kod_a12' in name and any(w in name for w in ['lightpanel','grid','led','panel60','brassring']):continue
  if o.animation_data:o.animation_data_clear()
  o.parent=root;o.matrix_parent_inverse=Mat.Identity(4);o.matrix_basis=m
  co.objects.link(o);n+=1
 print('ASSEMBLED',label,n,flush=True)
 b.data.scenes.remove(src)
for i,path in [(2,P/'Corridor/A_OF011_v01.blend'),(4,B/'Office.blend'),(5,B/'Studio.blend'),(6,B/'Meeting.blend'),(7,P/'Pantry/OF_009.blend')]:
 load(ROOMS[i],path)
b.context.view_layer.update()
b.data.orphans_purge(do_recursive=True)
s.world=b.data.worlds.new('Diffuse sky');s.world.use_nodes=True;sky=s.world.node_tree.nodes.get('Background');sky.inputs[0].default_value=(.86,.91,.97,1);sky.inputs[1].default_value=1.5
sun=b.data.lights.new('Highlight','SUN');sun.energy=2.1;sun.angle=.27;sun.color=(1,.91,.79)
o=b.data.objects.new('Light',sun);s.collection.objects.link(o);o.rotation_euler=Vector((.31,.25,-1)).to_track_quat('-Z','Y').to_euler()
d=b.data.cameras.new('A12');oc=b.data.objects.new('A12',d);s.collection.objects.link(oc);oc.location=(-59,15.9,84);oc.rotation_euler=(0,0,0);d.type='ORTHO';d.ortho_scale=20
s.camera=oc;s.render.engine='CYCLES';s.cycles.use_denoising=False;s.cycles.max_bounces=2;s.cycles.samples=4
s.render.resolution_x=1350;s.render.resolution_y=1280;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.render.film_transparent=False;s.render.filepath='//A12.png';s.render.image_settings.color_mode='RGB'
b.context.preferences.filepaths.save_version=0
for a in s.view_layers:a.update()
for o in [a for a in b.data.objects if a.type=='MESH' and a.dimensions.length>14]:
 print('OUTLIER',o.name,o.location,o.dimensions,flush=True)
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_distance=17; area.spaces.active.region_3d.view_location=(-59,15.9,48)
   area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.overlay.show_overlays=False
b.ops.wm.save_as_mainfile(filepath=str(R/'A12_Layout.blend'),compress=True)
if '--render-study' in sys.argv:b.ops.render.render(write_still=True)
