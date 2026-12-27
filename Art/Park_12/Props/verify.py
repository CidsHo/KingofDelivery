"""Compare placement bounds with the P12 ground product, P04 walks, P05 retained street and P10 approaches."""
import ast,json,csv,math
from pathlib import Path
D=Path(__file__).resolve().parent;G=D.parent/'Ground';P=D.parents[1]
def load(path):return json.loads(path.read_text(encoding='utf-8-sig'))
def rect(row):return [float(row[k]) for k in ('Xmin','Ymin','Xmax','Ymax')]
def overlaps(a,b,extra=0):
    return min(a[2],b[2])>max(a[0],b[0])-extra and min(a[3],b[3])>max(a[1],b[1])-extra
def inside(a,b):return a[0]>=b[0]-.00005 and a[1]>=b[1]-.00005 and a[2]<=b[2]+.00005 and a[3]<=b[3]+.00005
def growline(a,b,d):return (min(a[0],b[0])-d,min(a[1],b[1])-d,max(a[0],b[0])+d,max(a[1],b[1])+d)
def distance(a,b):return math.hypot(max(a[0]-b[2],b[0]-a[2],0),max(a[1]-b[3],b[1]-a[3],0))
plan=load(G/'Plan.json')
with (D/'Placement.csv').open() as f:rows=list(csv.DictReader(f))
with (G/'Fixtures.csv').open() as f:fix={'Fix'+str(i)+' '+u['Kind']:rect(u) for i,u in enumerate(csv.DictReader(f))}
blocked={**plan['sites'],**{'Door_'+k:v for k,v in plan['entrances'].items()},'Retained':plan['retained'],**fix}
for x in [-92,76]:
    for y in [-67,61]:blocked['Junction'+str((x,y))]=[x-9,y-9,x+9,y+9]
for key,(x,y,isv) in plan['crossings'].items():
    a,b=(7,4.3) if isv else (4.3,7)
    blocked['Cross '+key]=[x-a,y-b,x+a,y+b]
for k,v in enumerate(plan['plots']):blocked['Plot'+str(k)]=v
for source in [G/'Routes.json',P/'Park_10/Old/Routes.json',P/'Park_10/Row/Routes.json']:
    for key,r in load(source).items():
        for i,(a,b) in enumerate(zip(r['pts'],r['pts'][1:])):
            blocked['Route '+key+' '+str(i)]=growline(a,b,.705)
for stmt in ast.parse((P/'Park_04/Site/blocks.py').read_text()).body:
    if isinstance(stmt,ast.Assign) and getattr(stmt.targets[0],'id','')=='walks':
        for j,(x,y,u,v) in enumerate(ast.literal_eval(stmt.value)):
            m=(x+u)/2;n=(y+v)/2
            blocked['P04 walk'+str(j)]=[x,n-1.9,u,n+1.9] if u-x>v-y else [m-1.9,y,m+1.9,v]
out=[]
for item in rows:
    name=item['ID'];a=rect(item)
    bad=[k for k,b in blocked.items() if overlaps(a,b)]
    others=[u for u in rows if u['ID']!=name]
    bad+=[u['ID'] for u in others if overlaps(a,rect(u))]
    if name.startswith('P'):
        n=int(name[1:3])-1
        if not inside(a,plan['props'][n]):bad.append('outside reservation')
        if any(overlaps(a,b) for b in plan['roads']):bad.append('Road')
    elif not any(inside(a,b) for b in plan['roads']):bad.append('outside road')
    q=float(item['Zmin'])-float(item['Z'])
    if abs(q)>.006:bad.append('height')
    out.append([name,round(q,4),round(min(distance(a,b) for b in fix.values()),3),round(min(distance(a,b) for b in plan['entrances'].values()),3),round(min(distance(a,rect(u)) for u in others),3),len(bad),' | '.join(bad)])
with (D/'QA.csv').open('w',newline='') as f:
    z=csv.writer(f,lineterminator='\n');z.writerow('ID BottomDelta_m FixtureGap_m ApproachGap_m OtherPropGap_m Candidates Detail'.split());z.writerows(out)
print('assets',len(rows),'reusable meshes',len(set(u['Asset'] for u in rows)),'fixture count',len(fix),'failures',[u for u in out if u[-2]],flush=True)
assert not any(u[-2] for u in out)
