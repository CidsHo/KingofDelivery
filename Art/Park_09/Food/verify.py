"""Run with -b Bake.blend or Noodle.blend. Writes only the shop's CSV reports."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import bpy as b,csv,numpy as np
from pathlib import Path
from mathutils import Vector as V
D=Path(__file__).resolve().parent
s=b.context.scene
shop=s.name
bake=shop=='Bake'
r=s.objects['CTRL '+shop]
def write(name,col,rows):
    with (D/(shop+name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(col.split());w.writerows(rows)
def apply(c=0,i=1,g=1):
    for key,val in zip(('Closed','Interior','Sign'),(c,i,g)):r[key]=float(val)
    r.update_tag();b.context.view_layer.update()
def coords(o):
    me=o.data;v=np.empty((len(me.vertices),3),dtype=np.float32);me.vertices.foreach_get('co',v.ravel())
    m=np.asarray(o.matrix_world,dtype=float)
    return v@m[:3,:3].T+m[:3,3]
def bb(o):
    v=coords(o);return v.min(axis=0),v.max(axis=0)
def tri(objects):
    low=[];high=[];idx=[]
    for o in objects:
        t=np.empty((len(o.data.loop_triangles),3),dtype=np.int32)
        o.data.loop_triangles.foreach_get('vertices',t.ravel());f=coords(o)[t]
        low.append(f.min(axis=1));high.append(f.max(axis=1));idx.extend([o.name]*len(t))
    return np.concatenate(low),np.concatenate(high),np.array(idx)
apply()
allm=[o for o in s.objects if o.type=='MESH']
mv=[o for o in allm if o.name.startswith(shop+' Shutter')]
fixed=[o for o in allm if o not in mv]
lo,hi,ids=tri(fixed);mn=lo.min(axis=0);mx=hi.max(axis=0)
assert (mn>[-1e-5,-1e-5,-.2]).all() and (mx<[8.00001,7.80001,4.13001]).all(),(mn,mx)
def hits(a,c,lo=lo,hi=hi):
    return ((lo<np.array(c)-.00001).all(axis=1)&(hi>np.array(a)+.00001).all(axis=1))
def mm(v):return round(float(v)*1000,3)
# Moving bars against all fixed triangles, including the cassette pocket and both tracks.
sweep=[]
for j in range(17):
    v=j/16;apply(v)
    boxes=[bb(o) for o in mv];a=np.min([k[0] for k in boxes],axis=0);c=np.max([k[1] for k in boxes],axis=0)
    conflicts=set(ids[hits(a,c)]);slots=sorted((k[0][2],k[1][2]) for k in boxes)
    gap=max(b0-a1 for (_,a1),(b0,_) in zip(slots,slots[1:]))
    assert mm(a[2])==mm(3*(1-v)) and not conflicts and gap<.00001,(v,a,c,conflicts,gap)
    sweep.append([v,mm(a[2]),mm(c[2]),len(conflicts),mm(max(gap,0)),int(a[2]>=2.2)])
write('Shutter','Closed ClearHeight_mm Top_mm FixedCandidates MaxGap_mm Above2200',sweep)
def energy(group):
    return sum(l.energy for l in b.data.lights if ('Valance' in l.name)==(group=='Sign'))
def em(n):return b.data.materials[shop+' '+n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
circuits=[]
for i,g in [(1,1),(1,0),(0,1),(0,0),(.5,.25)]:
    apply(0,i,g)
    values=[energy('Interior'),energy('Sign'),em('Valance'),em('Alabaster pendant'),em('Badge backlight')]
    if not circuits:nominal=values
    assert np.allclose(values,np.array(nominal)*[i,g,i,i,g])
    circuits.append([i,g,*[round(float(v),3) for v in values]])
write('Circuits','Interior Sign Interior_W Sign_W CabinetEmission PendantEmission BadgeEmission',circuits)
apply()
lo,hi,ids=tri(allm)
near=((lo[:,2]<2.2)&(hi[:,2]>.01))
def width(y0,y1):
    keep=near&(hi[:,1]>y0)&(lo[:,1]<y1)
    if np.any(keep & (hi[:,0]>4)&(lo[:,0]<4)):return [0,'Blocked']
    l=np.where(keep& (hi[:,0]<=4),4-hi[:,0],10)
    d=np.where(keep& (lo[:,0]>=4),lo[:,0]-4,10)
    dist=np.minimum(l,d);k=dist.argmin()
    return [mm(dist[k]*2),ids[k]]
walk=[[j*50,(j+1)*50,*width(j/20,(j+1)/20)] for j in range(90)]
write('Centre','Y0_mm Y1_mm CenteredWidth_mm Limiter',walk)
routes=[]
prisms=[
 ('Threshold',(2.71,0,.001),(5.29,.52,3.0)),
 ('Entry',(3.7,0,.01),(4.3,4.5,2.2)),
 ('TurnToPickup',(3.7,4.26,.01),(6.982 if bake else 5.99,4.86,2.2)),
 ('TurnToOrder',(1.311,4.26,.01),(4.3,4.86,2.2)),
 ('StaffAccess',(7.204 if bake else 7.022,4.34,.01),(7.804 if bake else 7.622,6.556,2.0)),
 ('BackOfHouse',(.82,5.979,.01),(7.629,6.579,2.0))]
for name,a,c in prisms:
    bad=set(ids[hits(a,c,lo,hi)])
    routes.append([name,*a,*c,len(bad),' | '.join(sorted(bad))])
write('QA','Area X0_m Y0_m Z0_m X1_m Y1_m Z1_m Candidates Detail',routes)
print(shop, 'bounds',mn,mx,'worst',min(walk,key=lambda u:u[2]),'shutter',sweep[-1],'routes',routes,flush=True)
assert sum(u[-2] for u in routes)==0 and min(u[2] for u in walk)>=600 and min(u[2] for u in walk[:8])>=2580
assert all(o in set(r.children_recursive) for o in s.objects if o is not r)
assert len([o for o in s.objects if o.type=='FONT' and o.data.font.packed_file])==6
assert len([o for o in s.objects if o.type=='LIGHT'])==6
assert len(mv)==41
print('Passed',shop)
