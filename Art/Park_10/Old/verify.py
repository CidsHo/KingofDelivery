"""Read Old.blend and check parcel extents, routes, separate shutters and lighting."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import bpy as b, csv,json,numpy as np
s=b.context.scene
D=Path(__file__).resolve().parent
root=s.objects['CTRL Old']
lots={u['ID']:u for u in csv.DictReader((D/'Lots.csv').open())}
routes=json.loads((D/'Routes.json').read_text())
def update():
    root.update_tag();b.context.view_layer.update()
def verts(o):
    v=np.empty((len(o.data.vertices),3),np.float32);o.data.vertices.foreach_get('co',v.ravel())
    m=np.array(o.matrix_world);return v@m[:3,:3].T+m[:3,3]
def tri(items):
    lows=[];highs=[];names=[]
    for ob in items:
        f=np.empty((len(ob.data.loop_triangles),3),np.int32)
        ob.data.loop_triangles.foreach_get('vertices',f.ravel());a=verts(ob)[f]
        lows.append(a.min(axis=1));highs.append(a.max(axis=1));names+=[ob.name]*len(f)
    return np.concatenate(lows),np.concatenate(highs),np.array(names)
def table(title,header,rows):
    with (D/(title+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def rd(a):return round(float(a),5)
def hit(low,high,A,B):return ((low<np.array(B)-.00001).all(axis=1)&(high>np.array(A)+.00001).all(axis=1))
summary=[];report=[]
for tag,l in lots.items():
    group=[o for o in s.objects['CTRL '+tag].children_recursive if o.type=='MESH']
    moving=[o for o in group if 'Shutter ' in o.name]
    assert len(moving)==41
    low,high,names=tri([o for o in group if o not in moving]);a=low.min(axis=0);c=high.max(axis=0)
    xmin,xmax,ymin,ymax=[int(l[k])/100 for k in ['Xmin_cm','Xmax_cm','Ymin_cm','Ymax_cm']]
    assert a[0]>=xmin-.00005 and c[0]<=xmax+.00005 and a[1]>=ymin-.00005,(tag,a,c)
    outside=high[:,1]>ymax+.00005
    assert low[outside,2].min()>=2.55,(tag,names[outside&(low[:,2]<2.55)])
    cx=(xmin+xmax)/2
    for j in range(17):
        angle=j/16
        root[tag+'Closed']=float(angle);update()
        v=np.concatenate([verts(o) for o in moving])
        u=v.min(axis=0);t=v.max(axis=0)
        obstacles=set(names[hit(low,high,u,t)])
        assert not obstacles and abs(u[2]-(1-angle)*2.8)<.00001,(tag,angle,u,t,obstacles)
        report.append([tag,angle,rd(u[2]),len(obstacles)])
    root[tag+'Closed']=0.;update()
    low,high,names=tri(group)
    x=[];y=[]
    for u,v in routes[tag]['pts']:x.append(u);y.append(v)
    bad=set(names[hit(low,high,[min(x)-.3,min(y)-.3,.01],[max(x)+.3,max(y)+.3,2.2])])
    partial=((high[:,2]>.01)&(low[:,2]<2.2)&(high[:,1]>-84.921)&(low[:,1]<-78.7))
    dist=np.maximum(0,np.maximum(low[partial,0]-cx,cx-high[partial,0]))
    door=hit(low,high,[cx-1.143,-80.55,.001],[cx+1.143,-79.99,2.8])
    # Sloped canopies have large triangle bounds. Clip candidate faces at the actual threshold.
    for nm in set(names[door]):
        obj=s.objects[nm];v=verts(obj)
        for face in obj.data.loop_triangles:
            poly=list(v[list(face.vertices)])
            for ax,cut,sign in [(1,-79.99,-1),(1,-80.55,1),(2,.001,1),(2,2.79999,-1),(0,cx-1.143,1),(0,cx+1.143,-1)]:
                out=[]
                for u,v1 in zip(poly,poly[1:]+poly[:1]):
                    du=(u[ax]-cut)*sign;dv=(v1[ax]-cut)*sign
                    if du>=0:out.append(u)
                    if (du<0)!=(dv<0):out.append(u+(v1-u)*du/(du-dv))
                poly=out
                if not poly:break
            assert not poly,(tag,nm,poly)
    assert not bad,(tag,bad)
    summary.append([tag,rd(a[0]),rd(c[0]),rd(a[1]),rd(c[1]),rd(c[2]),rd(2*dist.min()),len(bad),0])
    threshold=high[:,1]>ymax+.00005
    summary[-1][-1]=rd(low[threshold,2].min())
    print('pass',summary[-1],flush=True)
table('QA','ID Xmin Xmax Ymin FurthestNorth Top_m RouteWidth_m Candidates ProjectionBottom_m',summary)
table('Shutters','ID Closed ClearHeight_m Candidates',report)
lamps=[]
for night,inside,sign in [(0,1,1),(1,1,1),(1,0,1),(1,1,0),(1,0,0),(.5,.5,.5)]:
    root['Night']=float(night);root['Sign']=float(sign);root['Interior']=float(inside);update()
    interiors=sum(l.energy for l in b.data.lights if l.type=='AREA' and not 'Soffit' in l.name)
    signs=sum(l.energy for l in b.data.lights if 'Soffit' in l.name)
    windows=b.data.materials['Old Warm lit windows'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value
    lamps.append([night,inside,sign,rd(interiors),rd(signs),rd(windows)])
    assert abs(windows-2.18*night)<.00001 and abs(signs-260*sign)<.001
    assert abs(interiors-inside*lamps[0][3])<.001
table('Lighting','Night Interior Sign Indoor_W Sign_W Windows',lamps)
assert len([o for o in s.objects if o.type=='FONT' and o.data.font.packed_file])==16
assert 'CTRL S03' not in s.objects
root['Night']=0.;root['Sign']=1.;root['Interior']=1.;update()
print('PASS',flush=True)
