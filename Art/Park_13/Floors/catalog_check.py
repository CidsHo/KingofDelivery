"""Independent address, room range, display, order-tag and font coverage check. No Blender launch."""
from pathlib import Path
from types import SimpleNamespace as NS
import csv,json,re,struct
D=Path(__file__).resolve().parent
def rows(f):
    with f.open(encoding='utf-8-sig') as h:return list(csv.DictReader(h))
plates=rows(D.parent/'Checks/A_Text.csv')
rooms=rows(D/'Rooms.csv');data=rows(D/'Data.csv');levels=rows(D/'Floors.csv')
assert len(levels)==13 and len(rooms)==156 and len(data)==60
assert len(set(r['Room'] for r in rooms))==156
cfg=json.loads((D/'Profiles.json').read_text())
scope={'__file__':str(D/'variant.py')}
exec(compile((D/'variant.py').read_text(),scope['__file__'],'exec'),scope)
assert len(plates)==61
for item in data:
    p=D/item['File'];head=p.read_bytes()[:33]
    assert head.startswith(bytes.fromhex('89504E470D0A1A0A')) and head[25]==6
    assert tuple(map(int,[item['W'],item['H']]))==struct.unpack('!II',head[16:24])
    assert p.stem==item['Surface']+'_'+item['Address']
    assert item['Address'].endswith(scope['_SURFACES'][item['Surface']])
    assert item['Ticket']=={'Ticket_Shop':'036','Ticket_Alternate':'037'}.get(item['Surface'],'')
class Entry(dict):
    def __init__(self,row):
        self.name=row['layer'];self.type='FONT';self.data=NS(body=row['text'],font=None,size=.11)
        self.location=NS(y=-15.86 if self.name in ('P07 | West zh','P07 | West en') else 0)
        m=re.match(r'P07 \| (\S+) (zh|en)',self.name)
        if m:self.update(Key=m[1],Lang=m[2])
class Font:
    users=1
    def pack(self):pass
class Bank:
    def load(self,*args,**kwargs):return Font()
for level in levels:
    key=level['Floor'];family=cfg['families'][level['Profile']]
    local=[r for r in rooms if r['Floor']==key]
    assert sum(int(r['Open']) for r in local)==len(level['Open'].split())
    assert {r['Room'] for r in local if int(r['Open'])}==set(level['Open'].split())
    assert {r['Room'] for r in local if not int(r['Open'])}==set(level['Closed'].split())
    assert abs(float(level['TargetZ_m'])-46.8-float(level['ZOffset_m']))<.0001
    if key=='12':continue
    fake=NS(objects=[Entry(p) for p in plates])
    change=scope['_Edits'](fake)
    values=scope['_text'](fake,change,dict(floor=key,names=family['names']),D,NS(data=NS(fonts=Bank())))
    clean=[o.data.body for o in fake.objects]
    assert clean.count(key)==5,(key,clean.count(key))
    assert len([v for v in clean if re.fullmatch(key+r'\d\d',v)])==10
    assert not any(re.search(r'(?<!\d)12\d\d(?!\d)',v) for v in clean)
    assert values[1]==14
    for j in [5,6,7]:
        assert any(r['Address']==key+f'{j:02}' and r['Surface'].startswith('Door_') for r in data)
    change.restore()
    assert [o.data.body for o in fake.objects]==[p['text'] for p in plates]
print('Passed catalog',len(plates),'labels',len(rooms),'addresses',len(data),'RGBA overlays; mock substitution round trip only')
if all((D/f).is_file() for f in ['QA.csv','Lettering.csv','Controllers.csv','Routes.csv']):
    qa=rows(D/'QA.csv');labels=rows(D/'Lettering.csv');controls=rows(D/'Controllers.csv');routes=rows(D/'Routes.csv')
    assert len(qa)==13 and len(controls)==156
    assert len(routes)==13*84
    original={r['OriginalNode']:r['ActualText'] for r in labels if r['Floor']=='12'}
    roomindex={r['Room']:r for r in rooms}
    for ctrl in controls:
        row=roomindex[ctrl['Room']]
        assert abs(float(row['Angle_deg'])-float(ctrl['OpenDeg']))<.001
        assert abs(float(row['FixtureGain'])-float(ctrl['ScheduleGain']))<.001
    for q in qa:
        l=q['Floor'];local=[r for r in routes if r['Floor']==l]
        assert len(local)==84
        assert all(int(r['Candidates'])==0 for r in local if int(r['Enabled']))
        assert sum(int(r['Enabled']) for r in local)==int(q['ClearSegments'])
        if l=='12':continue
        letters={r['OriginalNode']:r['ActualText'] for r in labels if r['Floor']==l}
        for k,v in original.items():
            if '12' in v:assert letters[k]==(l if v=='12' else re.sub(r'12(?=\d\d)',l,v)),(k,v,l,letters.get(k))
        for suffix in ('01','02','03','04','11','12'):
            row=roomindex[l+suffix]
            key=row['TypeKey']
            for lang,tgt in [('zh','Tenant_zh-CN'),('en','Tenant_en')]:
                node=f'P07 | {key} {lang}'+('.001' if key=='West' else '')
                assert letters[node]==row[tgt],(l,node,row[tgt],letters.get(node))
    print('Readback and schedule consistent',len(controls),'controllers,',len(routes),'segments,',sum(int(r['Enabled']) for r in routes),'enabled')
