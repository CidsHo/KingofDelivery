"""Minimum lateral room against the original mesh surfaces. Does not model feet or physics."""
from pathlib import Path
import json,sys,os,math,subprocess
R=Path(__file__).resolve().parents[1]
cache=Path(os.getenv('KOD_CACHE',R/'Cache/check'))
tracks=json.loads((R/'Data/Tracks.json').read_text());names=json.loads((cache/'names.json').read_text())
legs={};paths={}
for k,r in tracks.items():
 end=r['metres'].index(r['door']);walk=r['path'][:end+1];rows=[]
 for a,b,start in zip(walk,walk[1:],r['metres']):
  assert a[2]==b[2]==0
  leg=(*a[:2],*b[:2]);legs[leg]=None
  rows.append((leg,start,math.dist(a,b)))
 paths[k.removeprefix('P22 Walk ')]=rows
text=''.join(' '.join(map(str,q))+'\n' for q in legs)
raw=subprocess.check_output([sys.argv[1],cache/'geo.bin',cache/'objects.bin'],input=text,text=True)
assert len(raw.splitlines())==len(legs)
for key,line in zip(legs,raw.splitlines()):
 d,t,o=line.split();legs[key]=(float(d),float(t),int(o))
result={}
for k,rows in paths.items():
 d,m,obj,x,y=min((d,s+length*t,o,a+(c-a)*t,b+(e-b)*t)for leg,s,length in rows for a,b,c,e in [leg] for d,t,o in [legs[leg]])
 assert obj>=0
 result[k]=dict(axis_m=round(d,5),margin_m=round(d-.35,5),at_m=round(m,4),xy=[round(x,4),round(y,4)],object=names[obj])
report=dict(radius=.35,low=.205,high=1.85,uniqueSegments=len(legs),minimum=min(q['margin_m']for q in result.values()),routes=result)
(R/'Checks/Sweep.json').write_text(json.dumps(report,indent=1,ensure_ascii=False))
print('SWEPT',len(result),'closest',report['minimum'])
for k in ['Cafe','Garden','Read','W01','S03 counter']:print(k,result[k])
assert report['minimum']>=0 and len(result)==69
