"""Blender 4.3, load the complete P06_A12 world, run this with -t 1. No save, no render."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
from pathlib import Path
import bpy as b,csv,numpy as np, math
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parent
s=b.context.scene
root=s.objects['P06 Parent Pantry'];H=s.objects['Hinge pivot']
if 'open_deg' not in H:
    f=R/'pantry.py'
    exec(compile(f.read_text(),str(f),'exec'),{'__file__':str(f),'__name__':'__main__'})
assert 'open_deg' in H
dg=b.context.evaluated_depsgraph_get()
rinv=root.matrix_world.inverted()
def points(v,transform):
    m=np.asarray(transform,dtype=np.float64)
    return v@m[:3,:3].T+m[:3,3]
def geo(o):
    ev=o.evaluated_get(dg)
    me=ev.to_mesh()
    try:
        verts=np.empty((len(me.vertices),3),np.float32)
        me.vertices.foreach_get('co',verts.ravel())
        tris=np.empty((len(me.loop_triangles),3),np.int32)
        me.loop_triangles.foreach_get('vertices',tris.ravel())
        return verts.astype(float),tris
    finally:ev.to_mesh_clear()
def tree(v,t):return BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
def ext(v):return v.min(axis=0),v.max(axis=0)
def obstacle(n,v,t):return n,*ext(v),v,t
mov={};static=[]
# Include real corridor objects, shared wall and all furniture. Clip to the local measurement volume.
desc=set(H.children_recursive)
for o in s.objects:
    if o.type not in ('MESH','FONT','CURVE','SURFACE') or o.hide_render or any(c.hide_render for c in o.users_collection):continue
    if o in desc:
        v,t=geo(o);mov[o]=v,t;continue
    T=rinv@o.matrix_world
    box=np.array([T@Vector(k) for k in o.bound_box]);lo,hi=ext(box)
    if (hi<(-.1,-1.6,-.05)).any() or (lo>(4.1,3.1,2.38)).any():continue
    v,t=geo(o)
    if len(t):static.append(obstacle(o.name,points(v,T),t))
print('static,moving',len(static),len(mov),flush=True)
assert any('Lunch tote' in e[0] for e in static)
assert any('Pedal' in e[0] for e in static)
assert any('Seat shell' in e[0] for e in static)
assert any('P07 Tea Latch nose' in ob.name for ob in mov)
def dynamic(deg,press=0):
    H['open_deg']=float(deg);H['press']=float(press);H.update_tag();b.context.view_layer.update()
    assert abs(H.rotation_euler.z+math.radians(deg))<1e-4,(deg,H.rotation_euler.z)
    return [obstacle(o.name,points(v,rinv@o.matrix_world),t) for o,(v,t) in mov.items()]
names=[e[0] for e in static]
low=np.array([e[1] for e in static]);high=np.array([e[2] for e in static])
cache={}
def gettree(j):
    if j not in cache:cache[j]=tree(*static[j][-2:])
    return cache[j]
def in_box(items,lo,hi):
    bad=[]
    for name,a,c,v,t in items:
        if not ((c>lo).all() and (a<hi).all()):continue
        # Each triangle bounding box intersects the path body or is rejected. Conservative test.
        f=v[t]
        if ((f.min(axis=1)<hi).all(axis=1)&(f.max(axis=1)>lo).all(axis=1)).any():bad.append(name)
    return bad
def scan(deg,press):
    shape=dynamic(deg,press)
    candidates=0;hits=[]
    for name,a,c,v,t in shape:
        cand=np.nonzero(((c>low).all(axis=1)&(a<high).all(axis=1)))[0]
        if not len(cand):continue
        candidates+=len(cand);d=tree(v,t)
        for j in cand:
            if d.overlap(gettree(j)):hits.append(name+' / '+names[j])
    passage=in_box(shape,np.array([1.7,-.18,.014]),np.array([2.3,1.15,2.1]))
    nose=next(e for e in shape if e[0]=='P07 Tea Latch nose')
    panel=next(e for e in shape if e[0].startswith('Door leaf'))
    return [deg,press,round(math.degrees(H.rotation_euler.z),4),len(shape),len(static),candidates,len(hits),' | '.join(hits),int(not passage),' | '.join(passage),*[round(1000*float(q),3) for q in (*panel[1][:2],*panel[2][:2],*nose[1][:2],*nose[2][:2])]]
def save(name,head,rows):
    with (R/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(head);w.writerows(rows)
rows=[scan(a,0) for a in range(0,165,2)]
header=['AngleDeg','ManualPress','PivotZDeg','Moving','Fixed','AabbPairs','SurfaceHits','Pairs','Straight600Clear','BlockedBy']+[k+a+'mm' for k in ['Leaf','Nose'] for a in ['X0','Y0','X1','Y1']]
save('Swing',header,rows)
rows2=[scan(0,v) for v in [0,.25,.5,.75,1]]+[scan(i*.01,0) for i in range(1,21)]+[scan(i*.1,0) for i in range(3,21)]
save('Latch',header,rows2)
for group in [rows,rows2]:
    print('Samples',len(group),'hits',len([r for r in group if r[6]]),'pairs',set(r[7] for r in group),flush=True)
print('Passage',next(r[0] for r in rows if r[8]),'Closed',rows[0],flush=True)
# Direct-light path check across all four rebate edges with symmetric oblique ray families.
def section(items):
    region=[e for e in items if (e[1]<=(2.610,.13,2.30)).all() and (e[2]>=(1.39,-.145,-.02)).all()]
    verts=[];faces=[]
    for n,a,c,v,t in region:
        faces.append(t+len(verts));verts.extend(v)
    return tree(np.array(verts),np.concatenate(faces))
# 1 mm pitch along the frame, 5 test rows per edge, sampled at the closed-door face.
raylist=[]
for gap in [.0005,.002,.004,.007,.009]:
    for i in range(899):
        x=1.5505+(i+.5)*.001
        raylist.extend([(x,gap),(x,2.158-gap)])
    for i in range(2158):
        z=(i+.5)*.001
        raylist.extend([(1.5505+gap,z),(2.4495-gap,z)])
def count_light(use):
    geo=section(use);rays=[]
    for dx,dz in [(0,0),(.58,0),(-.58,0),(0,.47),(0,-.47)]:
        direct=Vector((dx,1,dz));distance=.27*direct.length;direct.normalize()
        gaps=[]
        for x,z in raylist:
            src=Vector((x-.1385*dx,-.16,z-.1385*dz))
            if geo.ray_cast(src,direct,distance)[0] is None:gaps.append((x,z))
        rays.append([dx,dz,len(raylist),len(gaps),';'.join(f'{x:.4f},{z:.4f}' for x,z in gaps[:4])])
    return rays
closed=dynamic(0)
rays=count_light(static+closed)
save('SealRays',['RayDXperY','RayDZperY','Samples','Unblocked','ExamplesXZ_m'],rays)
print('Seal checks',rays,flush=True)
# P06 Tea route in room-local metres, from the south branch into the room and to the sink.
opened=dynamic(164)
physical=static+opened
prisms=[('HallToSink',(1.7,-1.4,.014),(2.30,2.0,2.1)),('ApproachSink',(.95,1.40,.014),(2.30,2.,2.1)),
 ('BarApproach',(1.12,1.33,.014),(2.30,1.93,2.1)),
 ('BarToSink',(.95,1.33,.014),(1.72,2.0,2.1))]
paths=[]
for title,low,high in prisms:
    blocked=in_box(physical,np.asarray(low),np.asarray(high))
    paths.append([title,*low,*high,len(blocked),' | '.join(blocked)])
save('TeaPath',['Section','Xmin_m','Ymin_m','Zmin_m','Xmax_m','Ymax_m','Zmax_m','Candidates','Detail'],paths)
print('Walk',paths,flush=True)
# Conservative rotating body box: 60 cm shoulder span, 48 cm depth, yaws from bar to sink.
C=np.array([1.42,1.63])
possible=[(n,a[:2],c[:2]) for n,a,c,v,t in physical if c[2]>.014 and a[2]<2.1]
bounds=sorted((np.linalg.norm(np.maximum(0,np.maximum(a-C,C-c))),n) for n,a,c in possible)
turns=[]
for deg in range(0,91,2):
    bearing=math.radians(deg)
    dx=np.array([-math.cos(bearing),math.sin(bearing)])
    dy=np.array([math.sin(bearing),math.cos(bearing)])
    axes=[np.array([1.,0]),np.array([0,1.]),dx,dy]
    hits=[]
    for n,a,c in possible:
        mid=(a+c)*.5-C;half=(c-a)*.5
        if all(abs(float(mid@q))<=float(half@abs(q))+.24*abs(float(dx@q))+.30*abs(float(dy@q)) for q in axes):hits.append(n)
    turns.append([deg,1420,1630,round(1000*bounds[0][0],2),bounds[0][1],round(1000*(bounds[0][0]-math.hypot(.24,.30)),2),len(hits),' | '.join(hits)])
save('Turn',['ClockwiseFromBarDeg','LocalX_mm','LocalY_mm','ObstacleAabbDistance_mm','Nearest','DiscMarginLowerBound_mm','Candidates','Detail'],turns)
print('TURN',turns[0],max(r[-2] for r in turns),flush=True)
