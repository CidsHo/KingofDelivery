"""Memory-bounded 2D triangle projection test over the exact geometry along the two routes."""
import json,os,math
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parents[1]
D=Path(os.environ['KOD_CACHE'])
src=np.memmap(D/'tri.f32',mode='r',dtype='f').reshape(-1,3,3)
ids=np.load(D/'index.npy')
names=json.loads((D/'names.json').read_text())
w=json.loads((R/'Data/Walks.json').read_text())
result={}
def accept(tri,ids0,points,up,down):
 # Locate each vertical ray in triangle XY; chunks also bound the working set for huge linked interiors.
 found=[None]*len(points)
 a=tri[:,0];u=tri[:,1]-a;v=tri[:,2]-a;det=u[:,0]*v[:,1]-u[:,1]*v[:,0]
 for k,(x,y,z) in enumerate(points):
  px=x-a[:,0];py=y-a[:,1]
  with np.errstate(invalid='ignore',divide='ignore'):
   j=(px*v[:,1]-py*v[:,0])/det;i=(py*u[:,0]-px*u[:,1])/det
   height=a[:,2]+j*u[:,2]+i*v[:,2]
   ok=(abs(det)>.0000001)&(i>=-1e-5)&(j>=-1e-5)&(i+j<1.00001)&(height>=z-down)&(height<=z+up)
  if ok.any():found[k]=names[ids0[np.flatnonzero(ok)[0]]]
 return found
low=src.min(1);high=src.max(1)
def cast(points,up,down):
 p=np.asarray(points)
 lo=p.min(0)-[.001,.001,down+.001];hi=p.max(0)+[.001,.001,up+.001]
 ok=(low[:,0]<hi[0])&(high[:,0]>lo[0])&(low[:,1]<hi[1])&(high[:,1]>lo[1])&(low[:,2]<hi[2])&(high[:,2]>lo[2])
 return accept(src[ok],ids[ok],points,up,down)
for key in ['P15 Walk South','P15 Walk Metro','P15 Walk North','P17 Metro 1207']:
 path=w[key]['path']
 if 'South' in key:path=path[path.index([0,-79.15,0]):]
 pts=[]
 for p,q in zip(path,path[1:]):
  if abs(p[2]-q[2])>2:continue
  n=math.ceil(math.dist(p,q)*6)
  pts.extend([list(np.array(p)+(np.array(q)-p)*j/n) for j in range(n+1)] if n else [p])
 holes=[]
 groups={}
 for p in pts:groups.setdefault((int(p[0]//5),int(p[1]//5),int(p[2]//4)),[]).append(p)
 for group in groups.values():
  for p,hit in zip(group,cast(group,.226,.298)):
   if hit is None:holes.append([round(float(t),3) for t in p])
 result[key]=dict(samples=len(pts),missing=len(holes),examples=holes[:10])
 print(key,result[key],flush=True)
pts=[]
for x in np.arange(-29.75,-5.3,.41):
 for y in np.arange(-41.7,-22.46,.41):
  if x+y<-61.65 or (x>-16.32 and y<-35.51):continue
  if min(math.hypot(x-X,y-Y) for X,Y in [(-28.111,-32.248),(-20.248,-40.111),(-26.732,-27.207),(-15.207,-38.73)])<.56:continue
  pts.append((x,y,4.92))
bad=[(*p,h) for p,h in zip(pts,cast(pts,2.53,0.)) if h is not None]
result['Void']=dict(samples=len(pts),hits=len(bad),examples=bad[:12])
print(result['Void'])
(R/'Checks'/'Floor.json').write_text(json.dumps(result,ensure_ascii=False,indent=1))

