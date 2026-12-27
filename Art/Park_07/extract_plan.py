"""Blender • gather a real plan view below the ceiling. Run after assembly in object mode."""
import bpy as b, numpy as np, math, json,zlib
from mathutils import Vector as V
from pathlib import Path
R=Path(__file__).resolve().parent
s=b.context.scene
assert s.get('P07')
s.frame_set(660)
box=[];palette={};vnum=0
for it in b.context.evaluated_depsgraph_get().object_instances:
 o=it.object
 if o.type!='MESH' or o.hide_render:continue
 mt=it.matrix_world.copy()
 corners=np.array([mt@V(q) for q in o.bound_box]);lo=corners.min(axis=0);hi=corners.max(axis=0)
 if lo[2]>=48.49 or hi[2]<46.801 or lo[0]<-30.4 or lo[1]<-42.4 or hi[0]>6.4 or hi[1]>-5.6:continue
 data=o.original.data
 if not isinstance(data,b.types.Mesh) or len(data.vertices)>120000:continue
 if max((hi-lo)[:2])<.045:continue
 pts=np.empty(len(data.vertices)*3,dtype='f');data.vertices.foreach_get('co',pts)
 pts=pts.reshape(-1,3)@np.asarray(mt.to_3x3()).T+np.asarray(mt.translation)
 cols=[]
 for ma in o.material_slots:
  m=ma.material
  if not m:cols.append('888888');continue
  if m.name not in palette:
   color=list(m.diffuse_color)[:3]
   if m.use_nodes:
    node=m.node_tree.nodes.get('Principled BSDF')
    if node and not node.inputs['Base Color'].is_linked:color=list(node.inputs['Base Color'].default_value)[:3]
   rgb=''.join('%02x'%int(255*min(1,max(0,q)**.455)) for q in color)
   if any(n in m.name.lower() for n in ['glass','glazing','glaze']):rgb='779ead'
   palette[m.name]=rgb
  cols.append(palette[m.name])
 for face in data.polygons:
  if len(face.vertices)<3:continue
  p=pts[list(face.vertices)]
  mn=p.min(0);mx=p.max(0)
  if mx[2]<46.8007 or mn[2]>49.87 or mx[0]-mn[0]<.005 or mx[1]-mn[1]<.005:continue
  xy=p[:,:2];new=np.roll(xy,1,axis=0)
  ar=.5*abs(np.sum(new[:,0]*xy[:,1]-new[:,1]*xy[:,0]))
  if ar<.00055:continue
  if mn[2]>48.475 and not (len(p)==4 and mx[2]<49.825 and ar<9 and 'ceiling' not in o.name.lower()):continue
  col=cols[face.material_index] if len(cols)>face.material_index else 'cdcdc5'
  box.append([round((mx[2]-46.8)*1000),col,[(round((x+30)*1000),round((-6-y)*1000)) for x,y in xy]])
  vnum+=len(p)
print('PLAN',len(box),vnum,flush=True)
(R/'Checks/Plan.zlib').write_bytes(zlib.compress(json.dumps(box,separators=(',',':')).encode(),7))
