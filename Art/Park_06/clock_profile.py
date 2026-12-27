"""P06. Generate a UE Simple CurveTable (linear interpolation) in minutes.
Run: python3 clock_profile.py [--check]  or  python3 clock_profile.py --time 21:30 --off A12_1206
The hours are for review, not gameplay rules. Absolute Blender light power is excluded from UE curves.
"""
from pathlib import Path
import csv, io, json, sys, math, argparse
from bisect import bisect_right
R=Path(__file__).resolve().parent
profile=json.loads((R/'Profile.json').read_text())
columns=profile['sky_columns']
sky=profile['sky']
channels=profile['channels']
def at(keys,m):
    ix=bisect_right([r[0] for r in keys],m)
    if ix==0: return keys[0][1:]
    if ix>=len(keys):return keys[-1][1:]
    a,b=keys[ix-1:ix+1]
    return [v+(w-v)*(m-a[0])/(b[0]-a[0]) for v,w in zip(a[1:],b[1:])]
def sample(m,off=None):
    """Clockwise bearing from north. End key at 1440 matches minute 0 modulo 360."""
    if m<0 or m>1440:m%=1440
    out=dict(zip(columns[1:],at(sky,m)))
    for zone,keys in channels.items():out[zone]=at(keys,m)[0]
    if off:
        if off not in channels:raise ValueError(off)
        out[off]=0.0
    return out
def ue_values(m):
    row=sample(m)
    for name in ['Sun','Sky']:
        peak=max(r[columns.index(name)] for r in sky)
        row[name+'Ratio']=row.pop(name)/peak
    return row
def table():
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    points=sorted(set(r[0] for curve in [sky,*channels.values()] for r in curve))
    w.writerow(['Name',*points])
    for name in ue_values(0):
        w.writerow([name]+[format(ue_values(t)[name],'.9g') for t in points])
    return buf.getvalue()
def validate(text):
    for keys in [sky,*channels.values()]:
        ts=[p[0] for p in keys]
        assert ts==sorted(set(ts)) and ts[0]==0 and ts[-1]==1440
    assert all(len(row)==len(columns) for row in sky)
    assert all(0<=v<=1 for c in channels.values() for t,v in c)
    rows=list(csv.reader(io.StringIO(text)))
    xs=list(map(int,rows[0][1:]))
    assert len(rows)-1==len(ue_values(0))
    curves={r[0]:list(zip(xs,map(float,r[1:]))) for r in rows[1:]}
    for minute in range(1441):
        for key,v in ue_values(minute).items():
            assert abs(at(curves[key],minute)[0]-v)<1e-5,(minute,key,v)
    for k,v in sample(0).items():
        assert abs((sample(1440)[k]-v)-(360 if k=='BearingDeg' else 0))<1e-6,k
    for k,t in profile['samples'].items():
        base=sample(t)
        for zone in channels:
            test=sample(t,zone)
            assert test[zone]==0 and all(test[x]==base[x] for x in test if x!=zone)
    print(f'PASS: {len(curves)} curves, {len(xs)} keys, 1441 timestamps, wrap and {3*len(channels)} overrides')
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--check',action='store_true')
    p.add_argument('--time')
    p.add_argument('--off',choices=list(channels))
    args=p.parse_args()
    if args.time:
        h,m=map(int,args.time.split(':'))
        if not (0<=h<24 and 0<=m<60):p.error('Use HH:MM, 00:00 to 23:59')
        print(json.dumps(sample(60*h+m,args.off),ensure_ascii=False,indent=2))
        return
    f=R/'P06_CurveTable.csv'
    value=table()
    validate(value)
    if args.check:assert value==f.read_text()
    else:f.write_text(value)
if __name__=='__main__':main()
