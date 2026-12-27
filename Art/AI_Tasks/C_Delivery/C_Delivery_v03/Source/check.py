"""Re-import the exchange meshes without texture search. Check actual vertices, not guides."""
from pathlib import Path
import bpy as b,csv,math,itertools,hashlib
import numpy as np
from mathutils import Vector as V,Matrix
from mathutils.bvhtree import BVHTree
R=Path(__file__).resolve().parents[1];D=b.data
files=[]
def report(name,header):
    f=open(R/'Checks'/(name+'.csv'),'w',encoding='utf-8-sig');files.append(f);w=csv.writer(f,lineterminator='\n')
    w.writerow(header.split())
    def row(*vals):w.writerow(vals);f.flush()
    return row
assets=report('Catalog','Version Part Width_cm Depth_cm Height_cm Tris OldToNew Slots MaterialKeys UV MinZ_mm Front Up Pivot_cm File')
images=report('Images','Scene Image Width Height Packed SameAsSource ColorSpace Relative')
for p in sorted(R.glob('*.blend')):
    b.ops.wm.open_mainfile(filepath=str(p))
    for i in D.images:
        if i.source!='FILE':continue
        f=Path(b.path.abspath(i.filepath))
        match=bool(i.packed_file and f.exists() and f.read_bytes()==i.packed_file.data)
        images(p.name,i.name,*i.size,bool(i.packed_file),match,i.colorspace_settings.name,i.filepath)
        assert i.packed_file and min(i.size)>0
        if not match:print('RELINK',p.name,i.name,i.filepath)
base={};parts={}
def dims(a):return [round(float(x),4) for x in (a.max(0)-a.min(0))*100]
for version,paths in [('v02',sorted((R.parent/'C_Delivery_v02/FBX').glob('*Near*.fbx'))),('v03',sorted((R/'FBX').glob('*.fbx')))]:
    for p in paths:
        b.ops.wm.read_factory_settings(use_empty=True)
        b.ops.import_scene.fbx(filepath=str(p),use_image_search=False)
        o,=b.context.selected_objects;m=o.data
        verts=np.array([o.matrix_world@v.co for v in m.vertices])
        faces=[tuple(t.vertices) for t in m.loop_triangles]
        key=p.name.split('_')[3];slots=[i.name.split('_')[2] for i in m.materials];nt=len(faces)
        if version=='v02':base[key]=slots,nt
        assets(version,key,*dims(verts),nt,round(nt/base[key][1],2),len(slots),' '.join(slots),m.uv_layers[0].name,round(1000*float(verts[:,2].min()),4),'-Y','+Z',' '.join(str(round(100*x,4)) for x in o.location),str(p.relative_to(R.parent)))
        assert base[key][0]==slots and o.location.length<.00001 and m.uv_layers[0].name=='UV0'
        assert np.isfinite(verts).all() and len(m.uv_layers[0].data)==len(m.loops)
        parts[key]=verts,faces
def posed(part,x=0,y=0,z=0,a=0):
    v,f=parts[part];p=v@np.array(Matrix.Rotation(a,3,'Z')).T+np.array([x,y,z])
    return p,BVHTree.FromPolygons(p.tolist(),f,all_triangles=True)
bag={'Bag':posed('Bag'),'Ticket':posed('Ticket',.0605,-.080435,.123)}
tray={'Tray':posed('Tray'),'Cup1':posed('Cup',-.06,0,.0055,-.12),'Cup2':posed('Cup',.06,0,.0055,.12)}
contact=report('Contact','A B ContactPairs NonSeatPairs BottomPoints Supported MaxGap_mm')
for pack in [bag,tray]:
    for (a,(va,ta)),(c,(vc,tc)) in itertools.combinations(pack.items(),2):
        pairs=ta.overlap(tc);hits=len(pairs);feet=[];gaps=[]
        # Coplanar cup feet are intended to sit exactly on the cavity floors.
        penetration=hits
        if a=='Tray':
            penetration=sum(1 for i,j in pairs if min(va[t,2] for t in parts['Tray'][1][i])>.0055001 or max(va[t,2] for t in parts['Tray'][1][i])>.0055001)
        if a=='Tray':
            feet=vc[vc[:,2]<vc[:,2].min()+.000001]
            for v in feet:
                q=ta.ray_cast(V(v)+V((0,0,.001)),V((0,0,-1)),.0011)[0]
                if q:gaps.append(abs(q.z-v[2])*1000)
        contact(a,c,hits,penetration,len(feet),len(gaps),round(max(gaps),6) if gaps else '')
        assert not penetration and len(feet)==len(gaps) and (not gaps or max(gaps)<.01)
pos=report('Placement','Load Width_cm Depth_cm Height_cm CounterZoneMargin_cm DeskZoneMargin_cm P07_1206North_cm P07_1207Front_cm BasePoints')
for data,off in [(bag,(-.135,0)),(tray,(.15,-.04))]:
    v=np.vstack([e[0] for e in data.values()]);low=v.min(0);high=v.max(0)
    counter=np.min([.30,.25]-np.abs(v[:,:2]+np.array(off)),axis=0).min()
    desk=np.min([.17,.11]-np.abs(v[:,:2]))
    pos(next(iter(data)),*dims(v),*[round(x*100,4) for x in [counter,desk,.188-high[0],.176+low[1]]],np.sum(np.abs(v[:,2])<1e-6))
    assert min(counter,desk)>0 and high[2]<.45 and abs(low[2])<.000001
pa=bag['Bag'][0]+np.array([-.135,0,0]);pb=tray['Tray'][0]+np.array([.15,-.04,0])
assert pb[:,0].min()>pa[:,0].max()
print('Counter gap mm',(pb[:,0].min()-pa[:,0].max())*1000)
for f in files:f.close()
