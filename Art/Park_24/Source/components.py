"""Publish a standalone metre-scale palette of the actual tree, hardware and display meshes."""
from pathlib import Path
import bpy as b,csv,os,math,json
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
b.context.preferences.filepaths.save_version=0
s=b.context.scene;s.name='P24 / Exchange';s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
index=[];names=set()
def group(n):
 c=b.data.collections.new(n);s.collection.children.link(c);return c
grove=group('01 / Trees');works=group('02 / Service');roll=group('03 / Laths')
t=json.loads((R/'Data/Trees.json').read_text())
tags=('Work trolley','Mug ','Tray ','Cleared patio','Taped parcel','Banded chairs','Tied parasol','Swing sign','Return bins','Repair tyres','Return shelf','Roll ')
slot=0;strip=0
for path in ['Parts/Grove.blend','Scenes/Belt.blend','Scenes/Street.blend','Scenes/Row.blend','Scenes/Old.blend']:
 with b.data.libraries.load(str(R/path),link=path.startswith('Parts'),relative=False)as(lib,d):
  d.meshes=[n for n in lib.meshes if n not in names and (n in t or (n.startswith('SM_P24_') and n[7:].startswith(tags)))]
 for m in sorted(d.meshes,key=lambda m:m.name):
  k=m.name;names.add(k);o=b.data.objects.new(k,m)
  if k in t:
   g=grove;i=list(t).index(k);col=i//4;row=i%4
   o.location=(col*10,0,-row*10)
  elif k.startswith('SM_P24_Roll '):
   g=roll;o.location=((strip%3)*2.73,12,1.53-(strip//3)*.181);strip+=1
  else:
   g=works;o.location=((slot%5)*1.58,8+slot//5*1.48,0);slot+=1
  g.objects.link(o);o.asset_mark()
  if not m.library:m.asset_mark()
  o.asset_data.description=k[7:]+' · KingofDelivery · metres'
  o['Source']=path
  z=[v.co for v in m.vertices]
  index.append([k,g.name,path,*[round(max(p[a]for p in z)-min(p[a]for p in z),5) for a in (0,1,2)],len(m.loop_triangles)])
assert len(index)>=38
with (R/'Parts/Index.csv').open('w',encoding='utf-8-sig')as f:
 writer=csv.writer(f,lineterminator='\n');writer.writerow(['Asset','Group','Source','Width_m','Depth_m','Height_m','Triangles']);writer.writerows(index)
for lib in b.data.libraries:lib.filepath='//'+Path(lib.filepath).name
b.ops.wm.save_as_mainfile(filepath=str(R/'Parts/Exchange.blend'),relative_remap=False,compress=True)
print('EXCHANGE',len(index),slot,strip,flush=True)
# Isolated orthographic silhouettes at consistent scale. No proxies in this image.
works.hide_render=roll.hide_render=True
s.world=b.data.worlds.new('Cloud');s.world.color=(.64,.674,.714)
s.render.engine='CYCLES';s.cycles.samples=3;s.cycles.max_bounces=2;s.cycles.use_denoising=False
s.render.resolution_x=1875;s.render.resolution_y=1500;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
sun=b.data.lights.new('Sun','SUN');sun.energy=3.2;sun.angle=.18
o=b.data.objects.new('Sun',sun);s.collection.objects.link(o);o.rotation_euler=V((.57,.71,-.932)).to_track_quat('-Z','Y').to_euler()
cam=b.data.cameras.new('Elevation');cam.type='ORTHO';cam.ortho_scale=50
o=b.data.objects.new('Elevation',cam);s.collection.objects.link(o);o.location=(20,-62,-10.88);o.rotation_euler.x=math.pi/2
s.camera=o;s.render.filepath=str(R/'Views/Trees.png')
b.ops.render.render(write_still=True)
