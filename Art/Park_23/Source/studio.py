"""Orthographic library thumbnails. Never move the source meshes or overwrite the catalogue."""
import bpy as b, csv, json, math, os
from pathlib import Path
from mathutils import Vector as V, Matrix as M
R=Path(__file__).resolve().parents[1]
s=b.context.scene
assert s.name=='P23 | Street details'
s.render.engine='CYCLES'
s.cycles.samples=int(os.getenv('STUDIO_SPP',6))
s.cycles.max_bounces=3;s.cycles.transparent_max_bounces=9;s.cycles.use_denoising=False
s.render.film_transparent=False
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Soft fill');s.world.use_nodes=True
sky=s.world.node_tree.nodes['Background'];sky.inputs['Color'].default_value=(.79,.854,.94,1);sky.inputs['Strength'].default_value=.821
def sun(n,strength,tint,pos):
 l=b.data.lights.new(n,'SUN');l.energy=strength;l.angle=.369;l.color=tint
 o=b.data.objects.new(n,l);s.collection.objects.link(o);o.rotation_euler=(-V(pos)).to_track_quat('-Z','Y').to_euler()
sun('North window',3.66,(1,.927,.831),(-4,4,6));sun('Rim',2.23,(.81,.875,.988),(6,2,-4))
c=b.data.cameras.new('Catalogue');c.type='ORTHO';c.ortho_scale=20
o=b.data.objects.new('Catalogue',c);s.collection.objects.link(o);s.camera=o;o.location=(0,0,9)
metadata=[]
for index,row in enumerate(csv.DictReader((R/'Parts/Index.csv').open(encoding='utf-8-sig'))):
 o=s.objects[row['Name']];mesh=o.data;assert not mesh.is_missing
 x,y=index%10,index//10
 eye=V((.771,-1.913,.835))
 if float(row['Height_m'])<.066:eye.z=2.4
 if 'Spine' in row['Name']:eye.x=1.78
 rot=(-eye).to_track_quat('-Z','Y').inverted().to_matrix().to_4x4()
 pts=[rot@v.co for v in mesh.vertices]
 low=V(tuple(min(t)for t in zip(*pts)));high=V(tuple(max(t)for t in zip(*pts)))
 sc=1.568/max((high-low)[:2])
 o.matrix_world=M.Translation(V((x*2-9,8-y*2,0))-(low+high)*sc*.5)@M.Scale(sc,4)@rot
 metadata.append(dict(id=row['Name'],x=x,y=y,triangles=len(mesh.loop_triangles),materials=len(mesh.materials)))
assert len(metadata)==87
(R/'Parts/Atlas.json').write_text(json.dumps(metadata,indent=1))
s.render.resolution_x=1920;s.render.resolution_y=1728;s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.render.image_settings.color_mode='RGB'
s.render.filepath=str(R/'Parts/Atlas.jpg')
b.ops.render.render(write_still=True)
print('SHELF',len(metadata))
