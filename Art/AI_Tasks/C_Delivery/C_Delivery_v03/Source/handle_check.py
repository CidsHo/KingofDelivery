"""Inspect the full and relaxed grip targets and the 9 intermediate positions."""
from pathlib import Path
import bpy as b,csv
import numpy as np
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parents[1]
o=b.data.objects['SM_KOD_CDL_Bag_Hero_v03']
m=o.data
def indexes(name):
    idx=o.vertex_groups[name].index
    return {v.index for v in m.vertices if any(g.group==idx for g in v.groups)}
loops=[indexes(side+' paper twist') for side in ['Front','Back']]
loops_faces=[[list(t.vertices) for t in m.loop_triangles if t.vertices[0] in ids] for ids in loops]
base=np.array([tuple(v.co) for v in m.vertices])
others=[i for i in range(len(base)) if i not in loops[0] and i not in loops[1]]
with (R/'Checks/Handles.csv').open('w',encoding='utf-8-sig') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['Key','Factor','Height_cm','BodyShift_mm','FrontToBackHits','FrontTopY_cm','BackTopY_cm'])
    for key in list(m.shape_keys.key_blocks)[1:]:
        end=np.array([tuple(v.co) for v in key.data])
        assert len(end)==len(base)
        for u in np.linspace(0,1,11):
            v=base+u*(end-base)
            move=np.max(abs(v[others]-base[others]))*1000
            tree=[BVHTree.FromPolygons(v.tolist(),ts,all_triangles=True) for ts in loops_faces]
            hits=len(tree[0].overlap(tree[1]))
            high=[v[list(idx)] for idx in loops]
            y=[a[np.argmax(a[:,2]),1]*100 for a in high]
            w.writerow([key.name,round(u,1),round(max(v[:,2])*100,3),move,hits,*[round(q,3) for q in y]])
            assert move<.00001 and not hits and max(v[:,2])<.39
