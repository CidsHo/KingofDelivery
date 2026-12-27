"""Check P04 footprints, section levels, floor data, and the three Blender route reports."""
import csv, json, math
from pathlib import Path
from itertools import combinations
root = Path(__file__).resolve().parent
def table(path):
    with (root / path).open(encoding='utf-8-sig',newline='') as source:
        return list(csv.DictReader(source))
def extent(row):
    return [int(row[k+'_cm']) for k in ('Xmin','Ymin','Xmax','Ymax')]
lots=table('Site/Lots.csv')
assert len(lots)==len(set(i['ID'] for i in lots))==34
for a,b in combinations(lots,2):
    x,y,r,t=extent(a)
    X,Y,R,T=extent(b)
    assert min(r,R)<=max(x,X) or min(t,T)<=max(y,Y),(a,b)
cfg=json.loads((root/'Floor/Tenants.json').read_text())
ground,mall,office,entry=table('Site/Envelope.csv')
assert extent(ground)==extent(next(i for i in lots if i['ID']=='A'))==[-3600,-5200,1200,-200]
assert extent(mall)==extent(office)==cfg['envelope']
assert int(ground['Zmax_cm'])==int(mall['Zmin_cm'])==600
assert int(mall['Zmax_cm'])==int(office['Zmin_cm'])==2520
assert int(office['Zmin_cm'])+(cfg['level']-6)*360==cfg['floorZ']==4680
def area(a):
    x,y,r,t=extent(a)
    return (r-x)*(t-y)/10000
assert area(ground)+4*area(mall)==7584
assert cfg['studio']['origin'][0]==extent(office)[2]
route=cfg['route036']
assert route[-1]==cfg['fixedRooms'][cfg['permissions']['entryFor036']]
assert sum(math.dist(a,b) for a,b in zip(route,route[1:]))==2606
prev=None
for mode,types in cfg['layouts'].items():
    rows=table('Floor/Modules_'+mode+'.csv')
    assert [r['Type'] for r in rows]==types and set(types)==set(cfg['fitouts'])
    assert [r['Room'] for r in rows]==[str(cfg['level'])+i for i in cfg['ids']]
    dims=[{k:int(v) for k,v in r.items() if k!='Type'} for r in rows]
    assert prev is None or dims==prev
    prev=dims
    for j,item in enumerate(dims):
        assert item['X_cm']==cfg['bayEdges'][j]==item['DoorX_cm']-100
        assert item['Y_cm']==item['DoorY_cm']==cfg['bayY'][0]
        assert item['W_cm']==cfg['bayEdges'][j+1]-item['X_cm']
        assert item['D_cm']==cfg['bayY'][1]-item['Y_cm']
        assert item['Z_cm']==cfg['floorZ']
for scene in ('Kit','Swap','Fit'):
    rows=table('Floor/A12_'+scene+'_Check.csv')
    assert len(rows)==4
    points=route+[[506,-2760]]
    for r,a,b in zip(rows,points,points[1:]):
        assert [int(r[k+'_cm']) for k in ('X0','Y0','X1','Y1')]==a+b
        assert int(r['Length_cm'])==math.dist(a,b)
        assert int(r['Width_cm'])==60 and int(r['PossibleOverlaps'])==0
        assert int(r['Level_cm'])==cfg['floorZ']
print('P04 | 34 lots | retail envelope 7584 m2 | 3 bays, 2 layouts | 3 x 4 clear static segments to 40 cm inside 1206')
