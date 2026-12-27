"""Read back the Edge module without saving the scene, including lobbies and visible rooms."""
import bpy as b,numpy as np,json,csv
from mathutils import Vector as V
from pathlib import Path
here=Path(__file__).resolve().parent
s=b.context.scene
ctrl=s.objects['CTRL Edge']
routes=json.loads((here/'Routes.json').read_text())
stores=list(csv.DictReader((here/'Entrances.csv').open(encoding='utf8')))
assert [ctrl[k] for k in ('Night','Interior','Sign')]==[0.,1.,1.]
assert len(routes)==len(stores)==11 and len([o for o in s.objects if o.type=='LIGHT'])<100
def update(**values):
    for k,v in values.items():ctrl[k]=float(v)
    ctrl.update_tag()
    b.context.view_layer.update()
def geometry(o,m):
    me=o.data
    p=np.empty(len(me.vertices)*3,'f')
    me.vertices.foreach_get('co',p)
    mat=np.asarray(m@o.matrix_world)
    xyz=p.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
    f=np.empty(len(me.loop_triangles)*3,'i')
    me.loop_triangles.foreach_get('vertices',f)
    return xyz[f.reshape(-1,3)]
def lower(low,hi,a,z):
    # Distance in L-infinity gives an inscribed square corridor, including at turns.
    return np.maximum(0,np.maximum(low-np.maximum(a,z),np.minimum(a,z)-hi)).max(axis=1).min()
results=[];alltris=0
for row in stores:
    key=row['id'];datum=s.objects['Edge '+key+' Datum']
    assert datum.parent==ctrl
    inv=datum.matrix_world.inverted()
    w,d=float(row['width_m']),float(row['depth_m'])
    assert all(s.objects['Edge '+key+' '+role+' '+lang]['Key']==key+'.'+role+'.'+lang for lang in ('zh','en') for role in ('Service','Fascia'))
    group=[o for o in datum.children if o.type=='MESH']
    assert any('Locked lift bank' in o.name for o in group)
    tri=np.concatenate([geometry(o,inv) for o in group])
    alltris+=len(tri)
    lo,hi=tri.min(axis=1),tri.max(axis=1)
    assert lo[:,0].min()>-w/2-.0001 and hi[:,0].max()<w/2+.0001 and hi[:,1].max()<d+.0001,(key,lo.min(axis=0),hi.max(axis=0))
    shade=lo[lo[:,1]<-.0001,2].min()
    assert shade>2.6,(key,shade)
    use=(lo[:,2]<2.10)&(hi[:,2]>.014)
    def local(p):return np.array((inv@V(p))[:])
    pts=[local((*p,0.))[:2] for p in routes[key]['pts']]
    assert np.linalg.norm(pts[0]-[0,-1])<.0001 and np.linalg.norm(pts[1])<.0001
    assert all(np.min(abs(a-z))<.0001 for a,z in zip(pts,pts[1:]))
    widths=[2*lower(lo[use,:2],hi[use,:2],a,z) for a,z in zip(pts,pts[1:])]
    assert min(widths)>=.6,(key,widths)
    drop=local(routes[key]['drop'])
    clear_lo=drop+(-.17,-.11,.0002);clear_hi=drop+(.17,.11,.45)
    hit=np.all((hi>clear_lo)&(lo<clear_hi),axis=1)
    assert not hit.any(),(key,lo[hit][:2])
    # Centre and four corners of the drop rectangle must hit the same flat counter.
    graph=b.context.evaluated_depsgraph_get()
    for x,y in [(0.,0.),(.17,.11),(.17,-.11),(-.17,.11),(-.17,-.11)]:
        pos=datum.matrix_world@V(drop+(x,y,.1))
        ok,point,_,_,obj,_=s.ray_cast(graph,pos,V((0,0,-1)),distance=.2)
        assert ok and abs(point.z-drop[2])<.00002,(key,point)

    # First-floor lift doors must remain locked and opaque on direct approach.
    office=key[0]=='W'
    door_test=V((0 if office else .41-1.171,5,1.252))
    ok,point,_,_,obj,_=s.ray_cast(graph,datum.matrix_world@door_test,V((0,1,0)),distance=7)
    assert ok and 'Locked lift bank' in obj.name,(key,obj)
    length=sum(np.linalg.norm(a-z) for a,z in zip(pts,pts[1:]))
    views=[o for o in group if o.data.name.startswith(('Edge Service ','Edge Home ','Edge Balcony ','Edge Office '))]
    lit=[o for o in views if any('Occupied' in m.name for m in o.data.materials)]
    assert 0<len(lit)<len(views),(key,len(views),len(lit))
    results.append([key,len(tri),round(float(length),4),round(float(min(widths)),4),round(float(shade),4),round(float(hi[:,2].max()),3),5,len(views),len(lit)])
    print('PASS',results[-1],flush=True)
for night,it,sign in ((1,0,1),(.5,.5,0),(0,1,1)):
    update(Night=night,Interior=it,Sign=sign)
    def emission(name):
        return b.data.materials['Edge '+name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
    assert abs(emission('Occupied warm')-night*1.6)<.001
    assert abs(emission('Interior LED')-it*5.5)<.001 and abs(emission('Fascia opal')-sign*3.9)<.001
    assert abs(s.objects['Edge Sun'].data.energy-2.12*(1-night))<.001
    for row in stores:
        k=row['id']
        assert abs(s.objects['Edge '+k+' Soffit'].data.energy-72*sign)<.001
        lobby,end=(13.786,10.417) if k[0]=='W' else (8.444,7.624)
        light=next(o for o in s.objects if o.type=='LIGHT' and o.name.startswith('Edge '+k+' Lobby'))
        assert abs(light.data.energy-round(lobby*end*4.108)*it)<.001
assert alltris<1_600_000
print('PASS total',len(s.objects),alltris,len(b.data.lights),flush=True)
with (here/'QA.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('building mesh_tris route_m minimum_symmetric_m overhang_min_z_m equipment_top_m pad_hits visible_bays night_lit_bays'.split())
    w.writerows(results)
