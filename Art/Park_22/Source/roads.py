"""Re-open eight flush side-street connections in the original bundled kerb strips."""
from pathlib import Path
import bpy as b,bmesh,json
from mathutils import Vector as V
R=Path(__file__).resolve().parents[1]
b.context.preferences.filepaths.save_version=0
reports=[]
for o in b.data.collections['P12 03 Crossing surfaces'].objects:
 if o.type!='MESH':continue
 size=o.dimensions;along=0 if size.x>size.y else 1
 ctr=sum((o.matrix_world@V(p)for p in o.bound_box),V())/8
 axis=1-along;cen=min((61,-67) if along==0 else (-92,76),key=lambda t:abs(ctr[axis]-t))
 bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
 for location in ([-176.,168.] if along==0 else [-128.,152.]):
  N=V();N[along]=1
  for v in (location-3.105,location+3.105):
   bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_no=N,plane_co=N*v,dist=.0001)
  faces=[f for f in bm.faces if abs(f.calc_center_median()[along]-location)<3.105 and abs(f.calc_center_median()[axis]-cen)>5.7]
  reports.append([cen,location,len(faces)])
  bmesh.ops.delete(bm,geom=faces,context='FACES')
 bm.transform(o.matrix_world.inverted_safe());bm.to_mesh(o.data);bm.free();o.data.update()
# Preserve the P13 background models but keep their feet clear of the outgoing roads.
changes=[]
for o in b.data.collections['Outer skyline beyond 225x175'].objects:
 if o.type!='MESH' or o.dimensions.x>100:continue
 x,y=o.location[:2];w,d,h=o.dimensions
 if abs(x)>225:
  for c in (-67,61):
   if abs(y-c)<d/2+9:y=c+(1 if y>=c else -1)*(d/2+10)
 elif abs(y)>175:
  for c in (-92,76):
   if abs(x-c)<w/2+9:x=c+(1 if x>=c else -1)*(w/2+10)
 if (x,y)!=o.location[:2]:
  changes.append([o.name,list(o.location[:2]),[x,y]]);o.location.x=x;o.location.y=y
(R/'Checks/Kerbs.json').write_text(json.dumps(dict(junctions=reports,background=changes),indent=1))
# Cut the existing planted surfaces in-place, preserving their material UVs and World transform.
cutouts=[('024',0,-145.58,-140.42),('010',1,100.37,106),('025',1,121.05,125)]
for suffix,axis,low,high in cutouts:
 o=b.data.objects['P12 Meadow.'+suffix];o.data=o.data.copy()
 bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
 N=V();N[axis]=1
 for v in [low,high]:bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_no=N,plane_co=N*v,dist=.0001)
 bmesh.ops.delete(bm,geom=[f for f in bm.faces if low<f.calc_center_median()[axis]<high],context='FACES')
 bm.transform(o.matrix_world.inverted_safe());bm.to_mesh(o.data);bm.free();o.data.update()
moves={}
def shift(label,dx,dy):
 o=b.data.objects.get(label)
 if o:
  o.location.x+=dx;o.location.y+=dy;moves[label]=[dx,dy]
shift('P13 Garden seat.059',3.3,0)
for j,dx,dy in [(0,0,22.1),(1,0,22.1),(9,0,-9.5),(10,0,-9.5),(21,0,-19.912),(33,0,-21.6),(71,22.6,0),(72,22.6,0),(91,5.2,0),(65,-3.72,0),(94,-2.89,0)]:
 for k in ('Tree','Grate'):shift('P12 '+k+(('.%03d'%j) if j else ''),dx,dy)
for k,dx,dy in [('Lamp.009',0,-9.52),('Power.011',-2.1,-21.5),('Power.023',-2.14,0),('Grove.020',4.8,-6.0),('Grove.019',0,-1.4),('Grove.053',0,-4.4),('Grove.054',0,-4.9),('Grove.056',-2.2,-4.5)]:shift('P12 '+k,dx,dy)
for j,x,y in [(17,4.3,0),(6,3.79,.3),(24,.32,0),(30,0,-3.9)]:
 shift('P13 Court tree.%03d'%j,x,y)
 shift('P13 Garden seat.%03d'%(j+6 if j==17 else j+10),x,y) if j in [17,24] else None
(R/'Checks/Verge.json').write_text(json.dumps(dict(cutouts=cutouts,moves=moves),indent=1))

# Replace placeholder cones with perennial instancing in the neighbourhood master.
for o in list(b.data.objects):
 if not o.name.startswith('P12 Meadow') or o.type!='MESH':continue
 o.data=o.data.copy();bm=bmesh.new();bm.from_mesh(o.data)
 bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index>=3],context='FACES')
 bm.to_mesh(o.data);bm.free();o.data.update()
b.ops.wm.save_as_mainfile(filepath=str(R/'Scenes/Ground.blend'),compress=True)
