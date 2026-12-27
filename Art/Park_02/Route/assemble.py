"""Blender 4.3 • linked route, separate from closed site volumes. Run -b -P assemble.py"""
import bpy as b, math, csv, os
from mathutils import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene;s.name='036 • S03 to A1206'
s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.samples=12
s.render.resolution_x=1280;s.render.resolution_y=768;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Day');s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.38,.48,.61,1)
sources=[
 ('01 Pickup','../../Bilingual_01/Scenes/Shop.blend',(-18,-80,0),180,lambda n:n[:2].isdigit() or n.startswith("SH_")),
 ('02 Crossing','Street/ST_036_Compact.blend',(0,0,0),0,lambda n:' · ' in n and not n.startswith('05')),
 ('03 Retail','Arcade/ML_002_C.blend',(0,0,0),0,lambda n:not n.startswith(('97','98'))),
 ('04 Entrance','../Lobby/OF_013.blend',(-19,-36,0),0,lambda n:not n.startswith('90')),
 ('05 Landing','../Route/A12_Door.blend',(-2.90,-27.94,46.8),90,lambda n:not n.startswith('04  Exterior'))]
for name,file,off,angle,keep in sources:
 with b.data.libraries.load(str((R/file).resolve()),link=True) as (src,dst):
  dst.collections=[n for n in src.collections if keep(n)]
  dst.objects=[n for n in src.objects if n=='Threshold 1206']
 g=b.data.collections.new(name+' | source')
 nested={child for k in dst.collections for child in k.children_recursive}
 for k in dst.collections:
  if k in nested:continue
  if k.name.startswith(('01 Envelope','01C ·','SH_')):
   # Make reversible local copies only for the opening leaves and the upper shell.
   part=b.data.collections.new(k.name+' | route')
   g.children.link(part)
   for item in k.all_objects:
    if item.hide_render:continue
    if item.name.startswith('SM_KOD_B03_EntryLeaf'):
     item=item.copy()
     item.rotation_euler.z=math.pi/2
    if item.name.startswith('A · 36'):
     import bmesh
     item=item.copy();item.data=item.data.copy()
     mesh=bmesh.new();mesh.from_mesh(item.data)
     # Suppress the horizontal faces cutting through the middle of 12F.
     doomed=[]
     for face in mesh.faces:
      z=(item.matrix_world @ face.calc_center_median()).z
      if 46.79<z<50.39 and face.calc_area()>1000 and abs(face.normal.z)>.98:doomed.append(face)
     print('Tower caps removed',len(doomed),flush=True)
     bmesh.ops.delete(mesh,geom=doomed,context='FACES');mesh.to_mesh(item.data);mesh.free()
    part.objects.link(item)
  else:g.children.link(k)
 for o in dst.objects:
  if o not in g.all_objects[:]:g.objects.link(o)
 e=b.data.objects.new(name,None);s.collection.objects.link(e);e.empty_display_size=.28;e.instance_type='COLLECTION';e.instance_collection=g
 e.location=off;e.rotation_euler.z=math.radians(angle)
 print(name,len(g.all_objects),file,flush=True)
import sys
sys.path.insert(0,str(R))
import direction
direction.place(s)
shots=[
 ('Order 036',(-20.38,-82.97,1.53),(-20.5,-84.16,1.14),27),
 ('South street',(-21,-79.15,1.53),(0,-74.19,1.53),21.5),
 ('Crossing',(0,-76.25,1.53),(-6,-52,4.2),16.2),
 ('Through the doors',(0,-53.7,1.53),(0,-42,1.7),22),
 ('Turn west',(0,-40,1.53),(-12,-38.54,2.5),19.5),
 ('Turn north',(-12,-40,1.53),(-12,-33.5,2.8),16.5),
 ('Through the gate',(-11.534,-35.173,1.53),(-12.311,-24.88,2.25),19.75),
 ('Call lift',(-12.755,-25.266,1.53),(-11.965,-20.02,2.14),23.5),
 ('Exit lift',(-11.28,-21.43,48.33),(-9.45,-26.78,48.25),21),
 ('Find 1206',(-10.08,-27.135,48.33),(-7.28,-26.805,48.15),21),
 ('Deliver',(-8.63,-27,48.33),(-6.037,-25.85,47.86),20)]
with (R/'Shots.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('Frame Name X_cm Y_cm Z_cm AimX_cm AimY_cm AimZ_cm Lens_mm'.split())
 for i,(name,p,t,focal) in enumerate(shots):
  d=b.data.cameras.new(name);d.lens=focal;d.clip_start=.02;d.clip_end=500
  ob=b.data.objects.new(name,d);s.collection.objects.link(ob);ob.location=p;ob.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
  frame=1+i*30;s.timeline_markers.new(name,frame=frame).camera=ob
  w.writerow([frame,name]+[round(x*100,2) for x in (*p,*t)]+[focal])
  if i==0:s.camera=ob
s.frame_end=frame;s.frame_set(121)
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   a=area.spaces.active;a.region_3d.view_perspective='CAMERA';a.overlay.show_overlays=False;a.shading.color_type='MATERIAL';a.clip_end=650
for lib in b.data.libraries:lib.filepath='//'+os.path.relpath(lib.filepath,R)
b.ops.wm.save_as_mainfile(filepath=str(R/'Route036.blend'),compress=True,relative_remap=False)
