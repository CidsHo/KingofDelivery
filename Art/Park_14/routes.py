"""Single source for the rail inspection cameras and geometry checks. All coordinates in metres."""
from dimensions import *
import math,json
from pathlib import Path
R=Path(__file__).resolve().parent
flat={};runs={}
def seg(name,z,*points):
 flat[name]=dict(z=z,pts=points)
 return [(*p,z) for p in points]
def steps(i):
 n,x,y,k,z=flights[i]
 return [(x+k*(a+b)*.5,y-.815,z-v) for a,b,v in treads()]
def join(*seqs):
 r=[]
 for seq in seqs:
  for p in seq:
   if not r or math.dist(r[-1],p)>.0001:r.append(p)
 return r
east=seg('Up A',0,(-12,-1),(-12,3.085),(-9,3.085))
north=seg('Up B',0,(29,14),(29,10.285),(25.8,10.285))
west=seg('Up C',0,(-61,14),(-61,3.085),(-56.8,3.085))
a=seg('Hall A',L,(4.8,3.085),(5.93,3.085),(5.93,.84))
b1=seg('Hall B',L,(12,10.285),(10.32,10.285),(10.32,.84),(5.93,.84))
ca=seg('Hall C',L,(-43,3.085),(-41.3,3.085),(-41.3,2.35),(-18.72,2.35))
mid=seg('Concourse',L,(5.93,.84),(-18.72,.84),(-18.72,2.35))
entry=seg('Gate 3',L,(-18.72,2.35),(-18.72,7.835))
w=seg('West stairs',L,(-18.72,7.835),(-22.5,7.835))
e=seg('East stairs',L,(-18.72,7.835),(-13.5,7.835))
p=seg('Island W',P,(-36.3,7.835),(-37.8,7.835),(-37.8,4.33),(-26,4.33))
q=seg('Island E',P,(.3,7.835),(2.2,7.835),(2.2,4.33),(-12,4.33))
runs['A']=join(east,steps(0),a,mid,entry,w,steps(3),p)
runs['B']=join(north,steps(1),b1,mid,entry,e,steps(4),q)
runs['C']=join(west,steps(2),ca,entry,w,steps(3),p)
runs['Bypass']=join(east,steps(0),a,mid,ca[::-1],steps(2)[::-1],west[::-1])
runs['Grove']=seg('Garden walk',0,(-12,-1),(-12,7.526),(-34.101,7.526),(-34.101,29))
runs['Lawn']=seg('Lawn walk',0,(-12,7.526),(-12,15.057),(-2.1,15.057),(-2.1,28))
seg('Axis',0,(-61,7.526),(29,7.526),(29,10.285))
if __name__=='__main__':
 # Start the flat 60 cm test volume 1 mm beyond the last nosing. Each full tread is tested separately.
 for name,direction in [("Hall A",1),("Hall B",-1),("Hall C",1),("Island E",1),("Island W",-1)]:
  (x,y),*tail=flat[name]["pts"];flat[name]["pts"]=[(x+.001*direction,y)]+tail
 def data(name,extra):
  ref=json.loads((R.parent/'Park_13'/name).read_text())
  assert not set(ref).intersection(extra)
  (R/name).write_text(json.dumps(dict(ref,**extra),indent=1)+'\n')
 data('Gates.json',{'Rail-A':[-12,3.085],'Rail-B':[29,10.285],'Rail-C':[-61,3.085],'Grove':[-34.101,24],'Lawn':[-2.1,28],'Bridge':[28,-40.219]})
 data('Sources.json',{'Rail':'Park_14/Blocks/Rail.blend','Gardens':'Park_14/Blocks/Gardens.blend'})
 data('Routes.json',flat)
 (R/'Walks.json').write_text(json.dumps({k:[[round(v,4) for v in p] for p in t] for k,t in runs.items()},separators=(',',':'))+'\n')
