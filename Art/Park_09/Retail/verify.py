"""Geometric read-back of a saved P09 shop. Blender 4.3.2, no save."""
from pathlib import Path
import csv, bpy as b, numpy as np
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from itertools import combinations
base=Path(__file__).resolve().parent
s=b.context.scene
shop=s.name.split(' |')[0]
c=s.objects['CTRL '+shop]
keys=('Closed','Interior','Sign')
assert [c[k] for k in keys]==[0.,1.,1.] and all(o==c or o.parent==c for o in s.objects)
assert all(i.packed_file for i in b.data.images if i.source=='FILE')
def switch(cl,it,sg):
    for k,v in zip(keys,(cl,it,sg)):c[k]=float(v)
    c.update_tag()
    b.context.view_layer.update()
def emission(n):
    return b.data.materials[shop+' '+n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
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
    if o.name.startswith(shop+' Shutter'):
        shutters.append(o)
        continue
    xyz,tri=dims(o)
    fixed[o.name]=(xyz,tri)
    if o.name.startswith(tuple(shop+' '+n for n in ('Hanger ','Fold ','Display form ','Trek pack ','Roll '))):
        products[o.name]=(xyz,tri)
assert len(shutters)==45
alltri=np.concatenate([v[f] for v,f in fixed.values()])
l,h=alltri.min(axis=1),alltri.max(axis=1)
print('bounds',l.min(axis=0),h.max(axis=0),'products',len(products),flush=True)
assert np.all(l.min(axis=0)>=(-.0001,-.0001,-.1)) and np.all(h.max(axis=0)<=(8.0001,7.8001,4.1301))
door=narrow(l,h,.48,3.06)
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
            if o.name==shop+' Entry':sign_w+=o.data.energy
            else:int_w+=o.data.energy
    assert abs(sign_w-18*sign)<1e-3 and abs(int_w-1419*interior)<.001,(sign_w,int_w)
    assert abs(emission('Interior LED')-5.5*interior)<1e-4 and abs(emission('Fascia opal')-3.9*sign)<1e-4
    shutter=np.concatenate([dims(o)[0] for o in shutters])
    clear=shutter[:,2].min()
    assert abs(clear-(1-value)*3.06)<.0001
    assert shutter[:,0].min()<=2.681 and shutter[:,0].max()>=5.319
    passable=clear>2.1+.0001
    rows.append((value,clear,door,walk if passable else 0.,'OPEN' if passable else 'BLOCKED',interior,int_w,sign,sign_w))
switch(0,1,1)

assert all(len([o for o in s.objects if o.get('Key')==shop+'.'+t+'.'+lang])==1 for t in ('Fascia','Service') for lang in ('zh','en'))
assert len(s.objects)<1300
write(shop+'_QA.csv','closed height_m door_m centered_clear_to_y450_m status_above_210cm interior int_w sign sign_w',rows)
write(shop+'_Goods.csv','object mesh x_m y_m z_m yaw_rad',[[k,s.objects[k].data.name,*s.objects[k].location,s.objects[k].rotation_euler.z] for k in products])
print('PASS',shop,len(s.objects),sum(len(m.loop_triangles) for m in b.data.meshes if m.users),sum(len(o.data.loop_triangles) for o in s.objects if o.type=='MESH'),flush=True)
