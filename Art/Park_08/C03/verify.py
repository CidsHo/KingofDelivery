"""Geometric read-back of a saved C03. Blender 4.3.2, no save."""
from pathlib import Path
import csv, bpy as b, numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from itertools import combinations
base=Path(__file__).resolve().parent
s=b.context.scene
c=s.objects['CTRL C03']
keys=('Closed','Interior','Sign')
assert [c[k] for k in keys]==[1.,1.,1.] and all(o==c or o.parent==c for o in s.objects)
assert all(i.packed_file for i in b.data.images if i.source=='FILE')
def switch(cl,it,sg):
    for k,v in zip(keys,(cl,it,sg)):c[k]=float(v)
    c.update_tag()
    b.context.view_layer.update()
def emission(n):
    return b.data.materials['C03 '+n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
def dims(o):
    me=o.data
    coords=np.empty(len(me.vertices)*3,'f')
    me.vertices.foreach_get('co',coords)
    mat=np.array(o.matrix_world)
    points=coords.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
    tri=np.empty(len(me.loop_triangles)*3,'i')
    me.loop_triangles.foreach_get('vertices',tri)
    return points,tri.reshape(-1,3)
def write(name,title,rows):
    with (base/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(title.split())
        for row in rows:w.writerow([round(float(i),5) if isinstance(i,(float,np.floating)) else i for i in row])
def narrow(low,high,maximum_y,height):
    use=(low[:,1]<=maximum_y)&(high[:,1]>=0)&(low[:,2]<height-1e-5)&(high[:,2]>.014)
    return 2*np.maximum(0,np.maximum(low[use,0]-4,4-high[use,0])).min()
fixed={};shutters=[];products={}
for o in s.objects:
    if o.type!='MESH':continue
    if o.name.startswith('C03 Shutter'):
        shutters.append(o)
        continue
    xyz,tri=dims(o)
    fixed[o.name]=(xyz,tri)
    if o.name.startswith(('C03 Spinner ','C03 Weekender ','C03 Tote ')) and not o.name.startswith('C03 Spinners bay'):
        products[o.name]=(xyz,tri)
assert len(shutters)==50
alltri=np.concatenate([v[f] for v,f in fixed.values()])
l,h=alltri.min(axis=1),alltri.max(axis=1)
print('bounds',l.min(axis=0),h.max(axis=0),'products',len(products),flush=True)
assert np.all(l.min(axis=0)>=(-.0001,-.0001,-.1)) and np.all(h.max(axis=0)<=(8.0001,7.8001,4.8001))
door=narrow(l,h,.48,3.5)
walk=narrow(l,h,4.5,2.1)
assert door>=2.58 and walk>=.6
print('widths',door,walk,flush=True)
rows=[]
for idx in range(21):
    value=idx*.05
    interior=(idx%3)/2
    sign=(idx%4)/3
    switch(value,interior,sign)
    int_w=sign_w=0
    for o in s.objects:
        if o.type=='LIGHT':
            if o.name=='C03 Entry glow':sign_w+=o.data.energy
            else:int_w+=o.data.energy
    assert abs(sign_w-19*sign)<1e-3 and abs(int_w-1516*interior)<.001,(sign_w,int_w)
    assert abs(emission('Interior LED')-5.5*interior)<1e-4 and abs(emission('Fascia opal')-3.9*sign)<1e-4
    shutter=np.concatenate([dims(o)[0] for o in shutters])
    clear=shutter[:,2].min()
    assert abs(clear-(1-value)*3.5)<.0001
    assert shutter[:,0].min()<=2.681 and shutter[:,0].max()>=5.319
    passable=clear>2.1+.0001
    rows.append((value,clear,door,walk if passable else 0.,'OPEN' if passable else 'BLOCKED',interior,int_w,sign,sign_w))
switch(1,1,1)
# Surface contacts are checked against the supporting plinth. Product-vs-product checks
# compare triangles only between distinct SKUs. No arm, navmesh or physics assumptions.
def tree(data):
    v,f=data
    return BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)
bounds={key:(v.min(axis=0),v.max(axis=0)) for key,(v,f) in products.items()}
trees={key:tree(data) for key,data in products.items()}
errors=[]
for a,bb in combinations(products,2):
    if np.all(bounds[a][0]<bounds[bb][1]) and np.all(bounds[a][1]>bounds[bb][0]):
        if trees[a].overlap(trees[bb]):errors.append((a,bb))
furniture={n:tree(data) for n,data in fixed.items() if n not in products}
unwanted=[]
support=[]
for name,(v,f) in products.items():
    o=s.objects[name]
    bottom=float(bounds[name][0][2])
    p=V((o.location.x,o.location.y,bottom+.01))
    near=tree((v+np.array((0,0,.00005)),f))
    support_hits=[]
    for k,shape in furniture.items():
        loc=shape.ray_cast(p,V((0,0,-1)),.1)[0]
        if loc:support_hits.append((abs(bottom-loc.z),k))
        if shape.overlap(near):unwanted.append((name,k))
    gap,base_obj=min(support_hits,default=(1.,'-'))
    if abs(gap)>.003:errors.append((name,'gap',gap))
    support.append([name,o.data.name,*o.location,bottom,base_obj,gap])
print('products',len(products),'unique_triangles',sum(len(m.loop_triangles) for m in b.data.meshes if m.users),'object_triangles',sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),'errors',errors,flush=True)
print('environment intersections',unwanted,flush=True)
assert not errors and not unwanted
write('QA.csv','closed height_m fixed_width_m centered_clear_to_y450_m status_above_210cm interior int_w sign sign_w',rows)
write('Goods.csv','model mesh x_m y_m z_m min_z_m support_below_center gap_m',support)
print('C03 pass',flush=True)
