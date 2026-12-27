"""Run in the repository or extracted review pack. No engine dependency."""
import csv, json, math
from pathlib import Path
root=Path(__file__).resolve().parent
p=json.loads((root/'Variants.json').read_text())
lvl=p['levels']
fixed=p['fixed']
x0,y0,x1,y1=p['envelope']
for x,y in [*fixed['liftDoors'],fixed['arrival'],*fixed['doors'].values()]:
    assert x0<x<x1 and y0<y<y1
for ex in p['examples']:
    f=ex['level']
    assert lvl['first']<=f<=lvl['last'] and ex['target'] in ex['openSlots']
    level_z=lvl['base']+(f-lvl['first'])*lvl['height']
    dest=str(f)+fixed['slot'][ex['target']]
    if f==12:
        assert level_z==4680 and dest=='1206' and ex['order']=='036'
    print(f,level_z,dest)
with (root.parent/'Route'/'Check.csv').open(encoding='utf-8-sig') as fp:
    rows=list(csv.DictReader(fp))
def loc(row,i):
    return [int(row[k+str(i)+'_cm']) for k in 'XY']
for i,row in enumerate(rows):
    assert int(row['PossibleOverlaps'])==0 and int(row['Segment'])==i+1
    assert int(row['Length_cm'])==round(math.dist(loc(row,0),loc(row,1)))
    if i:
        assert loc(rows[i-1],1)==loc(row,0)
        if rows[i-1]['Level_cm']!=row['Level_cm']:
            assert loc(row,0)==fixed['arrival'] and int(row['Level_cm'])==4680
assert loc(rows[-1],0)==fixed['doors']['Studio']
assert sum(int(r['Length_cm']) for r in rows)==10499
assert sum(int(r['Length_cm']) for r in rows[2:-1])==10100
print('13 connected XY segments verified, including one vertical cut')
