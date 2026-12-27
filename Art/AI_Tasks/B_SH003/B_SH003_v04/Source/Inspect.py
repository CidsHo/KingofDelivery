"""P15 non-destructive studio view of the left hand Bay120 and its reverse. Run before Render.py."""
import bpy as b,math
from mathutils import Vector as V,Matrix
s=b.context.scene
r=s.objects['C01 | Controls']
dg=b.context.evaluated_depsgraph_get()
old=list(s.objects)
pieces=[]
for o in old:
 if o.type!='MESH' or o.hide_render or o.parent!=r:continue
 x,y,z=o.location*100
 if 39.9<=x<159.95 and 726<=y<770 and (o.name.endswith('Bay120') or o.users_collection[0].name in ['04 | Glassware','04 | Joinery','04 | Backings','04 | Rear panels','04 | Shelf tickets']):
  pieces.append((o.data,o.matrix_local.copy(),o.name))
print('Bay120 / inspection:',len(pieces),[x[2] for x in pieces])
assert any('_Bay120' in n for m,t,n in pieces) and any('_Back' in n for m,t,n in pieces)
r.name='Controls | inspection'
for o in old:
 if o.type!='EMPTY':o.hide_set(True);s.collection.objects.unlink(o) if o.name in s.collection.objects else None
for c in list(s.collection.children):s.collection.children.unlink(c)
def new(n,data):
 ob=b.data.objects.new(n,data);s.collection.objects.link(ob);return ob
for pos,a in [((-1.03,.11,0),28),((.99,.08,0),207)]:
 for me,tr,n in pieces:
  src=b.data.objects[n];o=src.copy();o.parent=None;o.animation_data_clear();s.collection.objects.link(o);o.hide_render=o.hide_viewport=False;o.hide_set(False)
  o.matrix_world=Matrix.Translation(V(pos))@Matrix.Rotation(math.radians(a),4,'Z')@Matrix.Translation((-1,-7.49,0))@tr
profile=[(-7,0),(2,0)]+[(2+math.sin(i*math.pi/30),1-math.cos(i*math.pi/30)) for i in range(1,16)]+[(3,7)]
me=b.data.meshes.new('Sweep');me.from_pydata([(x,y,z) for y,z in profile for x in (-12,12)],[],[(i,i+1,i+3,i+2) for i in range(0,len(profile)*2-2,2)])
for p in me.polygons:p.use_smooth=True
m=b.data.materials.new('Neutral grey');m.diffuse_color=(.27,.31,.31,1);me.materials.append(m);new('Backdrop',me)
def aim(o,pos,to):
 o.location=pos;o.rotation_euler=(V(to)-V(pos)).to_track_quat('-Z','Y').to_euler()
for pos,size,p,c in [((-3,-2.3,4),2.6,270,(1,.83,.69)),((3,-2.55,2.4),2,210,(.76,.88,1)),((.4,1.3,3.6),1.7,290,(1,.92,.78))]:
 d=b.data.lights.new('Softbox','AREA');d.energy=p;d.size=size;d.color=c;aim(new('Softbox',d),pos,(0,0,.88))
cam=b.data.cameras.new('Inspection');cam.lens=56
aim(new('C01_Reverse',cam),(0,-7.59,1.84),(0,.04,1.09))
s.view_settings.exposure=-1.08
