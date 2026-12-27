"""Generate analytical LOD geometry. Input is the approved parcel list and the current retail ledger."""
from pathlib import Path
import csv,json,hashlib
here=Path(__file__).resolve().parent
for helper in ('writer.py','geometry.py'):
    p=here/helper
    exec(compile(p.read_text(),str(p),'exec'))
root=here.parents[1]
(here/'GLB').mkdir(exist_ok=True)
def read(file):
    with (root/file).open(encoding='utf-8-sig') as stream:return list(csv.DictReader(stream))
lots=read('Park_04/Site/Lots.csv')
retail={q['store']:q for q in read('Park_10/Row/Stores.csv')}
old={q['Key'][:3]:q['en'] for q in read('Park_10/Old/Strings.csv') if q['Key'].endswith('.Front')}
edge={q['id']:q for q in read('Park_12/Edge/Entrances.csv')}
old['S03']='Tea pickup'
role={'A':'Offices with mall on floors 1-5','B':'Office','C':'Office'}
records=[];ledger={}
for line in lots:
    k=line['ID']
    x0,y0,x1,y1=[int(line[v])/100 for v in ('Xmin_cm','Ymin_cm','Xmax_cm','Ymax_cm')]
    x,y=(x0+x1)/2,(y0+y1)/2
    w,d=x1-x0,y1-y0
    f=int(line['Floors'])
    if k in retail:bearing,usage=retail[k]['bearing'],retail[k]['kind']
    elif k in old:bearing,usage='N',old[k]
    elif k in edge:bearing,usage=edge[k]['bearing'],edge[k]['use']
    else:bearing,usage='S',role[k]
    design=Design(k,w,d,f,bearing)
    obj=design.create();origin=[x,y,0]
    filename='GLB/'+k+'.glb'
    counts=obj.save(here/filename,origin)
    tri=sum(counts)
    digest=hashlib.sha256((here/filename).read_bytes()).hexdigest()
    records.append([k,filename,usage,bearing,x,y,0,round(x*100),round(y*100),0,w,d,f,round(design.roof,3),tri,*counts,design.windows,digest])
    ledger[k]={'file':filename,'mesh':'P13_'+k,'use':usage,'outward':bearing,'origin_m':origin,'park_cm':[round(x*100),round(y*100),0],'rotation_xyz_deg':[0,0,0],'bounds_xy_m':[x0,y0,x1,y1],'floors':f,'roof_m':round(design.roof,3),'triangles':tri,'slot_triangles':dict(zip(names,counts)),'sha256':digest}
total=sum(r[14] for r in records)
assert len(ledger)==34 and total<100000,(total,len(ledger))
with (here/'Map.csv').open('w',encoding='utf-8',newline='') as stream:
    out=csv.writer(stream,lineterminator='\n')
    out.writerow('lot file use outward x_m y_m z_m x_cm y_cm z_cm w_m d_m floors roof_m tris solid_tris glass_tris warm_tris cool_tris window_panels sha256'.split())
    out.writerows(records)
(here/'Map.json').write_text(json.dumps({'axis':'Park: east +X, north +Y, up +Z. glTF: east +X, up +Y, south +Z.','units':'metres','origin':'parcel centre at grade','triangles':total,'lots':ledger},indent=1)+'\n')
print('P13 total',total,'lots',len(ledger),flush=True)
