"""Run once on the original P07_A12 or its cleaned Blocks/A donor. No scene file is written."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import json,csv,re,math
from pathlib import Path
import bpy as b,numpy as np
from mathutils import Vector as V
D=Path(__file__).resolve().parent
source=D/'variant.py';scope={'__file__':str(source),'__name__':'P13'}
exec(compile(source.read_text(),str(source),'exec'),scope)
apply=scope['apply'];hinges=scope['_HINGES'];channels=scope['_CHANNELS']
s=b.context.scene;s.frame_set(600)
cfg=json.loads((D.parents[1]/'Park_07/Routes.json').read_text())
assert cfg['floor_z']==4680
def save(fn,header,rows):
    with (D/fn).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def ctrl(fc):
    return tuple(tuple(round(v,6) for v in q.co) for q in fc.keyframe_points)
def values(o):
    return ctrl(next(fc for fc in o.animation_data.action.fcurves if fc.data_path=='["level"]'))
def drv(o):
    f=o.animation_data.drivers.find('rotation_euler',index=2)
    return (f.driver.expression,f.driver.variables[0].targets[0].data_path)
def main():
    objects={o.name:o for o in s.objects}
    geometry=objects['P07 Concept tower']
    assert objects['P06 Parent 1207'].matrix_world.translation.z>46.799
    initialfonts={o.name:o.data.body for o in s.objects if o.type=='FONT'}
    origdoors={i:(drv(objects[name]),float(objects[name]['degree']),objects[name].rotation_euler.z) for i,(name,_) in hinges.items()}
    baseclock={i:values(objects[name]) for i,name in channels.items()}
    nodes={m.name:m.node_tree.nodes['B01_Data'] for m in b.data.materials if m.use_nodes and m.node_tree.nodes.get('B01_Data')}
    originals={k:n.image.name for k,n in nodes.items()}
    origmodel=geometry.data
    original_mats={o.name:tuple(a.material for a in o.material_slots) for o in s.objects if o.name.startswith('P07 ') and o.type=='MESH'}
    segments=[];moves={geometry.name,*initialfonts}
    for i,(name,angle) in hinges.items():
        moves.update(x.name for x in objects[name].children_recursive if x.type in ('MESH','FONT','CURVE','SURFACE'))
    z=cfg['floor_z']/100;h1,h2=[z+i/100 for i in cfg['height_range']]
    for route,pts in cfg['routes'].items():
        for j,(p,q) in enumerate(zip(pts,pts[1:])):
            a=np.minimum(p,q)/100-.30;c=np.maximum(p,q)/100+.30
            segments.append([route,j+1,*p,*q,np.array([*a,h1]),np.array([*c,h2])])
    low=np.array([v[-2] for v in segments]);high=np.array([v[-1] for v in segments])
    assert len(segments)==84
    fixed=[set() for u in segments]
    def inspect(obj,mt,target):
        if obj.type not in ('MESH','FONT','CURVE','SURFACE') or obj.hide_render:return
        a=np.asarray([mt@V(k) for k in obj.bound_box])
        lo=a.min(axis=0);hi=a.max(axis=0)
        if lo[2]>=h2 or hi[2]<=h1:return
        candidates=np.where(((low<hi).all(axis=1)&(high>lo).all(axis=1)))[0]
        if not len(candidates):return
        mesh=obj.data if obj.type=='MESH' else obj.to_mesh()
        if not mesh:return
        try:
            v=np.empty((len(mesh.vertices),3),'f');mesh.vertices.foreach_get('co',v.ravel())
            f=np.empty((len(mesh.loop_triangles),3),'i');mesh.loop_triangles.foreach_get('vertices',f.ravel())
            a=np.asarray(mt);t=(v@a[:3,:3].T+a[:3,3])[f]
            mn=t.min(axis=1);mx=t.max(axis=1)
            for k in candidates:
                if ((mn<high[k]).all(axis=1)&(mx>low[k]).all(axis=1)).any():target[k].add(obj.name)
        finally:
            if obj.type!='MESH':obj.to_mesh_clear()
    print('Baseline',len(initialfonts),'types',len(nodes),'data nodes',originals,'movers',len(moves),flush=True)
    refs=b.context.evaluated_depsgraph_get()
    for it in refs.object_instances:
        if it.object.name not in moves:inspect(it.object,it.matrix_world,fixed)
    print('Static checked',sum(bool(k) for k in fixed),flush=True)
    checks=[];report=[];route_rows=[];lettering=[]
    for n in [12,6,7,8,9,10,11,13,14,15,16,17,18,12]:
        result=apply(n);ident=result['floor'];opened=result['open'];family=result['profile']
        readings=result.get('controllers',{})
        fontchanges=0
        for name,source in initialfonts.items():
            actual=objects[name].data.body
            if n==12:assert actual==source,(name,source,actual)
            elif '12' in source:
                expect=ident if source=='12' else re.sub(r'12(?=\d\d)',ident,source)
                assert actual==expect,(name,source,actual,expect)
            if actual!=source:fontchanges+=1
            if actual!=source or n==12 and not checks:lettering.append([ident,name,actual])
        for i,(name,maxangle) in sorted(hinges.items()):
            obj=objects[name];deg=float(obj['degree']);expected=maxangle if i in opened else 0.
            base,a0,rot0=origdoors[i]
            assert drv(obj)==base and abs(deg-expected)<.001,(name,deg,expected)
            def norm(a):return math.atan2(math.sin(a),math.cos(a))
            assert abs(norm(obj.rotation_euler.z-rot0-math.radians(deg-a0)))<.0001,(name,obj.rotation_euler.z,rot0,deg,a0)
            room=objects[channels[i]];act=values(room);gain=readings.get(str(i),[0,1])[1]
            assert len(act)==len(baseclock[i]) and all(t==u and abs(v-gain*f)<.00001 for (t,v),(u,f) in zip(act,baseclock[i]))
            if n!=12 or not checks:
                report.append([ident,ident+f'{i:02}',name,deg,round(math.degrees(obj.rotation_euler.z),4),gain,round(room['level'],6)])
        current_mats={k:tuple(a.material for a in objects[k].material_slots) for k in original_mats}
        changed=sum(x!=y for k,v in current_mats.items() for x,y in zip(v,original_mats[k]))
        if n==12:
            assert current_mats==original_mats
            assert geometry.data==origmodel and all(node.image.name==originals[k] for k,node in nodes.items())
        else:
            assert result['material_slots']==changed>0 and result['tenant_text']>=12
            assert geometry.data!=origmodel and len(geometry.data.vertices)==128
            assert all(n.image.packed_file and n.image.name.startswith('P13 ') for k,n in nodes.items() if k in result['data_nodes'])
            assert len(result['data_nodes'])>=3,result
        passed=closed=0
        if n!=12 or not checks:
            hits=[set(u) for u in fixed];dg=b.context.evaluated_depsgraph_get()
            for name in moves:
                ob=objects[name].evaluated_get(dg)
                inspect(ob,ob.matrix_world,hits)
            for j,(segment,bad) in enumerate(zip(segments,hits)):
                run=segment[0];room=6 if run=='036' else 7 if run=='037' else int(run[2:]) if run.startswith('12') else 0
                disabled=room!=0 and room not in opened
                if not disabled and bad:raise AssertionError((ident,segment[:2],bad))
                passed+=int(not disabled);closed+=int(disabled)
                if n!=12 or not checks:
                    route_rows.append([ident,*segment[:6],int(not disabled),len(bad),' | '.join(sorted(bad))])
        if n!=12 or not checks:
            checks.append([ident,family,len(opened),fontchanges,len(result.get('data_nodes',{})),result.get('material_slots',0),passed,closed])
        print('OK',ident,family,fontchanges,'layers',len(result.get('data_nodes',{})),'materials',result.get('material_slots',0),'routes',passed,closed,flush=True)
    save('QA.csv','Floor Type Open TextChanges ReplacedDataNodes MaterialSlots ClearSegments InactiveSegments',sorted(checks))
    save('Controllers.csv','Floor Room Hinge OpenDeg EulerZDeg ScheduleGain ReadLevelAt600',sorted(report))
    save('Routes.csv','Floor OriginalRoute Part X0_cm Y0_cm X1_cm Y1_cm Enabled Candidates Detail',sorted(route_rows))
    save('Lettering.csv','Floor OriginalNode ActualText',sorted(lettering))
    print('PASS 13, reset verified',flush=True)
main()
# done
