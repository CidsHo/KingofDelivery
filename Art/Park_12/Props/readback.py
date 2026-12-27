"""Re-read the saved blend and validate shared mesh transforms, root animation and props-only content."""
import bpy as b,csv
from mathutils import Vector as V
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene;r=s.objects['CTRL Props']
rows=list(csv.DictReader((D/'Placement.csv').open()))
assert len(rows)==len(r.children)
assert set(o.type for o in s.objects)=={'MESH','EMPTY'}
for row in rows:
    inst=s.objects[row['ID']];ob=inst.children[0]
    assert inst.parent==r and ob.type=='MESH' and inst['Asset']==row['Asset']
    vv=[ob.matrix_world@V(v) for v in ob.bound_box]
    values=[fn(v[i] for v in vv) for fn in [min,max] for i in range(3)]
    assert all(abs(val-float(row[k]))<.0001 for val,k in zip(values,['Xmin','Ymin','Zmin','Xmax','Ymax','Zmax']))
def emission(name):
    return b.data.materials['Props '+name].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
result=[]
for n,i,g in [(1,1,1),(0,0,0),(1,0,1),(1,1,0),(.5,.5,.5),(0,1,1)]:
    r['Night']=float(n);r['Interior']=float(i);r['Sign']=float(g);r.update_tag();b.context.view_layer.update()
    values=[emission(name) for name in ('Side marker','Chilled fridge','Waiting point')]
    assert all(abs(x-y)<.0001 for x,y in zip(values,[n*1.67,i*1.58,g*1.65])),values
    result.append([n,i,g,*[round(v,3) for v in values]])
with (D/'Circuits.csv').open('w',newline='') as f:
    z=csv.writer(f,lineterminator='\n');z.writerow(['Night','Interior','Sign','Marker','LockerScreen','PickupSign']);z.writerows(result)
print('Props readback passed',len(rows),flush=True)
