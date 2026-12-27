"""Check continuous straight-sided volumes against route render triangles.
Each segment is a sloped prism plus standing boxes at its two ends.
This is a geometric test, not a simulation of a character controller.
"""
from pathlib import Path
from functools import lru_cache
import numpy as np,json,os,math
root=Path(__file__).resolve().parents[1]
d=Path(os.environ['KOD_CACHE'])
xyz=np.memmap(d/'tri.f32',mode='r',dtype='f').reshape(-1,3,3)[:,:,:3]
idx=np.load(d/'index.npy')
names=json.loads((d/'names.json').read_text())
lo=xyz.min(1).T.copy();hi=xyz.max(1).T.copy()
def clip(poly,axis,k,sign):
 if not poly:return []
 a=poly[-1];da=sign*(a[axis]-k);out=[]
 for b in poly:
  db=sign*(b[axis]-k)
  if (da<0)!=(db<0):out.append(a+(b-a)*(da/(da-db)))
  if db>=0:out.append(b)
  da=db;a=b
 return out
@lru_cache(None)
def section(a,b,width=.34):
 x,y,z=a;dx,dy,dz=np.subtract(b,a);L=math.hypot(dx,dy)
 if abs(dz)>2 or (L==0 and dz!=0):return None
 u,v=(dx/L,dy/L) if L else (1.,0.)
 lower=.295;upper=1.805
 hit=((lo[2]<=max(z,b[2])+upper)&(hi[2]>=min(z,b[2])+lower))
 for j in (0,1):
  hit &= ((lo[j]<max(a[j],b[j])+width)&(hi[j]>min(a[j],b[j])-width))
 hits=[]
 ids=np.flatnonzero(hit)
 if not len(ids):return []
 pts=xyz[ids]-np.array(a)
 f=pts[:,:,0]*u+pts[:,:,1]*v
 s=pts[:,:,1]*u-pts[:,:,0]*v
 h=pts[:,:,2]-f*(dz/L if L else 0)
 polys=np.stack([f,s,h],axis=2)
 bounds=[(0,L) if L else (-width,width),(-width,width),(lower,upper)]
 valid=np.all((polys.max(1)>=np.array(bounds)[:,0])&(polys.min(1)<=np.array(bounds)[:,1]),1)
 for i in np.flatnonzero(valid):
  poly=list(polys[i])
  for j,(l,r) in enumerate(bounds):
   poly=clip(clip(poly,j,l,1),j,r,-1)
  if poly:
   j=ids[i];o=names[idx[j]]
   if o not in hits:hits.append(o)
 return hits
W=json.loads((root/'Data/Walks.json').read_text())
routes={k:W[k]['path'] for k in ('P15 Walk Metro','P17 Metro 1207','P17 Metro Pantry','P15 Walk EastPlatform','P15 Walk Coffee','P15 Walk South','P15 Walk North')}
routes['P15 Walk South']=routes['P15 Walk South'][routes['P15 Walk South'].index([0,-79.15,0]):]
routes['Bakery']=[[-18.72,2.35,-6.12],[-11.926,2.35,-6.12],[-11.926,.698,-6.12]]
routes['Cooler']=[[-18.72,2.35,-6.12],[-25.16,2.35,-6.12],[-25.16,-1.26,-6.12],[-24.38,-1.26,-6.12],[-24.38,-1.514,-6.12]]
routes['Rear aisle']=[[-18.72,-4.53,-6.12],[-20.35,-4.53,-6.12],[-20.35,-5.19,-6.12],[-24.24,-5.19,-6.12],[-24.24,-4.53,-6.12],[-25.02,-4.53,-6.12]]
report=dict(triangles=len(xyz),halfWidth=.34,bottom=.295,top=1.805,paths={})
for name,p in routes.items():
 q=[tuple(i) for i in p]
 tests=0;missed=0;hits=[]
 for a,b in list(zip(q,q[1:]))+list(zip(q,q)):
  r=section(a,b)
  if r is None:missed+=1;continue
  tests+=1
  if r:hits.append(dict(start=a,end=b,objects=r))
 report['paths'][name]=dict(tests=tests,skippedLift=missed,hits=hits)
 if name not in W:report['paths'][name]['path']=p
 print(name,tests,missed,len(hits),hits[:2],flush=True)
(root/'Checks'/'Sweep.json').write_text(json.dumps(report,ensure_ascii=False,indent=1))

