"""Read-only evaluations in scene space. Counts include instances, not hidden alternatives."""
import bpy as b
import json,csv,os,math,sys
from collections import Counter
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
import numpy as np
s=b.context.scene;shop='C01' if 'C01 | Controls' in s.objects else 'S03';r=s.objects[shop+' | Controls']
version='v04' if 'v04' in Path(b.data.filepath).stem else 'v03'
def stat():
 dg=b.context.evaluated_depsgraph_get()
 counts=Counter();groups={};detail=[]
 for ob in s.objects:
  if ob.type!='MESH' or ob.hide_render:continue
  m=ob.evaluated_get(dg).data;g=ob.users_collection[0].name
  d=Counter(meshes=1,tris=len(m.loop_triangles),material_slots=len(m.materials))
  counts.update(d);groups.setdefault(g,Counter()).update(d)
  detail.append([ob.name,ob.data.name,g,*[round(x*100,3) for x in ob.dimensions],d['tris'],d['material_slots'],len(m.uv_layers)])
 return dict(total=counts,groups=groups),detail
result={'scene':Path(b.data.filepath).name,'lights':len([o for o in s.objects if o.type=='LIGHT'])}
result['default'],detail=stat()
with open('QA/'+shop+'_'+version+'_Mesh.csv','w') as f:
 w=csv.writer(f);w.writerow(['Object','Mesh','Collection','Xcm','Ycm','Zcm','tris','slots','uv_sets']);w.writerows(detail)
if shop=='C01':
 r['GlassSet']=0.;r.update_tag();b.context.view_layer.update()
 result['ceramics']=stat()[0];r['GlassSet']=1.;r.update_tag();b.context.view_layer.update()
if version=='v04':
 result['controls']={}
 for key in ['Inventory','Wear','ShelfCards','RearPanels']:
  r[key]=0.;r.update_tag();b.context.view_layer.update()
  result['controls'][key]=sum(1 for ob in s.objects if ob.type=='MESH' and ob.hide_render and ob.animation_data and any(v.targets[0].data_path=='["'+key+'"]' for dr in ob.animation_data.drivers for v in dr.driver.variables))
  r[key]=1.;r.update_tag();b.context.view_layer.update()
  assert result['controls'][key]>0
 external=[]
 with open(shop+'_Textures.csv','w') as f:
  w=csv.writer(f);w.writerow(['Blender image','path','colorspace','width','height','packed'])
  for im in b.data.images:
   if im.source!='FILE' or not im.users:continue
   if not im.packed_file:
    path=Path(b.path.abspath(im.filepath));assert path.is_file(),str(path)
    external.append(im.filepath)
   w.writerow([im.name,im.filepath if not im.packed_file else 'inside blend',im.colorspace_settings.name,*list(im.size),int(bool(im.packed_file))])
 result['external']=external
 if shop=='S03':
  checked=[];zone=[];over=[];dg=b.context.evaluated_depsgraph_get();inv=r.matrix_world.inverted()
  def hit(a,c,d,e):return all(i<j for i,j in zip(a,e)) and all(i<j for i,j in zip(d,c))
  for ob in s.objects:
   if ob.type!='MESH' or ob.hide_render or 'P13_Order' in ob:continue
   mat=inv@ob.matrix_world;box=[mat@Vector(x)*100 for x in ob.bound_box]
   lo=np.min(box,0);hi=np.max(box,0)
   candidate=hit(lo,hi,[220,379,98.006],[280,429,143])
   stock=ob.users_collection[0].name in ['04 | Stock','04 | Shelf tickets']
   if not candidate and not stock:continue
   m=ob.evaluated_get(dg).data;v=np.asarray([mat@a.co*100 for a in m.vertices]);t=np.asarray([p.vertices[:] for p in m.loop_triangles])
   if candidate and ((v[t].max(1)>[220,379,98.006]).all(1)&(v[t].min(1)<[280,429,143]).all(1)).any():zone.append(ob.name)
   if stock:
    tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
    for k,a,c,tr in checked:
     if hit(lo,hi,a,c) and tree.overlap(tr):over.append([ob.name,k])
    checked.append((ob.name,lo,hi,tree))
  result['handoff_fixed']=zone;result['stock_pairs']=over;result['stock_checked']=len(checked)
with open('QA/'+shop+'_'+version+'.json','w') as f:json.dump(result,f,ensure_ascii=False,indent=2)
print(result['default']['total'])
