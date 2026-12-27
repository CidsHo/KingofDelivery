import bpy as b, csv, json, os, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene;r=s.objects['C01 | Controls']
def state(glass,closed,shell=1):
 r['GlassSet']=float(glass);r['Closed']=float(closed);r['Shell']=float(shell)
 r.update_tag();b.context.view_layer.update()
def geom(o):
 d=o.evaluated_get(b.context.evaluated_depsgraph_get());m=d.to_mesh()
 v=np.empty(len(m.vertices)*3,dtype='f');m.vertices.foreach_get('co',v)
 v=v.reshape(-1,3)@np.array(d.matrix_world.to_3x3()).T+np.array(d.matrix_world.translation)
 a=np.empty(len(m.loop_triangles)*3,dtype='i');m.loop_triangles.foreach_get('vertices',a);d.to_mesh_clear()
 return v,a.reshape(-1,3)
def hit(l,h,a,c):return (h>a).all() and (l<c).all()
def candidates(o):
 box=[o.matrix_world@Vector(i) for i in o.bound_box]
 return hit(np.min(box,0),np.max(box,0),lo,hi)
lo=np.array([-1.3,-40,.014]);hi=np.array([-.7,-31.5,2.1])
rows=[];allhits={}
for glass in [0,1]:
 for shut in [0,1]:
  state(glass,shut);hits=[]
  for o in s.objects:
   if o.type!='MESH' or o.hide_render or not candidates(o):continue
   v,f=geom(o)
   if ((v[f].max(1)>lo).all(1)&(v[f].min(1)<hi).all(1)).any():hits.append(o.name)
  lights={o.name:o.data.energy for o in s.objects if o.type=='LIGHT'}
  public=sum(w for k,w in lights.items() if 'Public' in k);inside=sum(lights.values())-public
  led=b.data.materials['M_B03_C01_LED'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
  assert bool(shut)==bool(hits) and public>0 and (not shut or inside==led==0)
  rows.append([glass,shut,len(hits),inside,public,led,'BLOCKED' if hits else 'OPEN'])
  allhits[str((glass,shut))]=hits
with open('QA/C01_Route.csv','w') as f:
 w=csv.writer(f);w.writerow(['GlassSet','Closed','Hits','ShopAndSign_W','Public_W','ShelfEmission','Walk']);w.writerows(rows)
state(1,0,0)
assert all(o.hide_render for o in s.objects if 'Shell' in o.name or 'PublicStudy' in o.name)
state(1,0)
pack=[]
for o in [ob for g in ['Glassware','Tables','Islands','Till','Shelf tickets'] for ob in b.data.collections['04 | '+g].objects]:
 if 'Insert' in o.name:continue
 v,t=geom(o);pack.append((o.name,v.min(0),v.max(0),BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)))
over=[]
for i,(n,l,h,tree) in enumerate(pack):
 for name,a,c,other in pack[:i]:
  if hit(l,h,a,c) and tree.overlap(other):over.append([name,n])
json.dump(dict(route=allhits,goods=len(pack),merchandise_contacts=over,missing=[im.name for im in b.data.images if im.source=='FILE' and im.users and not im.packed_file and not os.path.exists(b.path.abspath(im.filepath))]),open('QA/C01_Check.json','w'),indent=2)
print('contacts',over)
