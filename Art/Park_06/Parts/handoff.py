"""Blender 4.3.2. Run in background against Bilingual_01/Scenes/Meeting.blend, no saves."""
from pathlib import Path
import csv
import bpy as b
from mathutils import Vector
from mathutils.bvhtree import BVHTree

root = Path(__file__).resolve().parent
assert b.app.background and Path(b.data.filepath).name == 'Meeting.blend'
s = b.context.scene
s.frame_set(1)
assert 'P06 | 1207 | Materials review' not in b.data.collections
exec((root/'meeting.py').read_text(encoding='utf-8'), {'__name__':'__main__'})
items = {o.name.split('_')[3] + ('2' if o.name.endswith('.001') else ''):o
         for o in b.data.collections['23 | Delivery'].objects}
drop = (2.,1.812,.75)
to_park = lambda p:(-10.90+p[1], -31.45-p[0], 46.8+p[2])
# Expected offsets from Rooms_02/drop.py. Fail on a moved asset instead of moving it back.
expected = {'Bag':(0,0,0), 'Ticket':(.0605,-.080435,.123),
            'Tray':(0,0,0), 'Cup':(-.06,0,.0055), 'Cup2':(.06,0,.0055)}
assert set(items)==set(expected)
low,high=(1.83,1.702,.75),(2.17,1.922,1.20)
def geometry(o,dg):
    ev=o.evaluated_get(dg)
    mesh=ev.to_mesh()
    pts=[ev.matrix_world@p.co for p in mesh.vertices]
    tris=[tuple(tri.vertices) for tri in mesh.loop_triangles]
    ev.to_mesh_clear()
    return pts,tris
def tree(data,dz=0):
    p,f=data
    return BVHTree.FromPolygons([q+Vector((0,0,dz)) for q in p] if dz else p,f,all_triangles=True)
def top(x,y):
    pt=desk.ray_cast(Vector((x,y,1.35)),Vector((0,0,-1)),1.0)[0]
    assert pt is not None,(x,y)
    return pt.z
def bounds(points):
    return [[fn(p[i] for p in points) for i in range(3)] for fn in (min,max)]
def combine(fixed,sub):
    p,f=sub
    n=len(fixed[0])
    fixed[0].extend(p)
    fixed[1].extend((a+n,c+n,d+n) for a,c,d in f)

result=[]
for t,kit in [(61,['Bag','Ticket']),(91,['Tray','Cup','Cup2'])]:
    s.frame_set(t)
    dg=b.context.evaluated_depsgraph_get()
    assert set(kit)=={k for k,o in items.items() if not o.hide_render and not o.hide_viewport}
    board=s.objects['Boardroom table']
    panel=geometry(board,dg)
    desk=tree(panel)
    front=min(p.y for p in panel[0])
    level=top(*drop[:2])
    assert abs(level-drop[2])<1e-5
    rim=top(drop[0],front+.0001)
    originals=([],[])
    added=([],[])
    for o in s.objects:
        if o in items.values() or o==board or o.hide_render or o.type not in {'MESH','CURVE','FONT','SURFACE'}:continue
        if o.name.startswith('P06 1207 '):
            combine(added,geometry(o,dg))
        else:
            ev=o.evaluated_get(dg)
            mn,mx=bounds([ev.matrix_world@Vector(v) for v in ev.bound_box])
            # Cull geometry outside an expanded delivery volume. All new props are tested.
            if all(mn[i]<=high[i]+.25 and mx[i]>=low[i]-.25 for i in range(3)):
                combine(originals,geometry(o,dg))
    old,new=tree(originals),tree(added)
    data={k:geometry(items[k],dg) for k in kit}
    trees={k:tree(g) for k,g in data.items()}
    for k in kit:
        pts=data[k][0]
        assert (items[k].matrix_world.translation-Vector(expected[k])-Vector(drop)).length<1e-5,(k,'moved')
        assert all(low[i]-.00001<=p[i]<=high[i]+.00001 for p in pts for i in range(3)),k
        assert not trees[k].overlap(old) and not trees[k].overlap(new),k
        assert not tree(data[k],.00002).overlap(desk),k
    # Same 0.02 mm contact tolerance for the removable cups as in the original drop test.
    if t==61:assert not trees['Bag'].overlap(trees['Ticket'])
    else:
        for c in ('Cup','Cup2'):assert not trees['Tray'].overlap(tree(data[c],.00002))
        assert not trees['Cup'].overlap(trees['Cup2'])
    bottom=data[kit[0]][0]
    contacts=[v for v in bottom if abs(v.z-level)<.00001]
    assert contacts and abs(min(v.z for v in bottom)-level)<.00001
    assert all(abs(top(v.x,v.y)-v.z)<.00001 for v in contacts)
    pts=[v for k in kit for v in data[k][0]]
    mn,mx=bounds(pts)
    area=min(min(mn[i]-low[i],high[i]-mx[i]) for i in (0,1))
    row=[t,'+'.join(kit),*drop,*to_park(drop),level,front,rim,drop[1]-front,mn[1]-front,area,high[2]-mx[2],len(contacts),len(originals[1]),len(added[1]),0,0,0]
    row=[round(v,6) if type(v)==float else v for v in row]
    result.append(row)
    print('P06 delivery',row,flush=True)
s.frame_set(1)
with (root/'Handoff.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('Frame Kit LocalX_m LocalY_m LocalZ_m ParkX_m ParkY_m ParkZ_m TopZ_m FrontY_m RimZ_0p1mm_in_m AnchorToEdge_m MinEdgeGap_m MinXYreserve_m Headroom_m GroundedVertices RoomTriangles DressingTriangles RoomHits DressingHits KitHits'.split())
    w.writerows(result)
