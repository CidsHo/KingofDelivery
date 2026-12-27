"""Read back preview geometry and driver curves. Run on P06 or the assembled P07; no .blend write."""
import bpy as b
import csv
import numpy as np
from pathlib import Path
from itertools import product
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view

here=Path(__file__).resolve().parent
s=b.context.scene
clock=s.frame_current
cam_before=s.camera
if 'CTRL P07 Delivery' not in s.objects:
    src=here/'delivery.py'
    exec(compile(src.read_text(),str(src),'exec'),{'__file__':str(src),'__name__':'__main__'})
c=s.objects['CTRL P07 Delivery']
folder=b.data.collections['P07 | Deliveries 036 + 037']
inventory=[o for o in folder.objects if o.type=='MESH']
assert c['mode']==0 and c['progress']==0
def state(mode,progress):
    c['mode']=mode
    c['progress']=float(progress)
    c.update_tag()
    b.context.view_layer.update()
    expected={f'P07 {mode%100:03} {k}' for k in (['Tray','Cup','Cup2'] if mode>100 else ['Bag','Ticket'])} if mode else set()
    assert expected=={o.name for o in inventory if not o.hide_render}=={o.name for o in inventory if not o.hide_viewport}
    return [o for o in inventory if o.name in expected]
def points(obj):
    return [obj.matrix_world@Vector(q) for q in obj.bound_box]
def box(points):
    a=np.asarray(points)
    return np.min(a,axis=0),np.max(a,axis=0)
def scene_mesh(obj,graph):
    ev=obj.evaluated_get(graph)
    mesh=ev.to_mesh()
    pts=[ev.matrix_world@v.co for v in mesh.vertices]
    tri=[tuple(t.vertices) for t in mesh.loop_triangles]
    ev.to_mesh_clear()
    return pts,tri
def intervals(lo,hi):
    return np.minimum(lo[:-1],lo[1:]),np.maximum(hi[:-1],hi[1:])
def relief(lo,hi,other):
    l,h=other
    delta=np.maximum(0,np.maximum(l-hi,lo-h))
    return np.sqrt(np.sum(delta*delta,axis=1))
def xy_project(cam,pts):
    result=[world_to_camera_view(s,cam,q) for q in pts]
    assert min(q.z for q in result)>0
    return box([(q.x,q.y) for q in result])
def curve(o,name,i):
    fc=next(d for d in o.animation_data.drivers if d.array_index==i and d.data_path==name)
    assert fc.is_valid and all(p.interpolation=='LINEAR' for p in fc.keyframe_points)
    assert all(abs(p.co.x*200-round(p.co.x*200))<.00002 for p in fc.keyframe_points)
    return np.array([fc.evaluate(t) for t in timeline])
def pose(o):
    return np.stack([curve(o,'location',i) for i in range(3)],axis=1)

state(0,0.)
graph=b.context.evaluated_depsgraph_get()
static={}
def visible(collection):
    if not collection.hide_render:
        yield from collection.objects
        for sub in collection.children:
            yield from visible(sub)
for o in set(visible(s.collection)):
    if o in inventory or o.type not in {'MESH','FONT','CURVE','SURFACE'} or o.hide_render:continue
    lo,hi=box(points(o))
    if hi[2] < 47.50 or lo[2]>48.5:continue
    if (hi[0]>2.3 and lo[0]<5.7 and hi[1]>-30.2 and lo[1]<-26.1) or (hi[0]>-13. and lo[0]<-8.5 and hi[1]>-34.1 and lo[1]<-31.8):
        if o.type=='MESH' and hi[0]-lo[0]>20 and hi[1]-lo[1]>20:
            # The four facade runs are one batch enclosing every room. Bound each
            # triangle before culling, so only spatially relevant pieces enter the test.
            ev=o.evaluated_get(graph)
            mesh=ev.data
            co=np.empty(len(mesh.vertices)*3,'f')
            mesh.vertices.foreach_get('co',co)
            tri=np.empty(len(mesh.loop_triangles)*3,'i')
            mesh.loop_triangles.foreach_get('vertices',tri)
            world=co.reshape(-1,3)@np.asarray(ev.matrix_world.to_3x3()).T+np.asarray(ev.matrix_world.translation)
            tris=world[tri.reshape(-1,3)]
            mn,mx=tris.min(axis=1),tris.max(axis=1)
            zone=((mx[:,0]>2.3)&(mn[:,0]<5.7)&(mx[:,1]>-30.2)&(mn[:,1]<-26.1))|((mx[:,0]>-13.)&(mn[:,0]<-8.5)&(mx[:,1]>-34.1)&(mn[:,1]<-31.8))
            ix=np.flatnonzero(zone & (mx[:,2]>=47.50) & (mn[:,2]<=48.5))
            for j in ix:static[o.name+' #'+str(j)]=mn[j],mx[j]
            print('Facade triangles',o.name,len(tris),'near either path',len(ix),flush=True)
        else:
            vertices,_=scene_mesh(o,graph)
            if vertices:static[o.name]=box(vertices)
print('P07 fixed candidates',len(static),flush=True)
timeline=np.arange(201)*.005
results=[]
samples=[]
failures=[]
for mode in [36,37,136,137]:
    order=mode%100
    if order==36:
        handles=['steel.014']
        table,sign,layer='Credenza top','Data | 1206','Shop'
        target=(2.902,-27.67,47.671)
    else:
        handles=['Lever.005','Lever.006']
        table,sign,layer='Boardroom table','Room number','Alternate'
        target=(-9.088,-33.45,47.55)
    camera=s.objects[f'P07 Carry {order:03}']
    mount=s.objects[f'P07 Payload {order:03}']
    ticket=s.objects[f'P07 {order:03} Ticket']
    images=[n.image for n in ticket.active_material.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]
    print('P07',mode,'ticket',[i.name for i in images],flush=True)
    assert all(i.packed_file for i in images)
    assert all(any(f'Ticket_{layer}_{k}' in im.name or f'Ticket_{layer}_{k}' in im.filepath for im in images) for k in ('Data','Text'))
    kit=state(mode,0.)
    signlo,signhi=xy_project(camera,points(s.objects[sign]))
    _,packhi=xy_project(camera,[v for obj in kit for v in points(obj)])
    assert np.min(signlo)>0 and np.max(signhi)<1 and signlo[1]>packhi[1],(mode,signlo,signhi,packhi)
    xyz=pose(mount)
    angle=curve(mount,'rotation_euler',2)
    lift=curve(s.objects[f'P07 {order:03} Tray'],'location',2) if mode>100 else np.zeros(len(timeline))
    for tick in (0,40,68,104,138,146,160,200):
        state(mode,timeline[tick])
        assert np.max(abs(np.array(mount.matrix_world.translation)-xyz[tick]))<.00001
        assert abs(mount.rotation_euler.z-angle[tick])<.00001
        assert abs(camera.matrix_world.translation.z-48.33)<.00001
        if tick>=160:assert np.max(abs(xyz[tick]-target))<.00001
        lo,hi=xy_project(camera,[v for obj in kit for v in points(obj)])
        samples.append([mode,timeline[tick],*camera.matrix_world.translation,np.degrees(camera.rotation_euler.z),90-np.degrees(camera.rotation_euler.x),*xyz[tick],lift[tick],np.degrees(angle[tick]),*lo,*hi])
    graph=b.context.evaluated_depsgraph_get()
    inverse=mount.matrix_world.inverted()
    local=[]
    faces=[]
    for obj in kit:
        pts,tris=scene_mesh(obj,graph)
        n=len(local)
        faces.extend((a+n,b_+n,d+n) for a,b_,d in tris)
        local.extend(inverse@p for p in pts)
    # Enclose each rigid mesh cluster in a moving oriented box. Swept bounds include
    # a circular chord error term for the yaw and a separate 0.02 mm numeric pad.
    bases=np.asarray(list(product(*zip(*box(local)))))
    co,si=np.cos(angle)[:,None],np.sin(angle)[:,None]
    xx=xyz[:,0,None]+co*bases[:,0]-si*bases[:,1]
    yy=xyz[:,1,None]+si*bases[:,0]+co*bases[:,1]
    zz=xyz[:,2,None]+lift[:,None]+bases[:,2]
    grid=np.stack((xx,yy,zz),axis=2)
    lo,hi=intervals(grid.min(axis=1),grid.max(axis=1))
    pad=(np.max(np.linalg.norm(bases[:,:2],axis=1))*np.diff(angle)**2/8)[:,None]+.00002
    lo-=pad
    hi+=pad
    dist={k:relief(lo,hi,v) for k,v in static.items()}
    minima=sorted((min(v),k,float(timeline[v.argmin()])) for k,v in dist.items() if k!=table and k not in handles)
    print(mode,'obstacles',minima[:5],static[minima[0][1]],grid[50][0],flush=True)
    if minima[0][0]<=0:failures.append((mode,minima[:6]))
    handle_min,hn,ht=min((min(dist[k]),k,int(dist[k].argmin())) for k in handles)
    # A genuine pair of surface points provides an upper bound on the continuous minimum.
    handle_pts,_=scene_mesh(s.objects[hn],graph)
    close=float('inf')
    for index in range(max(0,ht-2),min(len(timeline),ht+4)):
        loc=Vector(xyz[index])+Vector((0,0,lift[index]))
        rot=Matrix.Rotation(angle[index],3,'Z')
        moved=BVHTree.FromPolygons([rot@q+loc for q in local],faces,all_triangles=True)
        close=min(close,min(moved.find_nearest(q)[3] for q in handle_pts))
    print("handle",hn,handle_min,close,static[hn],flush=True)
    assert handle_min>0 and close>=handle_min,(hn,handle_min,close)
    deskpts,desktris=scene_mesh(s.objects[table],graph)
    support=BVHTree.FromPolygons(deskpts,desktris,all_triangles=True)
    top=max(p.z for p in deskpts)
    assert abs(top-target[2])<.00001 and np.min(grid[:,:,2])>=top-.00002
    foot=grid[-1]
    if order==36:edge=max(p.y for p in deskpts)-max(foot[:,1])
    else:edge=min(foot[:,0])-min(p.x for p in deskpts)
    assert edge>0
    contacts=0
    for obj in kit:
        for q in scene_mesh(obj,graph)[0]:
            if abs(q.z-top)<.00001:
                hit=support.ray_cast(q+Vector((0,0,.1)),Vector((0,0,-1)),.2)[0]
                assert hit and abs(hit.z-q.z)<.00001
                contacts+=1
    assert contacts>0
    results.append([mode,hn,timeline[ht],handle_min,close,table,edge,top,contacts,dist[table][:146].min(),*minima[0],signlo[1]-packhi[1]])
    print('PASS',results[-1],flush=True)
state(0,0.)
assert s.frame_current==clock and s.camera==cam_before
assert not failures,failures
def report(file,title,rows):
    with (here/file).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(title.split())
        w.writerows([[round(float(x),6) if isinstance(x,(float,np.floating)) else x for x in r] for r in rows])
report('Checks.csv','mode handle handle_interval_start handle_clear_lower_m handle_clear_upper_m table edge_clear_lower_m top_z_m contact_vertices table_clear_to_p073_lower_m obstacle_clear_lower_m nearest_box obstacle_interval_start entry_sign_vertical_gap_ratio',results)
report('Views.csv','mode progress eye_x_m eye_y_m eye_z_m yaw_deg down_deg mount_x_m mount_y_m mount_z_m tray_lift_m pack_yaw_deg ndc_left ndc_bottom ndc_right ndc_top',samples)
print('P07 checked',b.data.filepath,'at',s.frame_current,'aspect',s.render.resolution_x,s.render.resolution_y,flush=True)
