"""P15 review poses. No writes to linked project scenes."""
import bpy as b,bmesh,math,os,sys,csv
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1];D=b.data;S=b.context.scene;k=sys.argv[-1]
S.frame_set(615)
if k=='B1':
 o=D.objects['P15 Market Unit tea counter']
 bm=bmesh.new();bm.from_mesh(o.data)
 vs=[v for v in bm.verts if -23.48<v.co.x<-22.72 and -37.05<v.co.y<-36.77 and v.co.z>-5.041]
 print('placeholder vertices',len(vs));assert vs
 bmesh.ops.delete(bm,geom=vs,context='VERTS');bm.to_mesh(o.data);bm.free();o.data.update()
 xyz=(-22.9,-36.915,-5.039);yaw=90
 eye=(-22.32,-36.72,-4.59);aim=(-22.94,-36.76,-4.91);lens=24
elif k.startswith('Turn'):
 xyz=(-11.55,-29.18,47.7);yaw=-90
 eye=(-12,-29,48.33);aim=(-10.6,-29,47.85);lens=20
 if k=='TurnLook':aim=(-11.51,-29.105,47.94);lens=21
else:
 xyz=(2.902,-27.67,47.671);yaw=90
 eye=(3.567,-26.74,48.33);aim=(2.952,-27.69,47.66);lens=20
 for c in S.collection.children:c.hide_viewport=c.hide_render=not c.name.startswith('05 |')
 for i in range(3):
  base=D.objects['Cabinet'];o=base.copy();S.collection.objects.link(o);o.location.x-=.54*(i+1)
  top=D.objects['Credenza top'];o=top.copy();S.collection.objects.link(o);o.location.x-=.54*(i+1)
 wall=D.objects['Wall'];wall.scale.x=4
for lod in ['Hero']:
 with D.libraries.load(str(R/'CDL_Assets_v03.blend')) as (a,d):d.objects=[n for n in a.objects if lod in n and ('Bag' in n or 'Ticket' in n)]
 root=D.objects.new('036 '+lod,None);S.collection.objects.link(root);root.location=xyz;root.rotation_euler.z=math.radians(yaw)
 for item in d.objects:
  S.collection.objects.link(item);item.parent=root;item.hide_render=False
  if 'Ticket' in item.name:item.location=(.0605,-.080435,.123)
  else:
   bag=item
   pose=bag.data.shape_keys.key_blocks
   pose['Grip • gather loops'].value=float(k.startswith('Turn'))
   pose['Rest • lean to left'].value=float(not k.startswith('Turn'))
 b.context.view_layer.update()
 pts=[bag.matrix_world@v.co for v in bag.data.vertices if abs(v.co.z)<.00001]
 if not k.startswith('Turn'):
  top=D.objects['P15 Market Unit tea counter' if k=='B1' else 'Credenza top']
  hits=sum(top.ray_cast(top.matrix_world.inverted()@(v+V((0,0,.003))),(0,0,-1),distance=.00302)[0] for v in pts)
  assert hits==len(pts),(hits,len(pts))
 else:hits='carry'
 with open(R/'Checks'/('P15_'+k+'.csv'),'w' if lod=='Hero' else 'a') as f:
  w=csv.writer(f,lineterminator='\n')
  if lod=='Hero':w.writerow('LOD Anchor_m Yaw Eye_m Aim_m Lens Foot Supported'.split())
  w.writerow([lod,xyz,yaw,eye,aim,lens,len(pts),hits])
cam=D.objects.new('CDL P15 '+k,D.cameras.new(k));S.collection.objects.link(cam);S.camera=cam;cam.data.lens=lens;cam.location=eye;cam.rotation_euler=(V(aim)-V(eye)).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';S.cycles.samples=6;S.cycles.max_bounces=3;S.cycles.use_denoising=False;S.render.use_compositing=False
S.render.resolution_x=960;S.render.resolution_y=576;S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG'
S.render.filepath=os.environ['OUT']+'/CDL_v03_P15'+k+'.png';exec((R/'Source/passes.py').read_text());clean(S,S.render.filepath,prepare(S))
