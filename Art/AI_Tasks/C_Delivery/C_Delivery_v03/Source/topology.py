"""Measure raw editable meshes before the paper thickness modifier."""
import bpy as b,bmesh,csv
from pathlib import Path
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parents[1]
with (R/'Checks/Topology.csv').open('w') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow('Mesh Vertices EdgesWithTwoFaces OpenEdges EdgesOverTwoFaces ZeroAreaPolygons TraySelfIntersections'.split())
    for o in b.data.objects:
        if o.type!='MESH':continue
        m=o.data;bm=bmesh.new();bm.from_mesh(m)
        counts=[sum(e.is_manifold for e in bm.edges),sum(e.is_boundary for e in bm.edges),
                sum(len(e.link_faces)>2 for e in bm.edges),sum(p.area<1e-13 for p in m.polygons)]
        hits=''
        if 'Tray' in o.name:
            ts=[list(t.vertices) for t in m.loop_triangles]
            tree=BVHTree.FromPolygons([v.co for v in m.vertices],ts,all_triangles=True)
            hits=sum(i<j and not set(ts[i]).intersection(ts[j]) for i,j in tree.overlap(tree))
            assert hits==0 and counts[1]==0
        w.writerow([o.name,len(m.vertices),*counts,hits])
        assert not counts[2] and not counts[3]
        bm.free()
