"""OF_009 P06. Run Blender 4.3.2 -b OF_009.blend -t 1 --python-exit-code 1 -P pantry_swing.py.
Read-only scene study. One CSV row per two degrees of local, inward opening.
The actual object matrices at 164 degrees are rotated rigidly around the authored hinge.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import bpy as b, csv, math
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
R=Path(__file__).resolve().parent
assert Path(b.data.filepath).name=='OF_009.blend'
exec((R/'pantry.py').read_text(),{'__name__':'__main__'})
b.context.view_layer.update()
s=b.context.scene
dg=b.context.evaluated_depsgraph_get()
pivot=s.objects['Hinge pivot']
P=pivot.matrix_world.translation
angle0=float(pivot['rest_turn_degrees'])
assert abs(angle0-164)<1e-5
assert (P-Vector((2.447,.057,0))).length<.0001
assert all(abs(v)<1e-6 for v in pivot.rotation_euler)
def aabb(vertices):
    return (vertices.min(axis=0),vertices.max(axis=0))
def surface(o):
    ev=o.evaluated_get(dg)
    m=ev.to_mesh()
    try:
        verts=np.array([ev.matrix_world@v.co for v in m.vertices],dtype=np.float64)
        tris=[tuple(t.vertices) for t in m.loop_triangles]
        return verts,tris
    finally:ev.to_mesh_clear()
def bvh(v,t):
    return BVHTree.FromPolygons(v.tolist(),t,all_triangles=True,epsilon=0)
moving={o.name:surface(o) for o in pivot.children}
assert len(moving)==14 and 'Door leaf' in moving and 'Lever.001' in moving
# Preserve all original authored components and contacts within the assembly.
stationary=[]
for o in s.objects:
    if o.type not in ('MESH','CURVE','SURFACE','FONT') or o.hide_render or o.name in moving:continue
    if any(k.name.startswith('05 | Exterior') or k.hide_render for k in o.users_collection):continue
    v,t=surface(o)
    if not t:continue
    stationary.append((o.name,*aabb(v),o))
names=[a[0] for a in stationary]
lows=np.asarray([a[1] for a in stationary])
highs=np.asarray([a[2] for a in stationary])
groups={
  'Frame':[i for i,n in enumerate(names) if n in ('Frame','Frame.001','Cross rail')],
  'Walls':[i for i,n in enumerate(names) if n.startswith(('Wall base','Entry wall','Lintel','Rocker switch','Switch button'))],
  'LunchBag':[i for i,n in enumerate(names) if n.startswith('P06 Pantry / ') and n.split(' / ')[1].split('.')[0] in ('Lunch tote','Tote base tape','Zip track','Insulated flap','Outer pocket','Pocket binding','Blank fabric patch','Webbing loop','Zip pull')],
  'PedalBin':[i for i,(n,_,_,o) in enumerate(stationary) if any('PedalBin' in c.name for c in o.users_collection)],
  'Cabinets':[i for i,(n,_,_,o) in enumerate(stationary) if any('BaseUnit' in c.name or 'UpperCupboard' in c.name or 'Fridge' in c.name for c in o.users_collection)]}
print('Groups', {k:len(v) for k,v in groups.items()},flush=True)
assert all(groups.values()),groups
def solid_prism(low,high):
    v=np.array([(x,y,z) for z in [low[2],high[2]] for x,y in [(low[0],low[1]),(high[0],low[1]),(high[0],high[1]),(low[0],high[1])]])
    return BVHTree.FromPolygons(v.tolist(),[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
# End inside before all tea-making or other activity. Check only whether the moving assembly intrudes.
pathlo=np.array((1.7,-.18,.014))
pathhi=np.array((2.3,1.15,2.1))
path=solid_prism(pathlo,pathhi)
cache={}
rows=[]
for turn in range(0,165,2):
    co,si=math.cos(math.radians(angle0-turn)),math.sin(math.radians(angle0-turn))
    M=np.array([[co,si,0],[-si,co,0],[0,0,1]])
    diffs=np.full(len(names),np.inf)
    ntest=0;hits=[];pathhits=[]
    for key,(v,t) in moving.items():
        points=(v-np.array(P))@M+np.array(P)
        lo,hi=aabb(points)
        if key=='Door leaf':
            leafbounds=lo,hi
            if turn==0:assert abs(lo[0]-1.553)<.0001 and abs(lo[1]-.035)<.0001
        gaps=np.maximum(0,np.maximum(lows-hi,lo-highs))
        lengths=np.sqrt((gaps*gaps).sum(axis=1))
        diffs=np.minimum(diffs,lengths)
        for j in np.nonzero(lengths<1e-6)[0]:
            ntest+=1
            if j not in cache:cache[j]=bvh(*surface(stationary[j][3]))
            if bvh(points,t).overlap(cache[j]):hits.append(key+' vs '+names[j])
        if (hi>=pathlo).all() and (lo<=pathhi).all():
            if bvh(points,t).overlap(path) or ((points>=pathlo)&(points<=pathhi)).all(axis=1).any():pathhits.append(key)
    gs=[round(1000*min(diffs[idx]),3) for idx in groups.values()]
    rows.append([turn,round(angle0-turn),len(moving),len(names),ntest,len(hits),' | '.join(hits),int(not pathhits),' | '.join(pathhits),*gs,*[round(float(v)*1000,3) for corner in leafbounds for v in corner]])
with (R/'PantrySwing.csv').open('w',encoding='utf8',newline='') as file:
    w=csv.writer(file,lineterminator='\n')
    w.writerow(['OpeningDeg','PivotDeltaDeg','MovingParts','StaticParts','AabbCandidates','SurfacePairs','Intersections','Passage600ClearOfLeaf','BlockingParts']+[k+'AabbLowerBoundMM' for k in groups]+[side+axis+'MM' for side in ['LeafMin','LeafMax'] for axis in 'XYZ'])
    w.writerows(rows)
print('Maximum candidates',max(r[4] for r in rows),'total overlapping pairs',sum(r[5] for r in rows),'first centred 600 mm clearance',next((r[0] for r in rows if r[7]),None))
print('Min bounds',dict(zip(groups,[min(r[i] for r in rows) for i in range(9,14)])))
print('Example rows',rows[0],rows[-1],sep='\n')
